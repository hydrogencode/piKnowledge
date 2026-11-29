"""Translates every approved tip into each language the WHand app speaks.

knowledge/approved.jsonl stays the single source (English). For every other language there is one file,
knowledge/i18n/<lang>.jsonl, with one line per tip: {"id": "<id of the English tip>", "tip": "<translation>"}.
Agents download only their user's language and fall back to English for tips that are not translated yet.

Runs in GitHub Actions with the repository secret GEMINI_API_KEY. Each run translates at most MAX_PER_RUN tips per language,
so the free API tier is enough; the scheduled runs finish the backlog over a few days and then only translate new tips.
Translations whose English tip was removed are dropped. Every translation is checked with the same rules (scrub.py) as tips.
"""
import json
import os
import re
import sys
import time
import urllib.request

sys.path.insert(0, os.path.dirname(__file__))
from scrub import check_tip as check  # noqa: E402

LANGS = {"tr": "Turkish", "de": "German", "fr": "French", "es": "Spanish", "ru": "Russian",
         "zh": "Simplified Chinese", "ja": "Japanese"}
MODEL = os.environ.get("TRANSLATE_MODEL", "gemini-3.1-flash-lite")
MAX_PER_RUN = int(os.environ.get("MAX_PER_RUN", "400"))
BATCH = 40
ROOT = os.path.join(os.path.dirname(__file__), "..", "knowledge")

PROMPT = """Translate each tip from English into {lang}. They are short technical tips for an AI agent on a Raspberry Pi.
Rules: keep every command, file path, package name, option, key name, program name and code exactly as it is (do not translate
or change them); keep the meaning exact; plain text on one line; no extra words. Return ONLY a JSON object mapping each id to
its translation, with exactly the same ids.

TIPS:
{tips}"""


def gemini(prompt, key):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
    body = json.dumps({"contents": [{"parts": [{"text": prompt}]}],
                       "generationConfig": {"responseMimeType": "application/json", "temperature": 0.1}}).encode()
    for attempt in range(5):
        req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json", "x-goog-api-key": key})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                d = json.loads(r.read())
            return json.loads(d["candidates"][0]["content"]["parts"][0]["text"])
        except Exception as e:  # 429/503: wait and retry
            print("api error:", str(e)[:200])
            time.sleep(10 * (attempt + 1))
    return {}


def commands_kept(en, tr):
    """Code-like pieces (paths, options, things in quotes or backticks) must survive the translation unchanged."""
    keep = set(re.findall(r"(?:/[\w.\-]+){2,}|--?[a-zA-Z][\w\-]+|`[^`]+`", en))
    return all(k in tr for k in keep)


def load(path):
    out = {}
    if os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            try:
                e = json.loads(line)
                out[e["id"]] = e["tip"]
            except Exception:
                continue
    return out


def main():
    key = os.environ.get("GEMINI_API_KEY", "")
    src = {}
    for line in open(os.path.join(ROOT, "approved.jsonl"), encoding="utf-8"):
        try:
            e = json.loads(line)
            src[e["id"]] = e
        except Exception:
            continue
    os.makedirs(os.path.join(ROOT, "i18n"), exist_ok=True)
    for code, name in LANGS.items():
        path = os.path.join(ROOT, "i18n", code + ".jsonl")
        have = {i: t for i, t in load(path).items() if i in src}      # drop translations of removed tips
        todo = [i for i in src if i not in have][:MAX_PER_RUN]
        if todo and not key:
            print("GEMINI_API_KEY is not set; nothing translated")
            todo = []
        for b in range(0, len(todo), BATCH):
            part = todo[b:b + BATCH]
            res = gemini(PROMPT.format(lang=name, tips=json.dumps({i: src[i]["tip"] for i in part}, ensure_ascii=False)), key)
            for i in part:
                t = res.get(i)
                if not isinstance(t, str):
                    continue
                t = " ".join(t.split())
                ok, why = check(src[i]["cat"], t)
                if ok and commands_kept(src[i]["tip"], t):
                    have[i] = t
            time.sleep(4)   # stay under the free tier's requests per minute
        if not have and not os.path.exists(path):
            continue
        with open(path, "w", encoding="utf-8") as f:
            for i in src:            # same order as approved.jsonl
                if i in have:
                    f.write(json.dumps({"id": i, "tip": have[i]}, ensure_ascii=False) + "\n")
        print(f"{code}: {len(have)}/{len(src)} translated")


if __name__ == "__main__":
    main()
