#!/usr/bin/env python3
"""Open Human Protocol tool (v0.1). Standard library only.

  ohp.py manifest <vault>   write manifest.json (SHA-256 of every file)
  ohp.py verify   <vault>   check every file against manifest.json
  ohp.py check    <vault>   check entry front matter, persona card, eval set
"""
import datetime
import hashlib
import json
import os
import re
import sys

OHP_VERSION = "0.1"
SKIP = {"manifest.json", ".DS_Store"}
ENTRY_RE = re.compile(r"^entries/(\d{4})/(\d{2})/(\d{4}-\d{2}-\d{2})(\.[A-Za-z-]+)?\.md$")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def walk(vault):
    for root, dirs, files in os.walk(vault):
        dirs[:] = sorted(d for d in dirs if not d.startswith("."))
        for name in sorted(files):
            rel = os.path.relpath(os.path.join(root, name), vault).replace(os.sep, "/")
            if name not in SKIP and not name.startswith("."):
                yield rel


def load_manifest(vault):
    with open(os.path.join(vault, "manifest.json"), encoding="utf-8") as f:
        return json.load(f)


def cmd_manifest(vault):
    path = os.path.join(vault, "manifest.json")
    subject = {"name": "UNKNOWN"}
    if os.path.exists(path):
        subject = load_manifest(vault).get("subject", subject)
    files = [{"path": p, "sha256": sha256(os.path.join(vault, p)),
              "bytes": os.path.getsize(os.path.join(vault, p))} for p in walk(vault)]
    out = {"ohp_version": OHP_VERSION, "subject": subject,
           "generated": datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat(),
           "files": files}
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"manifest: {len(files)} files")
    return 0


def cmd_verify(vault):
    m = load_manifest(vault)
    listed = {f["path"]: f for f in m["files"]}
    bad = 0
    for p, f in listed.items():
        full = os.path.join(vault, p)
        if not os.path.exists(full):
            print(f"MISSING  {p}"); bad += 1
        elif sha256(full) != f["sha256"]:
            print(f"CHANGED  {p}"); bad += 1
    for p in walk(vault):
        if p not in listed:
            print(f"UNLISTED {p}"); bad += 1
    print(f"verify: {len(listed)} files, {bad} problem(s)")
    return 1 if bad else 0


def front_matter(text):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end < 0:
        return None
    fm = {}
    for line in text[4:end].splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm


def cmd_check(vault):
    problems = []
    for p in walk(vault):
        if not p.startswith("entries/"):
            continue
        m = ENTRY_RE.match(p)
        if not m:
            problems.append(f"{p}: path must be entries/YYYY/MM/YYYY-MM-DD[.lang].md"); continue
        with open(os.path.join(vault, p), encoding="utf-8") as f:
            fm = front_matter(f.read())
        if fm is None:
            problems.append(f"{p}: missing front matter"); continue
        for key in ("date", "lang"):
            if key not in fm:
                problems.append(f"{p}: front matter needs '{key}'")
        if fm.get("date") and fm["date"] != m.group(3):
            problems.append(f"{p}: date {fm['date']} does not match file name")
        if m.group(4) and "translation_of" not in fm:
            problems.append(f"{p}: translation needs 'translation_of'")
    card = os.path.join(vault, "persona", "card.json")
    if os.path.exists(card):
        with open(card, encoding="utf-8") as f:
            c = json.load(f)
        if c.get("written_by_subject") is not True:
            problems.append("persona/card.json: written_by_subject must be true")
        if not c.get("red_lines"):
            problems.append("persona/card.json: needs at least one red line")
    ev = os.path.join(vault, "persona", "eval.jsonl")
    if os.path.exists(ev):
        ids = set()
        with open(ev, encoding="utf-8") as f:
            for n, line in enumerate(f, 1):
                if not line.strip():
                    continue
                try:
                    item = json.loads(line)
                except ValueError:
                    problems.append(f"persona/eval.jsonl:{n}: not valid JSON"); continue
                for key in ("id", "asked", "question", "answer"):
                    if not item.get(key):
                        problems.append(f"persona/eval.jsonl:{n}: needs '{key}'")
                if item.get("id") in ids:
                    problems.append(f"persona/eval.jsonl:{n}: duplicate id {item['id']}")
                ids.add(item.get("id"))
    for prob in problems:
        print(prob)
    print(f"check: {len(problems)} problem(s)")
    return 1 if problems else 0


def main(argv):
    cmds = {"manifest": cmd_manifest, "verify": cmd_verify, "check": cmd_check}
    if len(argv) != 3 or argv[1] not in cmds:
        print(__doc__); return 2
    return cmds[argv[1]](argv[2])


if __name__ == "__main__":
    sys.exit(main(sys.argv))
