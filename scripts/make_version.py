"""Writes knowledge/version.json: the version of the knowledge book (tips + translations).

The version is a short hash of the content, so it changes exactly when a tip or a translation changes. Agents download this
~100 byte file and fetch the whole book only when the version is new.
"""
import glob
import hashlib
import json
import os
import time

ROOT = os.path.join(os.path.dirname(__file__), "..", "knowledge")
files = [os.path.join(ROOT, "approved.jsonl")] + sorted(glob.glob(os.path.join(ROOT, "i18n", "*.jsonl")))
h = hashlib.sha256()
langs = {}
for f in files:
    data = open(f, "rb").read()
    h.update(os.path.basename(f).encode() + b"\0" + data)
    n = data.count(b"\n")
    if f.endswith("approved.jsonl"):
        tips = n
    else:
        langs[os.path.basename(f)[:-6]] = n
path = os.path.join(ROOT, "version.json")
ver = h.hexdigest()[:16]
old = {}
if os.path.exists(path):
    try:
        old = json.load(open(path))
    except Exception:
        old = {}
if old.get("version") != ver:
    json.dump({"version": ver, "updated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "tips": tips,
               "translated": langs}, open(path, "w"), indent=1)
print(ver)
