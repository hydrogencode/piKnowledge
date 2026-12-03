"""Builds the knowledge bundle that agents download in one go (GitHub Releases, tag 'kitap'):
meta.json, approved.jsonl.gz, playbooks.jsonl.gz and i18n-<lang>.jsonl.gz. Kept out of git so the repo stays small."""
import glob, gzip, hashlib, json, os

ROOT = os.path.join(os.path.dirname(__file__), "..", "knowledge")
OUT = os.environ.get("BUNDLE_DIR", "dist")


def gz(name, data):
    with gzip.open(os.path.join(OUT, name), "wb", compresslevel=9) as f:
        f.write(data)


def main():
    os.makedirs(OUT, exist_ok=True)
    ver = json.load(open(os.path.join(ROOT, "version.json"), encoding="utf-8"))
    gz("approved.jsonl.gz", open(os.path.join(ROOT, "approved.jsonl"), "rb").read())
    lines = []
    for f in sorted(glob.glob(os.path.join(ROOT, "playbooks", "*.md"))):
        data = open(f, "rb").read()
        lines.append(json.dumps({"slug": os.path.basename(f)[:-3], "sha": hashlib.sha256(data).hexdigest()[:12],
                                 "md": data.decode("utf-8")}, ensure_ascii=False))
    gz("playbooks.jsonl.gz", ("\n".join(lines) + "\n").encode("utf-8"))
    langs = []
    for f in sorted(glob.glob(os.path.join(ROOT, "i18n", "*.jsonl"))):
        code = os.path.basename(f)[:-6]
        gz(f"i18n-{code}.jsonl.gz", open(f, "rb").read())
        langs.append(code)
    meta = {"version": ver["version"], "tips": ver.get("tips"), "playbooks": len(lines), "langs": langs}
    json.dump(meta, open(os.path.join(OUT, "meta.json"), "w"), indent=1)
    print(json.dumps(meta))


if __name__ == "__main__":
    main()
