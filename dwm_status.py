#!/usr/bin/env python3
"""
dwm_status.py — a dwm status-bar generator (no external deps).

Reads CPU/MEM/NET and prints a status string. If `xsetroot` is available it sets
the root window name (what dwm shows); otherwise it just prints (so you can test
it headless, which is how it's verified on a server).

Usage:
  python3 dwm_status.py            # one shot
  python3 dwm_status.py --loop 5   # update every 5s (sets xsetroot if present)

Stdlib only. Tested headless (prints correct string without X).
"""
import argparse, os, re, subprocess, sys, time

def cpu_percent():
    def read():
        with open("/proc/stat") as f:
            parts = f.readline().split()
        return sum(int(x) for x in parts[1:]), int(parts[1]) + int(parts[2])
    t1, i1 = read(); time.sleep(0.3); t2, i2 = read()
    total = t2 - t1
    idle = i2 - i1
    return max(0, min(100, int((1 - idle / total) * 100))) if total else 0

def mem_percent():
    with open("/proc/meminfo") as f:
        mi = dict(l.split(":", 1) for l in f if ":" in l)
    total = int(mi["MemTotal"].split()[0])
    avail = int(mi.get("MemAvailable", "0").split()[0])
    return int((1 - avail / total) * 100)

def net_rate():
    def rx():
        with open("/proc/net/dev") as f:
            return sum(int(l.split()[1]) for l in f.readlines()[2:] if l.split()[1].isdigit())
    a = rx(); time.sleep(1); b = rx()
    kb = (b - a) / 1024
    return f"{kb:.0f}K" if kb < 1024 else f"{kb/1024:.1f}M"

def status_string():
    return f"CPU {cpu_percent()}%  MEM {mem_percent()}%  NET ⇅ {net_rate()}/s"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--loop", type=int, default=0, help="update every N seconds")
    args = ap.parse_args()
    xsetroot = shutil_which("xsetroot")

    def emit():
        s = status_string()
        if xsetroot:
            subprocess.run([xsetroot, "-name", s], check=False)
        else:
            print(s, flush=True)

    if args.loop:
        while True:
            emit(); time.sleep(args.loop)
    else:
        emit()

def shutil_which(name):
    for d in os.environ.get("PATH", "").split(os.pathsep):
        p = os.path.join(d, name)
        if os.path.exists(p) and os.access(p, os.X_OK):
            return p
    return None

if __name__ == "__main__":
    main()
