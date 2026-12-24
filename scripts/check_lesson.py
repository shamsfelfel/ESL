#!/usr/bin/env python3
"""Structural gate for Lessons 13 to 15. Facts about the repository, not opinions.

    python scripts/check_lesson.py 13             lesson.json only
    python scripts/check_lesson.py 13 --built     also the built files
    python scripts/check_lesson.py 13 --built --branch   also what the branch touched

The gate in .claude/autopilot/check_lessons.py belongs to Lessons 10 to 12 and is
left as it was. These three have Lesson 9's thirteen parts, a longer passage and
real figures, so they need different numbers and a few checks that one never had:

  * the fourteen key words are fixed in advance, because the three lessons are
    written at the same time and Lesson 15 recalls Lesson 13's words;
  * every recalled word is used in an exercise, not only heard in the passage;
  * part 06 gives a link and a date for its sources.

Exit status is 0 only if every check passed.
"""
import importlib.util
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True
for _s in (sys.stdout, sys.stderr):
    _s.reconfigure(encoding="utf-8", errors="replace")

_spec = importlib.util.spec_from_file_location(
    "lane", ROOT / ".claude" / "autopilot" / "check_lessons.py")
lane = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(lane)

FROZEN = {
    13: ["banknote", "trader", "refuse", "tape", "worn", "commission", "wallet",
         "balance", "transfer", "insist", "mend", "avoid", "coin", "salary"],
    14: ["rubble", "debris", "sort", "crush", "concrete", "steel", "layer",
         "survey", "evidence", "remove", "recycle", "foundation", "crack",
         "collapse"],
    15: ["lecture", "hall", "campus", "attend", "semester", "commute", "seat",
         "crowded", "transport", "classmate", "routine", "absent", "degree",
         "fare"],
}
SLUGS = {
    1: "passage", 2: "listening-questions", 3: "vocabulary",
    6: "reading-the-news", 7: "comprehension", 8: "true-false", 9: "speaking",
    10: "writing", 11: "review", 12: "answer-key", 13: "passage-slow",
}
SKILLS = ("Listening → Reading → Vocabulary → Grammar → The news → "
          "Comprehension → Speaking → Writing")
MIN_WORDS, MAX_WORDS = 585, 635
MAX_FOLDER_MB = 20.5
BEACON = "static.cloudflareinsights.com"

fails, notes = [], []


def need(cond, msg):
    if not cond:
        fails.append(msg)
    return bool(cond)


def stem(word):
    """Enough of a word to find *refused* and *mending* from the headword."""
    return word[:-1] if word.endswith("e") else word


def uses(word, text):
    return re.search(r"\b" + re.escape(stem(word)), text, re.I) is not None


def passage_text(md):
    m = re.search(r"^### Passage:.*?$(.*?)(?=^### |\Z)", md, re.M | re.S)
    return m.group(1) if m else ""


def structure(n, d):
    parts = d.get("parts", [])
    need(d.get("lesson") == n, "declares lesson %r" % d.get("lesson"))
    need([p.get("number") for p in parts] == ["%02d" % i for i in range(1, 14)],
         "parts are not numbered 01 to 13")
    for i, p in enumerate(parts, 1):
        if i in SLUGS:
            need(p.get("slug") == SLUGS[i],
                 "part %02d is %r, must be %r" % (i, p.get("slug"), SLUGS[i]))
    if len(parts) == 13:
        need(parts[3]["slug"].startswith("grammar-"), "part 04 is not grammar-<topic>")
        need(not parts[4]["slug"].startswith("grammar"), "part 05 is not the pronunciation part")
        need(parts[4].get("segments"), "part 05 has no audio")

    games = d.get("games", [])
    need([g.get("style") for g in games] == lane.GAME_STYLES, "the five games differ")
    need([g.get("number") for g in games] == [str(i) for i in range(14, 19)],
         "games are not numbered 14 to 18")
    need(d.get("skills") == SKILLS, "skills line is %r" % d.get("skills"))
    need(d.get("footer") == d.get("title"), "footer does not match the title")
    need((d.get("full_section") or {}).get("parts") == ["01", "02", "07", "08"],
         "full_section must be 01, 02, 07, 08")

    icons = json.loads((ROOT / "icons.json").read_text(encoding="utf-8"))["icons"]
    vocab, recall = d.get("vocabulary", []), d.get("recall", [])
    words = [v["word"].lower() for v in vocab]
    need(sorted(words) == sorted(FROZEN[n]),
         "key words differ from the fixed list: %s"
         % sorted(set(words) ^ set(FROZEN[n])))
    for v in vocab:
        need(all(v.get(f) for f in ("word", "answer", "type", "meaning", "arabic")),
             "key word %r is missing a field" % v.get("word"))
    earlier = lane.key_words_before(13)
    for w in words:
        need(w not in earlier, "%r was taught in Lesson %s" % (w, earlier.get(w)))
    need(len(recall) == 5, "%d recalled words, must be 5" % len(recall))
    if n - 2 in FROZEN:
        owed = set(FROZEN[n - 2])
    else:
        src = lane.load(ROOT / ("lessons/lesson-%02d/lesson.json" % (n - 2)))
        owed = {v["word"].lower() for v in src["vocabulary"]}
    drawn = 0
    for v in vocab + recall:
        if v.get("icon"):
            drawn += 1
            need(v["icon"] in icons, "no drawing named %r" % v["icon"])
    need(drawn >= 6, "only %d drawn words; the memory game needs 6" % drawn)

    by = {p.get("slug"): p.get("markdown", "") for p in parts}
    md = by.get("passage", "")
    text = passage_text(md)
    counted = lane.words_in_passage(md) or 0
    head = re.search(r"\((\d+)\s+words\)", md)
    need(head and int(head.group(1)) == d.get("passage_words"),
         "passage heading and passage_words disagree")
    need(abs(counted - (d.get("passage_words") or 0)) <= 5,
         "declares %s words, counted %d" % (d.get("passage_words"), counted))
    need(MIN_WORDS <= counted <= MAX_WORDS,
         "passage is %d words, must be %d to %d" % (counted, MIN_WORDS, MAX_WORDS))
    for m in ("[A]", "[B]", "[C]", "[D]"):
        need(m in md, "passage has no %s" % m)
    for w in words:
        need(uses(w, text), "key word %r is not in the passage" % w)

    vocab_md = by.get("vocabulary", "")
    practice = vocab_md[vocab_md.lower().find("practice"):] if "practice" in vocab_md.lower() else ""
    exercises = "\n".join([practice] + [p.get("markdown", "") for p in parts
                                        if p["number"] in ("04", "05", "07", "08", "09", "10", "11")])
    for r in recall:
        w = r["word"].lower()
        need(w in owed, "%r is not one of Lesson %d's fourteen" % (w, n - 2))
        need(uses(w, text), "recalled word %r is not in the passage" % w)
        need(uses(w, exercises), "recalled word %r is in no exercise" % w)

    news = by.get("reading-the-news", "")
    links = set(re.findall(r"\]\((https://[^)\s]+)\)", news))
    need(len(links) >= 3, "part 06 links %d source(s), needs 3" % len(links))
    need("2026" in news, "part 06 gives no date")

    comp = by.get("comprehension", "")
    q = re.findall(r"^\*\*(\d+)\.\s*\(([^)]+)\)\*\*", comp, re.M)
    need([k for k, _ in q] == [str(i) for i in range(1, 11)],
         "comprehension is not questions 1 to 10")
    found = {t.strip().lower() for _, t in q}
    need(found == {t.lower() for t in lane.TYPES},
         "question types differ: %s" % sorted(found ^ {t.lower() for t in lane.TYPES}))
    notes.append("passage %d words, %d drawn words, %d sources" % (counted, drawn, len(links)))


def built(n, d):
    folder = ROOT / ("lessons/lesson-%02d" % n)
    want = {"00-lesson.pdf", "00-full-section.mp3", "README.md", "lesson.json", "build.py"}
    for p in d["parts"]:
        if p.get("sheet"):
            want.add("%s-%s.pdf" % (p["number"], p["slug"]))
        if p.get("audio"):
            want.add("%s-%s.mp3" % (p["number"], p["slug"]))
    games = {"%s-%s.html" % (g["number"], g["slug"]) for g in d["games"]}
    want |= games
    have = {p.name for p in folder.iterdir()}
    need(not want - have, "missing: %s" % sorted(want - have))
    need(not have - want, "files nothing asked for: %s" % sorted(have - want))
    for name in want & have:
        need((folder / name).stat().st_size > 0, "%s is empty" % name)
    for g in games & have:
        page = (folder / g).read_text(encoding="utf-8")
        need(page.count(BEACON) == 1, "%s carries the page-view loader %d times"
             % (g, page.count(BEACON)))
        need(not re.search(r"https?://(cdn|unpkg|fonts\.)", page), "%s loads from outside" % g)

    def flat(p):
        return p.read_bytes().replace(b"\r\n", b"\n")
    need(flat(folder / "build.py") == flat(ROOT / "lessons/lesson-12/build.py"),
         "build.py is not the shared copy")
    mb = sum(p.stat().st_size for p in folder.iterdir()) / 1e6
    need(mb <= MAX_FOLDER_MB, "folder is %.1f MB, over %.1f" % (mb, MAX_FOLDER_MB))
    cat = json.loads((ROOT / "app/catalog.json").read_text(encoding="utf-8"))
    need(any(c["slug"] == "lesson-%02d" % n for c in cat["courses"]),
         "app/catalog.json does not list the lesson")
    notes.append("folder %.1f MB, %d files" % (mb, len(want)))


def branch(n):
    """Only this lesson's own files may be in this branch's own commits."""
    out = subprocess.run(["git", "log", "--no-merges", "--name-only", "--format=",
                          "HEAD", "--not", "main", "origin/main"],
                         cwd=ROOT, capture_output=True, text=True).stdout.split("\n")
    ok = re.compile(r"^(lessons/lesson-%02d/.*|docs/LESSON-%02d-[^/]*|app/catalog\.json|sw\.js)$" % (n, n))
    stray = sorted({p for p in out if p and not ok.match(p)})
    need(not stray, "this branch changed files that are not its own: %s" % stray[:8])


def main():
    nums = [int(a) for a in sys.argv[1:] if a.isdigit()]
    if len(nums) != 1 or nums[0] not in FROZEN:
        print(__doc__)
        return 2
    n = nums[0]
    path = ROOT / ("lessons/lesson-%02d/lesson.json" % n)
    if not path.exists():
        print("FAIL  %s does not exist" % path)
        return 1
    d = json.loads(path.read_text(encoding="utf-8"))
    structure(n, d)
    if "--built" in sys.argv:
        built(n, d)
    if "--branch" in sys.argv:
        branch(n)
    for line in notes:
        print("      " + line)
    for line in fails:
        print("FAIL  " + line)
    print("Lesson %d: %s" % (n, "%d check(s) failed" % len(fails) if fails else "every check passed"))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
