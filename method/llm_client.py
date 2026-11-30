"""Cached, vision-capable LLM client with a provider switch (configs/llm.yaml).

Message format (provider-neutral):
    [{"role": "user"|"assistant", "content": str | [{"type": "text", "text": ...}, {"type": "image", "path": ...}]}]

* Every call is cached in cache/llm/<sha256>.json, keyed by (provider, model, params, texts, image SHA-256s).
  The cache file stores the response text and token usage plus a redacted request (images -> hashes).
* LLM_OFFLINE=1 forbids network calls: reproduction from the committed cache only.
* Credentials/endpoints are read from env vars or configs/llm.local.yaml (git-ignored) and never written anywhere.
"""
import base64, hashlib, json, os, random, re, threading, time

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = yaml.safe_load(open(os.path.join(ROOT, "configs", "llm.yaml")))
_LOCAL = os.path.join(ROOT, "configs", "llm.local.yaml")
LOCAL = yaml.safe_load(open(_LOCAL)) if os.path.exists(_LOCAL) else {}
CACHE = os.path.join(ROOT, "cache", "llm")
os.makedirs(CACHE, exist_ok=True)
_lock = threading.Lock()
STATS = {"api_calls": 0, "cache_hits": 0, "input_tokens": 0, "output_tokens": 0}
_sem = threading.Semaphore(int(os.environ.get("LLM_CONCURRENCY", "6")))


def text(s):
    return {"type": "text", "text": s}


def image(path):
    return {"type": "image", "path": path}


def _sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def _norm(messages):
    out = []
    for m in messages:
        c = m["content"]
        if isinstance(c, str):
            c = [text(c)]
        out.append({"role": m["role"], "content": c})
    return out


def _key_view(messages):
    return [{"role": m["role"], "content": [
        {"type": "image", "sha256": _sha(p["path"])} if p["type"] == "image" else p for p in m["content"]]}
        for m in messages]


def _anthropic_call(model, temperature, max_tokens, messages, system):
    import anthropic
    client = anthropic.Anthropic(
        base_url=LOCAL.get("anthropic_base_url") or os.environ.get("ANTHROPIC_BASE_URL"),
        api_key=LOCAL.get("anthropic_api_key") or os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("ANTHROPIC_AUTH_TOKEN"),
        timeout=900, max_retries=0)
    msgs = []
    for m in messages:
        parts = []
        for p in m["content"]:
            if p["type"] == "image":
                parts.append({"type": "image", "source": {"type": "base64", "media_type": "image/png",
                                                          "data": base64.b64encode(open(p["path"], "rb").read()).decode()}})
            else:
                parts.append({"type": "text", "text": p["text"]})
        msgs.append({"role": m["role"], "content": parts})
    kw = dict(model=model, max_tokens=max_tokens, messages=msgs)
    if temperature is not None:  # sampling params are not accepted for Claude 5.x models / SDK >= 2.x
        kw["extra_body"] = {"temperature": temperature}
    if system:
        kw["system"] = system
    with client.messages.stream(**kw) as s:
        r = s.get_final_message()
    txt = "".join(b.text for b in r.content if getattr(b, "type", "") == "text")
    return txt, {"input_tokens": r.usage.input_tokens, "output_tokens": r.usage.output_tokens}


def _openai_call(model, temperature, max_tokens, messages, system):
    from openai import OpenAI
    client = OpenAI(base_url=LOCAL.get("openai_base_url") or os.environ.get("LLM_BASE_URL"),
                    api_key=LOCAL.get("openai_api_key") or os.environ.get("LLM_API_KEY"), timeout=900, max_retries=0)
    msgs = [{"role": "system", "content": system}] if system else []
    for m in messages:
        parts = []
        for p in m["content"]:
            if p["type"] == "image":
                parts.append({"type": "image_url", "image_url": {
                    "url": "data:image/png;base64," + base64.b64encode(open(p["path"], "rb").read()).decode()}})
            else:
                parts.append({"type": "text", "text": p["text"]})
        msgs.append({"role": m["role"], "content": parts})
    r = client.chat.completions.create(model=model, temperature=temperature, max_tokens=max_tokens, messages=msgs)
    return r.choices[0].message.content or "", {"input_tokens": r.usage.prompt_tokens,
                                                 "output_tokens": r.usage.completion_tokens}


def chat(messages, system=None, tag="", role=None):
    """Returns dict(text, usage, cached, key). `role` selects an optional per-role override in llm.yaml."""
    cfg = dict(CFG)
    cfg.update((CFG.get("roles") or {}).get(role, {}) if role else {})
    provider, model = cfg["provider"], cfg["model"]
    temperature, max_tokens = cfg["temperature"], cfg["max_tokens"]
    messages = _norm(messages)
    blob = json.dumps({"provider": provider, "model": model, "temperature": temperature, "max_tokens": max_tokens,
                       "system": system, "messages": _key_view(messages)}, sort_keys=True)
    key = hashlib.sha256(blob.encode()).hexdigest()
    path = os.path.join(CACHE, key + ".json")
    if os.path.exists(path):
        rec = json.load(open(path))
        with _lock:
            STATS["cache_hits"] += 1
            STATS["input_tokens"] += rec["usage"]["input_tokens"]
            STATS["output_tokens"] += rec["usage"]["output_tokens"]
        return {"text": rec["text"], "usage": rec["usage"], "cached": True, "key": key}
    if os.environ.get("LLM_OFFLINE") == "1":
        raise RuntimeError(f"LLM cache miss in offline mode (tag={tag}, key={key[:12]})")
    call = _anthropic_call if provider == "anthropic" else _openai_call
    last = None
    with _sem:
        for attempt in range(6):
            try:
                t0 = time.time()
                txt, usage = call(model, temperature, max_tokens, messages, system)
                usage["seconds"] = round(time.time() - t0, 2)
                break
            except Exception as e:  # transient errors / throttling: exponential backoff with jitter
                last = e
                time.sleep(min(120, 4 * 2 ** attempt) + random.random() * 3)
        else:
            raise RuntimeError(f"LLM call failed after retries ({tag}): {type(last).__name__}: {str(last)[:300]}")
    rec = {"tag": tag, "provider": provider, "model": model, "temperature": temperature, "max_tokens": max_tokens,
           "system": system, "request": json.loads(blob)["messages"], "text": txt, "usage": usage}
    with open(path + ".tmp", "w") as f:
        json.dump(rec, f, indent=1)
    os.replace(path + ".tmp", path)
    with _lock:
        STATS["api_calls"] += 1
        STATS["input_tokens"] += usage["input_tokens"]
        STATS["output_tokens"] += usage["output_tokens"]
    return {"text": txt, "usage": usage, "cached": False, "key": key}


def extract_block(s, lang):
    """Return the last ```lang fenced block (or the whole text if none)."""
    blocks = re.findall(r"```" + lang + r"[ \t]*\n(.*?)```", s, re.S)
    return blocks[-1].strip() if blocks else s.strip()


def extract_json(s):
    b = extract_block(s, "json")
    try:
        return json.loads(b)
    except Exception:
        m = re.search(r"(\{.*\}|\[.*\])", s, re.S)
        return json.loads(m.group(1))
