#!/usr/bin/env bash
# Pre-publication check: scrub local paths, then grep all repository files for key-like strings and for
# internal names listed (one regex per line) in the git-ignored configs/secret_patterns.local.txt.
cd "$(dirname "$0")/../.."
python3 scripts/maintenance/scrub_paths.py
PAT='sk-[a-z0-9]{10,}|ghp_[a-z0-9]{20,}|bearer [a-z0-9]{12,}|api[_-]?key\s*[:=]\s*["'"'"'][^"'"'"']{8,}|AKIA[0-9A-Z]{16}'
[ -f configs/secret_patterns.local.txt ] && PAT="$PAT|$(paste -sd'|' configs/secret_patterns.local.txt)"
HITS=$(git ls-files -co --exclude-standard | xargs grep -Il -i -E "$PAT" 2>/dev/null)
if [ -n "$HITS" ]; then echo "POSSIBLE SECRETS / INTERNAL NAMES in:"; echo "$HITS"; exit 1; else echo "secrets check: clean"; fi
