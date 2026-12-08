"""Verify stored source bytes against pinned upstream Git blob IDs."""
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parent
total = 0
size = 0
failures = []
for manifest in sorted(root.glob("*/*MANIFEST.json")):
    data = json.loads(manifest.read_text(encoding="utf-8"))
    for failure in data.get("errors", []):
        failures.append(f"{manifest}: acquisition error {failure}")
    for entry in data["files"]:
        total += 1
        path = manifest.parent / entry["path"]
        if not path.is_file() or not path.resolve().is_relative_to(manifest.parent.resolve()):
            failures.append(f"{path}: missing or unsafe path")
            continue
        raw = path.read_bytes()
        size += len(raw)
        sha = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
        if sha != entry["sha"]:
            failures.append(f"{path}: {sha} != {entry['sha']}")
print(f"{total} source files; {size} bytes; {len(failures)} failures")
for failure in failures:
    print(failure)
raise SystemExit(1 if failures or not total else 0)
