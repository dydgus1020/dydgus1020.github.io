"""Build the PDF CV from the homepage sources.

Reads _config.yml (author), _data/cv.yml, and the _publications, _talks and
_teaching collections, writes scripts/cv/build/collections.json, and runs
Typst on scripts/cv/cv.typ.

Usage:
    python scripts/cv/build_cv.py [--out files/Yonghyeon_Jeon_CV.pdf]
                                  [--private path/to/private.yml]

--private adds fields that must not appear in the public PDF (for example a
phone number). Keep that file and its PDF outside this repository.
"""

import argparse
import datetime as dt
import html
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
OWNER = "Yonghyeon Jeon"


def front_matter(path):
    """Parse the simple `key: value` front matter used in this repository."""
    text = path.read_text(encoding="utf-8-sig")
    m = re.match(r"---\s*\n(.*?)\n---", text, re.S)
    data = {}
    if not m:
        return data
    for line in m.group(1).splitlines():
        km = re.match(r"([A-Za-z_][\w-]*)\s*:\s*(.*)$", line)
        if not km:
            continue
        key, val = km.group(1), km.group(2).strip()
        if len(val) >= 2 and val[0] == val[-1] and val[0] in "'\"":
            q = val[0]
            val = val[1:-1]
            val = val.replace("''", "'") if q == "'" else val.replace('\\"', '"')
        data[key] = val
    return data


def collection(name):
    items = []
    for p in sorted((ROOT / f"_{name}").glob("*.md")):
        fm = front_matter(p)
        fm["_file"] = p.name
        items.append(fm)
    items.sort(key=lambda x: (x.get("date", ""), x["_file"]), reverse=True)
    return items


TYPST_SPECIAL = re.compile(r"([\\#*_`$<>@\[\]~=/+-])")


def esc(text):
    """Escape plain text for Typst markup."""
    out = TYPST_SPECIAL.sub(r"\\\1", text)
    # keep en dashes written as "--" in the sources
    return out.replace("\\-\\-", "–")


def html_to_typst(src):
    """Convert the small HTML subset used in citations to Typst markup."""
    parts = []
    pos = 0
    for m in re.finditer(r'<i>(.*?)</i>|<a href="([^"]+)">(.*?)</a>', src):
        parts.append(esc(html.unescape(src[pos:m.start()])))
        if m.group(1) is not None:
            parts.append("#emph[" + esc(html.unescape(m.group(1))) + "]")
        else:
            url = html.unescape(m.group(2))
            label = url.replace("https://doi.org/", "doi:")
            parts.append('#link("' + url.replace('"', '\\"') + '")[' + esc(label) + "]")
        pos = m.end()
    parts.append(esc(html.unescape(src[pos:])))
    out = "".join(parts)
    return out.replace(esc(OWNER), "#strong[" + esc(OWNER) + "]")


def month_year(date):
    try:
        return dt.date.fromisoformat(date).strftime("%b. %Y").replace("May.", "May")
    except ValueError:
        return date


def author_config():
    text = (ROOT / "_config.yml").read_text(encoding="utf-8")
    block = text.split("\nauthor:", 1)[1]
    out = {}
    for key in ("name", "email", "googlescholar", "orcid"):
        m = re.search(rf"^\s+{key}\s*:\s*\"?([^\"#\n]*)\"?", block, re.M)
        out[key] = m.group(1).strip() if m else ""
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "files" / "Yonghyeon_Jeon_CV.pdf"))
    ap.add_argument("--private", default="")
    args = ap.parse_args()

    pubs = collection("publications")
    published = [p for p in pubs if p.get("category") != "submitted"]
    submitted = [p for p in pubs if p.get("category") == "submitted"]

    data = {
        "author": author_config(),
        "updated": dt.date.today().strftime("%B %Y"),
        "published": [{"citation": html_to_typst(p["citation"])} for p in published],
        "submitted": [
            {"citation": html_to_typst(p["citation"]), "status": p.get("pub_status", "")}
            for p in submitted
        ],
        "talks": [
            {
                "title": esc(t["title"]),
                "venue": esc(t.get("venue", "")),
                "location": esc(t.get("location", "")),
                "date": month_year(t.get("date", "")),
            }
            for t in collection("talks")
        ],
        "teaching": [
            {
                "period": esc(t.get("period", "")),
                "title": esc(t.get("title", "")),
                "duties": esc(t.get("duties", "")),
            }
            for t in collection("teaching")
        ],
    }

    build = HERE / "build"
    build.mkdir(exist_ok=True)
    (build / "collections.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")

    cmd = ["typst", "compile", "--root", str(ROOT), str(HERE / "cv.typ"), args.out]
    if args.private:
        priv = build / "private.yml"
        shutil.copyfile(args.private, priv)
        cmd[2:2] = ["--input", "private=1"]
    typst = shutil.which("typst")
    if not typst:
        sys.exit("typst not found on PATH")
    cmd[0] = typst
    try:
        subprocess.run(cmd, check=True)
    finally:
        priv = build / "private.yml"
        if priv.exists():
            priv.unlink()
    print("wrote", args.out)


if __name__ == "__main__":
    main()
