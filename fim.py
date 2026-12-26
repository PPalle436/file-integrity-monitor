"""File integrity monitor: baseline, check, watch with hash chained alerts."""
import argparse, hashlib, json, os, time
from pathlib import Path

def hash_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""): h.update(chunk)
    return h.hexdigest()

def scan(root):
    return {str(p.relative_to(root)): hash_file(p)
            for p in sorted(Path(root).rglob("*")) if p.is_file()}

def baseline(root):
    data = scan(root)
    Path("baseline.json").write_text(json.dumps(data, indent=2))
    print(f"Baseline saved: {len(data)} files")

def check(root):
    old = json.loads(Path("baseline.json").read_text()); new = scan(root)
    alerts = []
    for f in sorted(set(old) | set(new)):
        if f not in old: alerts.append(f"ADDED {f}")
        elif f not in new: alerts.append(f"DELETED {f}")
        elif old[f] != new[f]: alerts.append(f"MODIFIED {f}")
    print("\n".join(alerts) if alerts else "No changes detected")
    return alerts

def log_alert(msg):
    prev = "0" * 64
    if Path("alerts.log").exists() and Path("alerts.log").stat().st_size:
        prev = Path("alerts.log").read_text().strip().splitlines()[-1].split()[0]
    entry = f"{time.strftime('%Y-%m-%dT%H:%M:%S')} {msg}"
    digest = hashlib.sha256((prev + entry).encode()).hexdigest()
    with open("alerts.log", "a") as f: f.write(f"{digest} {entry}\n")

def watch(root, interval):
    print(f"Watching {root} every {interval}s, Ctrl+C to stop")
    while True:
        for a in check(root): log_alert(a)
        time.sleep(interval)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("mode", choices=["baseline","check","watch"])
    ap.add_argument("root"); ap.add_argument("--interval", type=int, default=10)
    a = ap.parse_args()
    {"baseline": lambda: baseline(a.root), "check": lambda: check(a.root),
     "watch": lambda: watch(a.root, a.interval)}[a.mode]()
