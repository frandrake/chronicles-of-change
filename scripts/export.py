# /// script
# requires-python = ">=3.11"
# dependencies = ["markdownify==1.2.2", "beautifulsoup4==4.15.0", "PyYAML==6.0.3"]
# ///
"""Export the Chronicles of Change archive into this repository as clean Markdown.

Source of truth: the francescofederico.com Astro content collection
(src/content/newsletter/*.md), which a daily VPS job syncs from Substack and which
carries the restored LinkedIn publication dates. This script never calls Substack.

Output is deterministic: running it twice on the same source changes nothing, so a
commit only happens when an issue really was added, edited or removed.
"""

from __future__ import annotations

import argparse
import html
import os
import json
import re
import shutil
import sys
from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path

import yaml
from bs4 import BeautifulSoup
from markdownify import markdownify

REPO = Path(__file__).resolve().parent.parent
DEFAULT_SOURCE = Path("/root/francescofederico.com/src/content/newsletter")
SITE = "https://www.francescofederico.com"
REPO_URL = "https://github.com/frandrake/chronicles-of-change"
AUTHOR = "Francesco Federico"
PUBLICATION = "Chronicles of Change"
LICENCE = "CC-BY-4.0"
# Refuse to mirror a source that suddenly shrank: a broken upstream sync must not
# delete half the public archive.
MIN_ISSUES = 100
MAX_DROP = 5

DROP_SELECTORS = [
    ".subscription-widget-wrap-editor",
    ".subscription-widget-wrap",
    ".button-wrapper",
    ".image-link-expand",
    ".icon-container",
    "svg",
    "script",
    "style",
    "form",
]


@dataclass
class Issue:
    slug: str
    title: str
    description: str
    day: date
    date_source: str
    substack_url: str
    word_count: int
    body: str

    @property
    def url(self) -> str:
        return f"{SITE}/newsletter/{self.slug}"

    @property
    def relpath(self) -> str:
        return f"issues/{self.day.year}/{self.day.isoformat()}-{self.slug}.md"


def parse_source(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        raise ValueError(f"{path.name}: no frontmatter")
    return yaml.safe_load(m.group(1)), m.group(2)


def to_date(value) -> date:
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    return datetime.fromisoformat(str(value).replace("Z", "+00:00")).date()


def clean_html(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")
    for sel in DROP_SELECTORS:
        for node in soup.select(sel):
            node.decompose()
    # Substack wraps each image in <a class="image-link"><picture>…<img></picture></a>
    # plus a <figcaption>. Reduce to a bare <img> and an italic caption paragraph.
    for fig in soup.select("figure"):
        img = fig.find("img")
        cap = fig.find("figcaption")
        new = soup.new_tag("div")
        if img and img.get("src"):
            alt = (img.get("alt") or (cap.get_text(" ", strip=True) if cap else "") or "Image").strip()
            new.append(soup.new_tag("img", src=img["src"], alt=alt))
        if cap and cap.get_text(strip=True):
            p = soup.new_tag("p")
            em = soup.new_tag("em")
            em.string = cap.get_text(" ", strip=True)
            p.append(em)
            new.append(p)
        fig.replace_with(new)
    return str(soup)


def to_markdown(html: str) -> str:
    md = markdownify(clean_html(html), heading_style="ATX", bullets="-", strip=["picture", "source"])
    md = md.replace(" ", " ")
    md = re.sub(r"[ \t]+\n", "\n", md)
    md = re.sub(r"\n{3,}", "\n\n", md)
    return md.strip() + "\n"


def load_issues(source: Path) -> list[Issue]:
    issues = []
    for path in sorted(source.glob("*.md")):
        fm, body = parse_source(path)
        if not fm.get("complete", False):
            print(f"WARN {path.name}: marked incomplete upstream, exported anyway", file=sys.stderr)
        issues.append(
            Issue(
                slug=fm["slug"],
                title=str(fm["title"]).strip(),
                description=html.unescape(str(fm.get("description") or "")).strip(),
                day=to_date(fm["pubDate"]),
                date_source=fm.get("pubDateSource") or "substack",
                substack_url=fm["canonicalUrl"],
                word_count=int(fm.get("wordcount") or 0),
                body=to_markdown(body),
            )
        )
    issues.sort(key=lambda i: (i.day, i.slug), reverse=True)
    return issues


def frontmatter(i: Issue) -> str:
    data = {
        "title": i.title,
        "description": i.description,
        "date": i.day.isoformat(),
        "date_source": i.date_source,
        "author": AUTHOR,
        "publication": PUBLICATION,
        "slug": i.slug,
        "url": i.url,
        "substack_url": i.substack_url,
        "word_count": i.word_count,
        "licence": LICENCE,
    }
    return "---\n" + yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=1000) + "---\n"


def shift_headings(md: str, top: int) -> str:
    """Re-level headings so the body's highest heading becomes level `top`, and drop
    Substack's bold-inside-heading markup."""
    md = re.sub(r"^(#{1,6}) \*\*(.+?)\*\*\s*$", r"\1 \2", md, flags=re.M)
    levels = [len(m) for m in re.findall(r"^(#{1,6}) ", md, flags=re.M)]
    if not levels:
        return md
    delta = top - min(levels)
    return re.sub(r"^(#{1,6}) ", lambda m: "#" * max(1, min(6, len(m.group(1)) + delta)) + " ", md, flags=re.M)


def issue_doc(i: Issue) -> str:
    head = f"# {i.title}\n\n"
    if i.description:
        head += f"*{i.description}*\n\n"
    head += f"By {AUTHOR} · {PUBLICATION} · {i.day.isoformat()} · [Read on francescofederico.com]({i.url})\n\n"
    return frontmatter(i) + "\n" + head + shift_headings(i.body, 2)


def bundle_entry(i: Issue) -> str:
    """One issue inside a multi-issue file: issue title at H2, its sections from H3."""
    body = shift_headings(i.body, 3)
    meta = f"Date: {i.day.isoformat()}  \nURL: {i.url}  \nAuthor: {AUTHOR}\n"
    if i.description:
        meta += f"\n> {i.description}\n"
    return f"## {i.title}\n\n{meta}\n{body}\n---\n\n"


def readme(issues: list[Issue]) -> str:
    first, last = issues[-1].day, issues[0].day
    out = [
        f"# {PUBLICATION}: the complete archive",
        "",
        f"Every published issue of *{PUBLICATION}*, the newsletter by {AUTHOR} on generative AI, "
        "agentic AI and enterprise marketing transformation, as clean Markdown. "
        f"{len(issues)} issues, {first.isoformat()} to {last.isoformat()}.",
        "",
        f"- Read online: <{SITE}/newsletter>",
        "- Subscribe: <https://chroniclesofchange.substack.com>",
        "- Whole archive in one file: [`llms-full.txt`](llms-full.txt) · one file per year: [`bundles/`](bundles/)",
        "- Machine-readable index: [`index.json`](index.json) · crawler summary: [`llms.txt`](llms.txt)",
        "",
        "Each issue lives at `issues/YYYY/YYYY-MM-DD-slug.md` with YAML frontmatter (title, date, "
        "canonical URL, Substack URL, word count). Dates are the original publication dates; issues "
        "first published on LinkedIn carry `date_source: linkedin`. The archive is refreshed weekly from "
        "the published newsletter; edits here are overwritten.",
        "",
        "## Citing",
        "",
        f"Text © {AUTHOR}, licensed under [CC BY 4.0](LICENSE). Please cite the issue title, "
        f"{AUTHOR}, *{PUBLICATION}*, the date and the francescofederico.com URL.",
        "",
        "## Issues",
    ]
    year = None
    for i in issues:
        if i.day.year != year:
            year = i.day.year
            out += ["", f"### {year}", ""]
        desc = f" — {i.description}" if i.description else ""
        out.append(f"- {i.day.isoformat()} · [{i.title}]({i.relpath}){desc}")
    return "\n".join(out) + "\n"


def llms_txt(issues: list[Issue]) -> str:
    out = [
        f"# {PUBLICATION}",
        "",
        f"> The complete archive of {PUBLICATION}, {AUTHOR}'s newsletter on generative and agentic AI "
        f"in enterprise marketing, as Markdown ({len(issues)} issues, "
        f"{issues[-1].day.isoformat()} to {issues[0].day.isoformat()}). Licensed CC BY 4.0.",
        "",
        f"Canonical pages live at {SITE}/newsletter. Full text of every issue: {REPO_URL}/blob/main/llms-full.txt",
        "",
        "## Issues",
        "",
    ]
    for i in issues:
        desc = f": {i.description}" if i.description else ""
        out.append(f"- [{i.title}]({REPO_URL}/blob/main/{i.relpath}) ({i.day.isoformat()}){desc}")
    return "\n".join(out) + "\n"


def bundle(title: str, issues: list[Issue]) -> str:
    head = (
        f"# {title}\n\n{len(issues)} issues by {AUTHOR}, newest first. "
        f"Source: {REPO_URL} · Licence: CC BY 4.0\n\n---\n\n"
    )
    return head + "".join(bundle_entry(i) for i in issues)


def index_json(issues: list[Issue]) -> str:
    rows = [
        {
            "title": i.title,
            "description": i.description,
            "date": i.day.isoformat(),
            "date_source": i.date_source,
            "slug": i.slug,
            "path": i.relpath,
            "url": i.url,
            "substack_url": i.substack_url,
            "word_count": i.word_count,
        }
        for i in issues
    ]
    doc = {"publication": PUBLICATION, "author": AUTHOR, "licence": LICENCE, "count": len(rows), "issues": rows}
    return json.dumps(doc, ensure_ascii=False, indent=2) + "\n"


def write(path: Path, text: str, changed: list[str]) -> None:
    if path.exists() and path.read_text(encoding="utf-8") == text:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    changed.append(str(path.relative_to(REPO)))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--source", type=Path, default=Path(os.environ.get("COC_SOURCE", DEFAULT_SOURCE)))
    args = ap.parse_args()

    issues = load_issues(args.source)
    slugs = [i.slug for i in issues]
    if len(set(slugs)) != len(slugs):
        sys.exit("ABORT: duplicate slugs in source")

    existing = sorted((REPO / "issues").glob("*/*.md"))
    if len(issues) < MIN_ISSUES or (existing and len(existing) - len(issues) > MAX_DROP):
        sys.exit(f"ABORT: source has {len(issues)} issues, repo has {len(existing)}; refusing to mirror a shrunken source")

    changed: list[str] = []
    wanted = set()
    for i in issues:
        wanted.add(i.relpath)
        write(REPO / i.relpath, issue_doc(i), changed)
    for p in existing:
        rel = str(p.relative_to(REPO))
        if rel not in wanted:
            p.unlink()
            changed.append(f"{rel} (removed)")

    years = sorted({i.day.year for i in issues}, reverse=True)
    bundles_dir = REPO / "bundles"
    if bundles_dir.exists():
        for p in bundles_dir.glob("*.md"):
            if p.stem not in {str(y) for y in years}:
                p.unlink()
                changed.append(f"{p.relative_to(REPO)} (removed)")
    for y in years:
        write(bundles_dir / f"{y}.md", bundle(f"{PUBLICATION} — {y}", [i for i in issues if i.day.year == y]), changed)

    write(REPO / "README.md", readme(issues), changed)
    write(REPO / "llms.txt", llms_txt(issues), changed)
    write(REPO / "llms-full.txt", bundle(f"{PUBLICATION} — complete archive", issues), changed)
    write(REPO / "index.json", index_json(issues), changed)

    print(f"{len(issues)} issues; {len(changed)} file(s) changed")
    for c in changed:
        print(f"  {c}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
