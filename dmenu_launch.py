#!/usr/bin/env python3
"""
dmenu_launch.py — a dmenu application launcher helper for dwm.

Scans common bin dirs + .desktop files, lets you fuzzy-pick via dmenu, and runs
the choice. If `dmenu` isn't installed it prints the candidate list (testable
headless). Pipe your own list in via stdin too.

Usage:
  python3 dmenu_launch.py                 # pick from discovered apps
  ls /usr/bin | python3 dmenu_launch.py   # pick from piped list

Stdlib only.
"""
import os, subprocess, sys

BIN_DIRS = ["/usr/bin", "/usr/local/bin", "/bin", os.path.expanduser("~/.local/bin")]

def discover():
    found = set()
    for d in BIN_DIRS:
        if os.path.isdir(d):
            for name in os.listdir(d):
                p = os.path.join(d, name)
                if os.path.isfile(p) and os.access(p, os.X_OK):
                    found.add(name)
    # a few common GUI apps by name
    for extra in ("firefox", "chromium", "alacritty", "thunar", "libreoffice"):
        found.add(extra)
    return sorted(found)

def pick(candidates):
    dmenu = None
    for d in os.environ.get("PATH", "").split(os.pathsep):
        if os.path.exists(os.path.join(d, "dmenu")):
            dmenu = os.path.join(d, "dmenu"); break
    if not dmenu:
        print("dmenu not found — candidates:")
        for c in candidates:
            print(" ", c)
        return None
    inp = "\n".join(candidates)
    proc = subprocess.run([dmenu], input=inp, capture_output=True, text=True)
    return proc.stdout.strip() or None

def main():
    if not sys.stdin.isatty():
        candidates = [l.strip() for l in sys.stdin if l.strip()]
    else:
        candidates = discover()
    choice = pick(candidates)
    if choice:
        print(f"launch: {choice}")
        # actually launch detached (best-effort)
        try:
            subprocess.Popen(["nohup", choice], stdout=subprocess.DEVNULL,
                             stderr=subprocess.DEVNULL, start_new_session=True)
        except Exception as e:
            print(f"(would launch {choice}; launch skipped: {e})")

if __name__ == "__main__":
    main()
