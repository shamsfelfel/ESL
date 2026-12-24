#!/usr/bin/env python3
"""Refresh app/catalog.json and sw.js so that only the new lesson moves.

    python scripts/refresh_app.py

make_catalog.py measures the files in the working copy, and Windows checks the
generated games out with CRLF line endings, so every run here used to move about
forty byte figures belonging to lessons nobody had touched. GitHub Pages serves
the committed bytes, which are LF. This puts the shipped text files back to LF
in the working copy first -- git sees no change, because that is what it already
stores -- and then runs the two generators in their proper order.

It then compares the catalogue with the committed one and names every lesson
whose entry moved. Exit status is 1 if a lesson that was already published
moved, because that is never what adding a lesson should do.
"""
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEXT = {".html", ".css", ".js", ".json", ".webmanifest", ".svg"}
CATALOG = ROOT / "app" / "catalog.json"
WORKER = ROOT / "sw.js"


def to_lf(path):
    raw = path.read_bytes()
    if b"\r\n" not in raw:
        return 0
    path.write_bytes(raw.replace(b"\r\n", b"\n"))
    return 1


def shipped_text():
    for name in ("index.html", "manifest.webmanifest"):
        yield ROOT / name
    for path in (ROOT / "app").rglob("*"):
        if path.is_file() and path.suffix in TEXT:
            yield path
    for folder in ("lessons", "tests"):
        yield from (ROOT / folder).glob("*/[0-9][0-9]-*.html")


def settle(paths):
    """Tell git the LF copies are the same files, so status stays readable.

    Only files with no real difference are touched: anything you have actually
    edited keeps showing as modified.
    """
    real = subprocess.run(["git", "diff", "--numstat"], cwd=ROOT,
                          capture_output=True, text=True).stdout
    changed = {line.split("\t")[-1] for line in real.splitlines()
               if "\t" in line and not line.startswith("0\t0\t")}
    tracked = set(subprocess.run(["git", "ls-files"], cwd=ROOT, text=True,
                                 capture_output=True).stdout.splitlines())
    same = [p.relative_to(ROOT).as_posix() for p in paths]
    same = [p for p in same if p in tracked and p not in changed]
    if same:
        subprocess.run(["git", "add", "--"] + same, cwd=ROOT,
                       capture_output=True)


def entries(text):
    return {c["slug"]: c for c in json.loads(text)["courses"]}


def main():
    flipped = [p for p in shipped_text() if to_lf(p)]
    settle([p for p in flipped if p != CATALOG])
    print("line endings   %d shipped text file(s) put back to LF" % len(flipped))

    for script in ("make_catalog.py", "scripts/build-sw.py"):
        run = subprocess.run([sys.executable, "-B", script], cwd=ROOT,
                             capture_output=True, text=True, encoding="utf-8",
                             errors="replace")
        if run.returncode:
            print(run.stdout + run.stderr)
            print("FAIL  %s" % script)
            return 1
        to_lf(CATALOG)            # Python writes CRLF on Windows
        to_lf(WORKER)
        print("ran            %s" % script)

    committed = subprocess.run(["git", "show", "HEAD:app/catalog.json"],
                               cwd=ROOT, capture_output=True)
    before = entries(committed.stdout.decode("utf-8"))
    after = entries(CATALOG.read_text(encoding="utf-8"))
    new = sorted(set(after) - set(before))
    gone = sorted(set(before) - set(after))
    moved = sorted(s for s in before if s in after and before[s] != after[s])
    print("new            %s" % (", ".join(new) or "none"))
    print("moved          %s" % (", ".join(moved) or "none"))
    if gone:
        print("FAIL  no longer listed: %s" % ", ".join(gone))
    if moved:
        print("CHECK  a published entry moved. Expected only if you rebuilt it "
              "on purpose.")
    return 1 if gone or moved else 0


if __name__ == "__main__":
    sys.exit(main())
