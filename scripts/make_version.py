"""Writes knowledge/version.json (the version of the whole knowledge book) and knowledge/playbooks/index.json.

The version is a short hash of the content (tips, translations, playbooks), so it changes exactly when something changes.
Agents download this ~200 byte file and fetch the book only when the version is new.
"""
import glob
import hashlib
import json
import os
import time

ROOT = os.path.join(os.path.dirname(__file__), "..", "knowledge")


# Agents before v1.0.7 load only the first 60 entries of index.json, so the most useful books come first.
CORE = """audio-devices audio-music backups camera charts-data downloads file-organization gameplay-recording gpio-electronics
gui-apps image-editing minecraft-java-pi minecraft-server minetest network-setup office-documents pygame-games python-project
remote-access schedules-services static-website system-diagnosis video-short web-app-flask web-research agent-good-practice
verify-before-done screen-control-tips ask-user-only-when-needed multi-step-plan debugging error-explain video-vertical-short
video-trim video-concat video-convert video-subtitles yt-dlp-download music-for-video image-convert image-batch-resize
pdf-generate pdf-merge-split err-no-space disk-space-cleanup wifi-drops ssh-refused permission-denied pip-errors python-venv
apt-broken service-crash-loop pi-power-supply disk-io-errors overheating chromium-open-page luanti-creative tts-piper
speech-to-text summarize-web""".split()


def playbook_index():
    out = []
    for f in sorted(glob.glob(os.path.join(ROOT, "playbooks", "*.md"))):
        lines = open(f, encoding="utf-8").read().splitlines()
        meta = {}
        for l in lines[:3]:
            if ":" in l and l.split(":", 1)[0] in ("title", "keywords"):
                k, v = l.split(":", 1)
                meta[k] = v.strip()
        data = open(f, "rb").read()
        out.append({"slug": os.path.basename(f)[:-3], "title": meta.get("title", ""),
                    "keywords": [k.strip() for k in meta.get("keywords", "").split(",") if k.strip()],
                    "sha": hashlib.sha256(data).hexdigest()[:12], "size": len(data)})
    rank = {slug: i for i, slug in enumerate(CORE)}
    out.sort(key=lambda e: (rank.get(e["slug"], len(CORE)), e["slug"]))
    with open(os.path.join(ROOT, "playbooks", "index.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    return out


def main():
    pbs = playbook_index()
    files = ([os.path.join(ROOT, "approved.jsonl")] + sorted(glob.glob(os.path.join(ROOT, "i18n", "*.jsonl")))
             + sorted(glob.glob(os.path.join(ROOT, "playbooks", "*.md")))
             + sorted(glob.glob(os.path.join(ROOT, "i18n", "playbooks", "*", "*.md"))))
    h = hashlib.sha256()
    langs, tips = {}, 0
    for f in files:
        data = open(f, "rb").read()
        h.update(os.path.relpath(f, ROOT).encode() + b"\0" + data)
        if f.endswith("approved.jsonl"):
            tips = data.count(b"\n")
        elif f.endswith(".jsonl"):
            langs[os.path.basename(f)[:-6]] = data.count(b"\n")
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
                   "playbooks": len(pbs), "translated": langs}, open(path, "w"), indent=1)
    print(ver)


if __name__ == "__main__":
    main()
