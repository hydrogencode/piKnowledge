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
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(__file__))
from scrub import check_tip as check  # noqa: E402

LANGS = {"tr": "Turkish", "de": "German", "fr": "French", "es": "Spanish", "ru": "Russian",
         "zh": "Simplified Chinese", "ja": "Japanese"}
# Tried in order; a model that is overloaded (503) or missing (404) is skipped for the next try, so one busy model does not
# lose the batch. Free-tier models only.
MODELS = [m for m in os.environ.get("TRANSLATE_MODELS",
          "gemini-3.1-flash-lite,gemini-3.5-flash-lite,gemini-2.5-flash-lite,gemini-3.5-flash,gemini-2.5-flash").split(",") if m]
START = time.time()
PB_SHARE = float(os.environ.get("PLAYBOOK_SHARE", "0.25"))   # playbooks may use at most this share of the run
BUDGET = float(os.environ.get("MAX_MINUTES", "50")) * 60   # whole run; each language gets an equal share, then saves
MAX_PER_RUN = int(os.environ.get("MAX_PER_RUN", "800"))
BATCH = 40
ROOT = os.path.join(os.path.dirname(__file__), "..", "knowledge")

PROMPT = """Translate each tip from English into {lang}. They are short technical tips for an AI agent on a Raspberry Pi.
Rules: keep every command, file path, package name, option, key name, program name and code exactly as it is (do not translate
or change them); keep the meaning exact; plain text on one line; no extra words. Return ONLY a JSON object mapping each id to
its translation, with exactly the same ids.

TIPS:
{tips}"""


DEAD = set()


def gemini(prompt, key):
    body = json.dumps({"contents": [{"parts": [{"text": prompt}]}],
                       "generationConfig": {"responseMimeType": "application/json", "temperature": 0.1}}).encode()
    for attempt in range(8):
        live = [m for m in MODELS if m not in DEAD] or MODELS
        model = live[attempt % len(live)]           # next model on every retry
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
        req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json", "x-goog-api-key": key})
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                d = json.loads(r.read())
            return json.loads(d["candidates"][0]["content"]["parts"][0]["text"])
        except urllib.error.HTTPError as e:
            print(f"api error ({model}): {e.code}")
            if e.code == 404:
                DEAD.add(model)
            time.sleep(3 if e.code == 503 else 15)
        except Exception as e:
            print(f"api error ({model}):", str(e)[:120])
            time.sleep(3)
    return {}


def commands_kept(en, tr):
    """Code-like pieces (paths, options, things in quotes or backticks) must survive the translation unchanged."""
    keep = set(re.findall(r"(?:/[\w.\-]+){2,}|--?[a-zA-Z][\w\-]+|`[^`]+`", en))
    return all(k in tr for k in keep)


PB_PROMPT = """Translate this step-by-step guide for an AI agent on a Raspberry Pi from English into {lang}.
Rules: translate line by line and return exactly {n} lines in the same order (one output line per input line, no blank lines
added or removed); keep every command, file path, package name, option, key name, program name and number exactly as it is;
the line starting with "keywords:" must be returned unchanged; plain text only. Return ONLY a JSON object {{"lines": [...]}}.

GUIDE:
{text}"""


def translate_playbooks(key):
    """knowledge/playbooks/<slug>.md -> knowledge/i18n/playbooks/<lang>/<slug>.md, redone when the English file changes."""
    import glob
    import hashlib
    src_dir = os.path.join(ROOT, "playbooks")
    for f in sorted(glob.glob(os.path.join(src_dir, "*.md"))):
        en = open(f, encoding="utf-8").read().strip("\n")
        tag = "source: " + hashlib.sha256(en.encode()).hexdigest()[:12]
        lines = en.split("\n")
        for code, name in LANGS.items():
            out = os.path.join(ROOT, "i18n", "playbooks", code, os.path.basename(f))
            if os.path.exists(out) and open(out, encoding="utf-8").read().startswith(tag):
                continue                                   # up to date
            if not key or time.time() > START + BUDGET * PB_SHARE:
                continue
            res = gemini(PB_PROMPT.format(lang=name, n=len(lines), text=en), key)
            got = res.get("lines") if isinstance(res, dict) else None
            if not isinstance(got, list) or len(got) != len(lines):
                print(f"playbook {code}/{os.path.basename(f)}: bad answer, skipped")
                continue
            got = [" ".join(str(x).split()) for x in got]
            bad = False
            for a, b in zip(lines, got):
                if a.startswith("keywords:"):
                    continue
                if a.strip() and (not b or not commands_kept(a, b) or not check("general", b)[0]):
                    bad = True
                    break
            if bad:
                print(f"playbook {code}/{os.path.basename(f)}: failed checks, skipped")
                continue
            got = [a if a.startswith("keywords:") else b for a, b in zip(lines, got)]
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with open(out, "w", encoding="utf-8") as fh:
                fh.write(tag + "\n" + "\n".join(got) + "\n")
            print(f"playbook {code}/{os.path.basename(f)}: translated")
            time.sleep(2)
        for code in LANGS:   # drop translations of removed playbooks
            for t in glob.glob(os.path.join(ROOT, "i18n", "playbooks", code, "*.md")):
                if not os.path.exists(os.path.join(src_dir, os.path.basename(t))):
                    os.remove(t)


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
    for k, (code, name) in enumerate(LANGS.items()):
        lang_deadline = START + BUDGET * (k + 1) / len(LANGS)
        path = os.path.join(ROOT, "i18n", code + ".jsonl")
        have = {i: t for i, t in load(path).items() if i in src}      # drop translations of removed tips
        todo = [i for i in src if i not in have][:MAX_PER_RUN]
        if todo and not key:
            print("GEMINI_API_KEY is not set; nothing translated")
            todo = []
        for b in range(0, len(todo), BATCH):
            if time.time() > lang_deadline:
                print("time is up; saving")
                break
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
            time.sleep(2)   # stay under the free tier's requests per minute
        if not have and not os.path.exists(path):
            continue
        with open(path, "w", encoding="utf-8") as f:
            for i in src:            # same order as approved.jsonl
                if i in have:
                    f.write(json.dumps({"id": i, "tip": have[i]}, ensure_ascii=False) + "\n")
        print(f"{code}: {len(have)}/{len(src)} translated")


if __name__ == "__main__":
    translate_playbooks(os.environ.get("GEMINI_API_KEY", ""))   # few and small: first, so they are never starved by tips
    main()
