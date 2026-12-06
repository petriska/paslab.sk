#!/usr/bin/env python3
"""Check a Hugo build of the PASLAB site. Exits 1 on the first failed group."""

import sys
from html.parser import HTMLParser
from pathlib import Path

REQUIRED = [
    "index.html",
    "CNAME",
    "projekty/index.html",
    "projekty/qtpals/index.html",
    "projekty/qtcdb2/index.html",
    "projekty/cdbtools/index.html",
    "dokumentacia/index.html",
    "dokumentacia/qtpals/index.html",
    "dokumentacia/qtpals/dosky-drs4/index.html",
    "dokumentacia/qtpals/cfd/index.html",
    "dokumentacia/qtpals/kalibracia/index.html",
    "dokumentacia/qtpals/repozitar/index.html",
    "dokumentacia/qtcdb2/index.html",
    "dokumentacia/cdbtools/index.html",
    "dokumentacia/tutorialy/index.html",
    "dokumentacia/tutorialy/nastavenie-drs4-v4-v-qtpals/index.html",
    "dokumentacia/videa/index.html",
    "dokumentacia/videa/qtpals-uvod/index.html",
    "dokumentacia/videa/kalibracia-drs4/index.html",
    "blog/index.html",
    "blog/index.xml",
    "o-mne/index.html",
    "spolupraca/index.html",
    "en/index.html",
    "en/projects/index.html",
    "en/projects/qtpals/index.html",
    "en/projects/qtcdb2/index.html",
    "en/projects/cdbtools/index.html",
    "en/docs/index.html",
    "en/docs/qtpals/index.html",
    "en/docs/qtpals/drs4-boards/index.html",
    "en/docs/qtpals/cfd/index.html",
    "en/docs/qtpals/calibration/index.html",
    "en/docs/qtpals/repository/index.html",
    "en/docs/qtcdb2/index.html",
    "en/docs/cdbtools/index.html",
    "en/docs/tutorials/index.html",
    "en/docs/tutorials/setting-up-drs4-v4-in-qtpals/index.html",
    "en/docs/videos/index.html",
    "en/docs/videos/qtpals-intro/index.html",
    "en/docs/videos/drs4-calibration/index.html",
    "en/blog/index.html",
    "en/blog/index.xml",
    "en/about/index.html",
    "en/collaboration/index.html",
    "sitemap.xml",
    "404.html",
]

ABSENT = [
    "blog/casova-kalibracia-drs4-v4-adalm-pluto/index.html",
]

NAV_SK = ["Projekty", "Dokumentácia", "Blog", "O mne", "Spolupráca"]
NAV_EN = ["Projects", "Docs", "Blog", "About", "Collaboration"]


class Refs(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []

    def handle_starttag(self, tag, attrs):
        if tag not in ("a", "img", "script", "link"):
            return
        data = dict(attrs)
        for key in ("href", "src"):
            if data.get(key):
                self.refs.append(data[key])


def resolve(html: Path, root: Path, ref: str) -> Path | None:
    path = ref.split("#", 1)[0].split("?", 1)[0]
    if path == "" or ref.startswith(("#", "mailto:", "data:", "javascript:")):
        return None
    if path.startswith(("http://", "https://", "//")):
        return None
    if path.startswith("/"):
        target = (root / path.lstrip("/")).resolve()
    else:
        target = (html.parent / path).resolve()
    if target.is_dir():
        target = target / "index.html"
    return target


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: check_site.py PUBLIC_DIR", file=sys.stderr)
        return 2
    root = Path(sys.argv[1]).resolve()
    errors = []

    for rel in REQUIRED:
        if not (root / rel).is_file():
            errors.append(f"missing {rel}")
    for rel in ABSENT:
        if (root / rel).exists():
            errors.append(f"draft was published: {rel}")

    cname = root / "CNAME"
    if cname.is_file() and cname.read_text(encoding="utf-8").strip() != "paslab.sk":
        errors.append(f"CNAME is {cname.read_text(encoding='utf-8')!r}, expected paslab.sk")

    sk = (root / "index.html").read_text(encoding="utf-8") if (root / "index.html").is_file() else ""
    en = (root / "en/index.html").read_text(encoding="utf-8") if (root / "en/index.html").is_file() else ""
    if 'lang="sk"' not in sk and "lang=sk" not in sk:
        errors.append("Slovak home is missing lang=sk")
    if 'lang="en"' not in en and "lang=en" not in en:
        errors.append("English home is missing lang=en")
    for label in NAV_SK:
        if label not in sk:
            errors.append(f"Slovak home nav missing {label}")
    for label in NAV_EN:
        if label not in en:
            errors.append(f"English home nav missing {label}")
    if "QtPALS" not in sk:
        errors.append("Slovak home does not mention QtPALS")
    if "QtCDB2" in sk:
        errors.append("Slovak home features QtCDB2; only QtPALS should be featured")

    qtpals = root / "projekty/qtpals/index.html"
    if qtpals.is_file():
        text = qtpals.read_text(encoding="utf-8")
        for needle in (
            "/dokumentacia/qtpals/",
            "DRS4 V4",
            "trojdetektor",
            "https://sourceforge.net/projects/qtpals/",
        ):
            if needle not in text:
                errors.append(f"QtPALS page missing {needle}")
        if "TODO-qtpals" in text:
            errors.append("QtPALS page still has the SourceForge placeholder")

    for html in root.rglob("*.html"):
        text = html.read_text(encoding="utf-8", errors="replace")
        if "youtube.com" in text or "youtube-nocookie" in text:
            errors.append(f"unexpected YouTube URL in {html.relative_to(root)}")
        for banned in ("ÚJFI", "UJFI", "FEI STU", "fei.stuba"):
            if banned in text:
                errors.append(f"unexpected institution string {banned} in {html.relative_to(root)}")
        parser = Refs()
        parser.feed(text)
        for ref in parser.refs:
            target = resolve(html, root, ref)
            if target is None:
                continue
            try:
                target.relative_to(root)
            except ValueError:
                errors.append(f"{html.relative_to(root)} links outside the site: {ref}")
                continue
            if not target.is_file():
                errors.append(f"{html.relative_to(root)} -> {ref}")

    if errors:
        print(f"{len(errors)} problem(s):")
        for item in errors:
            print(f"  {item}")
        return 1
    print(f"ok: {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
