"""Parse Cassius capture files (.rkt) and VizAssert counterexample trees.

* `capture_boxes(rkt)` -> {id: {"tag", "num", "box": [l, t, r, b]}} at the 1280-px capture width
  (first box of each element; Cassius boxes are border boxes).
* `cex_boxes(output)` -> {"b1": [l, t, r, b], "b2": ...} geometry of the boxes the counterexample binds.
"""
import re

ANSI = re.compile(r"\x1b\[[0-9;]*m")
NUM = r"-?[0-9.]+(?:/[0-9.]+)?(?:e-?[0-9]+)?"


def _num(s):
    if "/" in s:
        a, b = s.split("/")
        return float(a) / float(b)
    return float(s)


def _attrs(line):
    return {k: _num(v) for k, v in re.findall(r":(x|y|w|h|elt) (" + NUM + ")", line)}


def capture_boxes(rkt_path):
    text = open(rkt_path).read()
    doc = text[text.index("(define-document"):text.index("(define-layout")]
    num2 = {}
    for m in re.finditer(r"\(\[(\w+) :num (\d+)((?: :\w+ (?:\([^)]*\)|[^\s\]]+))*)\]", doc):
        tag, num, rest = m.group(1), int(m.group(2)), m.group(3)
        idm = re.search(r":id ([^\s\]]+)", rest)
        if idm:
            num2[num] = (idm.group(1), tag)
    lay = text[text.index("(define-layout"):]
    lay = lay[:lay.index("(define-problem")] if "(define-problem" in lay else lay
    out = {}
    for line in lay.splitlines():
        a = _attrs(line)
        if "elt" in a and int(a["elt"]) in num2 and all(k in a for k in "xywh"):
            eid, tag = num2[int(a["elt"])]
            if eid not in out:
                out[eid] = {"tag": tag, "num": int(a["elt"]),
                            "box": [round(a["x"], 1), round(a["y"], 1), round(a["x"] + a["w"], 1), round(a["y"] + a["h"], 1)]}
    return out


def cex_boxes(output):
    res = {}
    for line in ANSI.sub("", output).splitlines():
        m = re.search(r":cex (b\d)", line)
        if m and m.group(1) not in res:
            a = _attrs(line)
            if all(k in a for k in "xywh"):
                res[m.group(1)] = [round(a["x"], 1), round(a["y"], 1), round(a["x"] + a["w"], 1), round(a["y"] + a["h"], 1)]
    return res


if __name__ == "__main__":
    import json, sys
    print(json.dumps(capture_boxes(sys.argv[1]), indent=1)[:3000])
