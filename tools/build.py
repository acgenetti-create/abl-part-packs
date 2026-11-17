"""Writes packs/*.json and index.json from source/packs.py. Then run tools/sign.swift to sign the index."""
import hashlib, json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "source"))
from packs import PACKS

root = os.path.join(os.path.dirname(__file__), "..")
index = {"format": 1, "packs": []}
problems = []
for p in PACKS:
    pack = {"format": 1, **{k: p[k] for k in ("id", "name", "summary", "icon", "version")}, "parts": p["parts"]}
    for part in p["parts"]:
        names = [x["name"] for x in part["pins"]]
        if len(set(names)) != len(names): problems.append(f"{part['id']}: duplicate pin names")
        if any(len(n) > 12 or not n for n in names): problems.append(f"{part['id']}: pin name length")
        if not re.match(r"^[a-z0-9:.-]{1,80}$", part["id"]): problems.append(f"{part['id']}: bad id")
        if not part["id"].startswith(p["id"] + ":"): problems.append(f"{part['id']}: id should start with the pack id")
        if len(part["prefix"]) > 4: problems.append(f"{part['id']}: prefix")
    data = json.dumps(pack, ensure_ascii=False, indent=1, sort_keys=True).encode()
    path = f"packs/{p['id']}.json"
    with open(os.path.join(root, path), "wb") as f: f.write(data)
    index["packs"].append({"id": p["id"], "name": p["name"], "summary": p["summary"], "icon": p["icon"], "version": p["version"],
                           "parts": len(p["parts"]), "file": path, "sha256": hashlib.sha256(data).hexdigest()})
if problems:
    print("\n".join(problems)); sys.exit(1)
with open(os.path.join(root, "index.json"), "wb") as f: f.write(json.dumps(index, ensure_ascii=False, indent=1).encode())
print(f"{len(PACKS)} packs, {sum(len(p['parts']) for p in PACKS)} parts")
