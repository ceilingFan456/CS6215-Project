"""Replace the local checkout path / home directory / username in all repository text files (run before publishing).
Usage: python scripts/maintenance/scrub_paths.py   (idempotent; prints changed files)"""
import os, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HOME = os.path.expanduser("~")
USER = os.path.basename(HOME)
files = subprocess.run(["git", "ls-files", "-co", "--exclude-standard"], cwd=ROOT, capture_output=True, text=True).stdout.split("\n")
for f in filter(None, files):
    p = os.path.join(ROOT, f)
    try:
        s = open(p, encoding="utf-8").read()
    except (UnicodeDecodeError, IsADirectoryError, FileNotFoundError):
        continue
    t = s.replace(ROOT, "<REPO>").replace(HOME, "<HOME>")
    if len(USER) > 3:
        t = t.replace(USER, "<user>")
    if t != s:
        open(p, "w", encoding="utf-8").write(t)
        print("scrubbed", f)
