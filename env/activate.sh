# Source this file: `source env/activate.sh`
# Puts the pinned Z3 4.8.8, geckodriver, Firefox ESR and tsc first on PATH (pitfall P1: do NOT use apt's z3).
ENV_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export PATH="$ENV_DIR/bin:$ENV_DIR/racket/bin:$ENV_DIR/firefox:$ENV_DIR/node/node_modules/.bin:$ENV_DIR/venv/bin:$PATH"
export CASSIUS_DIR="$(cd "$ENV_DIR/.." && pwd)/third_party/Cassius"
