# File Integrity Monitor

Detect unauthorized changes to critical files with baseline hashing and a tamper evident alert log.

## Why
Attackers modify binaries, configs, and scripts to persist. A file integrity monitor records a trusted baseline of cryptographic hashes, then alerts the moment a file changes, appears, or disappears.

## How it works
1. `baseline` hashes every file in a directory tree with SHA 256 and saves the baseline
2. `check` rehashes and reports modified, added, and deleted files
3. `watch` polls continuously and appends alerts to a hash chained log, so deleting or editing past alerts is detectable

## Usage
```bash
python3 fim.py baseline ./demo-files
python3 fim.py check ./demo-files
python3 fim.py watch ./demo-files --interval 5
```

## Concepts
SHA 256 hashing, baselining, change detection, hash chained tamper evident logging. Python standard library only.
