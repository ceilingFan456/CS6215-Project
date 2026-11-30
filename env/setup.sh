#!/usr/bin/env bash
# Rebuild the full toolchain into env/ (Ubuntu 22.04/24.04, x86_64). Idempotent.
# Pins: Z3 4.8.8 (pitfall P1: apt's 4.8.12 hangs), Racket 8.10 CS (full distribution, includes rackunit),
#       Firefox ESR 128.5.0, geckodriver 0.35.0, Selenium 4 (capture.py patched, P2), TypeScript 5.4.5,
#       Cassius @ 60dad9e9b2b4de3b13451ce54cdc1bd55ca64824 + baseline/patches/*.patch.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ENV="$ROOT/env"; DL="$(mktemp -d)"; mkdir -p "$ENV/bin" "$ROOT/third_party"
CASSIUS_COMMIT=60dad9e9b2b4de3b13451ce54cdc1bd55ca64824

if [ ! -x "$ENV/bin/z3" ]; then
  curl -sL -o "$DL/z3.zip" https://github.com/Z3Prover/z3/releases/download/z3-4.8.8/z3-4.8.8-x64-ubuntu-16.04.zip
  python3 -c "import zipfile,sys;zipfile.ZipFile(sys.argv[1]).extractall(sys.argv[2])" "$DL/z3.zip" "$DL"
  cp "$DL/z3-4.8.8-x64-ubuntu-16.04/bin/z3" "$ENV/bin/z3"; chmod +x "$ENV/bin/z3"
fi
if [ ! -x "$ENV/racket/bin/racket" ]; then
  curl -sL -o "$DL/racket.sh" https://download.racket-lang.org/installers/8.10/racket-8.10-x86_64-linux-cs.sh
  sh "$DL/racket.sh" --in-place --dest "$ENV/racket" >/dev/null
fi
if [ ! -x "$ENV/firefox/firefox" ]; then
  curl -sL -o "$DL/ff.tar.bz2" https://download-installer.cdn.mozilla.net/pub/firefox/releases/128.5.0esr/linux-x86_64/en-US/firefox-128.5.0esr.tar.bz2
  tar xjf "$DL/ff.tar.bz2" -C "$ENV"
fi
if [ ! -x "$ENV/bin/geckodriver" ]; then
  curl -sL -o "$DL/gd.tgz" https://github.com/mozilla/geckodriver/releases/download/v0.35.0/geckodriver-v0.35.0-linux64.tar.gz
  tar xzf "$DL/gd.tgz" -C "$ENV/bin"
fi
[ -x "$ENV/node/node_modules/.bin/tsc" ] || npm install --silent --prefix "$ENV/node" typescript@5.4.5
if [ ! -x "$ENV/venv/bin/python" ]; then
  python3 -m venv "$ENV/venv"
  "$ENV/venv/bin/pip" install -q -r "$ENV/requirements.txt" -r "$ENV/requirements-eval.txt"
  "$ENV/venv/bin/python" -m playwright install firefox chromium || true
fi
source "$ENV/activate.sh"
if [ ! -d "$ROOT/third_party/Cassius/.git" ]; then
  git clone -q https://github.com/uwplse/Cassius "$ROOT/third_party/Cassius"
  git -C "$ROOT/third_party/Cassius" checkout -q "$CASSIUS_COMMIT"
  for p in "$ROOT"/baseline/patches/*.patch; do git -C "$ROOT/third_party/Cassius" apply "$p"; done
fi
(cd "$ROOT/third_party/Cassius" && make setup >/dev/null && raco make src/run.rkt)
z3 --version; racket --version; firefox --version; geckodriver --version | head -1
echo "Environment ready. Run: source env/activate.sh"
