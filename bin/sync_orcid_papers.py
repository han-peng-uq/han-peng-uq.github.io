#!/usr/bin/env python3
"""Sync new publications from ORCID into _papers/*.md using Crossref / arXiv APIs.

Uses only the Python 3 standard library so GitHub Actions requires zero pip installs.
"""

from __future__ import annotations

import html
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAPERS_DIR = ROOT / "_papers"
ORCID_ID = os.environ.get("ORCID_ID", "0009-0002-9941-4969").strip()
USER_AGENT = "han-peng-uq-site-sync/1.0 (https://han-peng-uq.github.io; mailto:hpengak@connect.ust.hk)"

TOPIC_KEYWORDS: dict[str, tuple[str, ...]] = {
    "stochastic-surrogate-modeling": (
        "stochastic surrogate",
        "stochastic simulator",
        "mixture density",
        "mdn",
        "stochastic emulation",
        "conditional distribution",
        "distributional",
        "seed-to-seed",
    ),
    "active-learning": (
        "active learning",
        "sequential design",
        "design of experiment",
        "doe",
        "sensor placement",
        "stepwise uncertainty reduction",
        "expected variance reduction",
        "adaptive",
    ),
    "reliability-analysis": (
        "reliability",
        "failure probability",
        "importance sampling",
        "limit state",
        "limit-state",
        "seismic risk",
        "rare failure",
        "tail",
    ),
    "uncertainty-quantification": (
        "uncertainty",
        "uq",
        "aleatoric",
        "epistemic",
        "bayesian",
        "probability density evolution",
        "pdem",
        "pinn",
        "physics-informed",
    ),
}


def http_get(url: str, accept: str = "application/json") -> bytes:
    req = urllib.request.Request(
        url,
        headers={
            "Accept": accept,
            "User-Agent": USER_AGENT,
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read()


def normalize_title(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", title.lower())


def clean_text(text: str) -> str:
    if not text:
        return ""
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def split_sentences(text: str) -> list[str]:
    if not text:
        return []
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9])", text.strip())
    return [p.strip() for p in parts if p.strip()]


def slugify(text: str, max_words: int = 6) -> str:
    words = re.findall(r"[a-z0-9]+", text.lower())
    stop = {"a", "an", "the", "of", "for", "in", "on", "with", "and", "to", "via", "using", "based"}
    filtered = [w for w in words if w not in stop] or words
    return "-".join(filtered[:max_words]) or "paper"


def yaml_scalar(value: str) -> str:
    if not value:
        return '""'
    needs_quotes = (
        any(ch in value for ch in (":", "#", "{", "}", "[", "]", ",", "&", "*", "!", "|", ">", "'", '"', "%", "@", "`"))
        or value.startswith((" ", "-"))
        or value.endswith(" ")
    )
    if needs_quotes:
        escaped = value.replace("\\", "\\\\").replace('"', '\\"')
        return f'"{escaped}"'
    return value


def load_existing_papers() -> tuple[set[str], set[str], set[str], set[str]]:
    dois: set[str] = set()
    arxivs: set[str] = set()
    titles: set[str] = set()
    slugs: set[str] = set()

    for path in PAPERS_DIR.glob("*.md"):
        slugs.add(path.stem)
        text = path.read_text(encoding="utf-8")
        m_doi = re.search(r"^doi:\s*(.+)$", text, re.MULTILINE)
        if m_doi:
            dois.add(m_doi.group(1).strip().strip("\"'").lower())
        m_arxiv = re.search(r"^arxiv:\s*(.+)$", text, re.MULTILINE)
        if m_arxiv:
            arxivs.add(re.sub(r"v\d+$", "", m_arxiv.group(1).strip().strip("\"'").lower()))
        m_title = re.search(r"^title:\s*(.+)$", text, re.MULTILINE)
        if m_title:
            titles.add(normalize_title(m_title.group(1).strip().strip("\"'")))
    return dois, arxivs, titles, slugs


def infer_topics(title: str, abstract: str) -> list[str]:
    haystack = f"{title} {abstract}".lower()
    matched = [
        topic
        for topic, keywords in TOPIC_KEYWORDS.items()
        if any(kw in haystack for kw in keywords)
    ]
    return matched or ["uncertainty-quantification"]


def fetch_crossref(doi: str) -> dict | None:
    url = f"https://api.crossref.org/works/{urllib.parse.quote(doi, safe='')}"
    try:
        data = json.loads(http_get(url).decode("utf-8"))["message"]
    except (urllib.error.URLError, KeyError, json.JSONDecodeError) as exc:
        print(f"Crossref lookup failed for {doi}: {exc}", file=sys.stderr)
        return None

    title = clean_text((data.get("title") or [""])[0])
    if not title:
        return None

    authors = []
    for a in data.get("author") or []:
        given = (a.get("given") or "").strip()
        family = (a.get("family") or "").strip()
        full = f"{given} {family}".strip()
        if full:
            authors.append(full)

    journal = clean_text((data.get("container-title") or [""])[0]) or "Preprint"

    date_parts = None
    for field in ("published-print", "published-online", "issued", "created"):
        dp = (data.get(field) or {}).get("date-parts")
        if dp and dp[0]:
            date_parts = dp[0]
            break
    year = int(date_parts[0]) if date_parts else 2026
    month = int(date_parts[1]) if date_parts and len(date_parts) >= 2 else 1
    published_on = f"{year:04d}-{month:02d}"

    volume = str(data.get("volume") or "").strip()
    issue = str(data.get("issue") or "").strip()
    article_number = str(data.get("article-number") or "").strip()

    first_page = ""
    last_page = ""
    page_str = str(data.get("page") or "").strip()
    if page_str:
        if "-" in page_str:
            parts = [p.strip() for p in re.split(r"[-–]", page_str, maxsplit=1)]
            if len(parts) == 2 and parts[0] and parts[1]:
                first_page, last_page = parts[0], parts[1]
        elif not article_number:
            article_number = page_str

    abstract = clean_text(data.get("abstract") or "")

    return {
        "title": title,
        "authors": authors,
        "journal": journal,
        "year": year,
        "published_on": published_on,
        "volume": volume,
        "issue": issue,
        "first_page": first_page,
        "last_page": last_page,
        "article_number": article_number,
        "doi": doi,
        "arxiv": "",
        "abstract": abstract,
    }


def fetch_arxiv(arxiv_id: str) -> dict | None:
    clean_id = re.sub(r"^arxiv:", "", arxiv_id, flags=re.IGNORECASE).strip()
    clean_id = re.sub(r"v\d+$", "", clean_id)
    url = f"https://export.arxiv.org/api/query?id_list={urllib.parse.quote(clean_id)}"
    try:
        xml_bytes = http_get(url, accept="application/atom+xml")
    except urllib.error.URLError as exc:
        print(f"arXiv lookup failed for {clean_id}: {exc}", file=sys.stderr)
        return None

    ns = {"atom": "http://www.w3.org/2005/Atom"}
    root = ET.fromstring(xml_bytes)
    entry = root.find("atom:entry", ns)
    if entry is None:
        return None

    title = clean_text(entry.findtext("atom:title", default="", namespaces=ns))
    if not title:
        return None

    authors = [
        clean_text(a.findtext("atom:name", default="", namespaces=ns))
        for a in entry.findall("atom:author", ns)
    ]
    authors = [a for a in authors if a]

    published = entry.findtext("atom:published", default="", namespaces=ns)
    m_date = re.match(r"(\d{4})-(\d{2})", published)
    year = int(m_date.group(1)) if m_date else 2026
    published_on = f"{m_date.group(1)}-{m_date.group(2)}" if m_date else f"{year:04d}-01"

    abstract = clean_text(entry.findtext("atom:summary", default="", namespaces=ns))

    return {
        "title": title,
        "authors": authors,
        "journal": f"arXiv preprint arXiv:{clean_id}",
        "year": year,
        "published_on": published_on,
        "volume": "",
        "issue": "",
        "first_page": "",
        "last_page": "",
        "article_number": "",
        "doi": "",
        "arxiv": clean_id,
        "abstract": abstract,
    }


def build_bibkey(authors: list[str], year: int, title: str) -> str:
    first_surname = "author"
    if authors:
        first_surname = re.sub(r"[^a-z]+", "", authors[0].split()[-1].lower()) or "author"
    first_word = slugify(title, max_words=1)
    return f"{first_surname}{year}{first_word}"


def render_paper_markdown(meta: dict, slug: str) -> str:
    sentences = split_sentences(meta["abstract"])
    description = sentences[0] if sentences else f"Research article published in {meta['journal']}."
    summary = " ".join(sentences[:2]) if sentences else description
    topics = infer_topics(meta["title"], meta["abstract"])
    bibkey = build_bibkey(meta["authors"], meta["year"], meta["title"])

    lines = [
        "---",
        f"title: {yaml_scalar(meta['title'])}",
        f"description: {yaml_scalar(description)}",
        f"permalink: /publications/{slug}/",
        f"authors: [{', '.join(meta['authors'])}]",
        f"journal: {yaml_scalar(meta['journal'])}",
        f"year: {meta['year']}",
        f'published_on: "{meta["published_on"]}"',
    ]
    if meta["volume"]:
        lines.append(f"volume: {meta['volume']}")
    if meta["issue"]:
        lines.append(f"issue: {meta['issue']}")
    if meta["first_page"] and meta["last_page"]:
        lines.append(f"first_page: {meta['first_page']}")
        lines.append(f"last_page: {meta['last_page']}")
    elif meta["article_number"]:
        lines.append(f"article_number: {meta['article_number']}")
    if meta["doi"]:
        lines.append(f"doi: {meta['doi']}")
    if meta["arxiv"]:
        lines.append(f'arxiv: "{meta["arxiv"]}"')
    lines.append(f"bibkey: {bibkey}")
    lines.append("featured: false")
    lines.append(f"topics: [{', '.join(topics)}]")
    if meta["abstract"]:
        lines.append("abstract: >-")
        lines.append(f"  {meta['abstract']}")
    if meta["arxiv"]:
        lines.append("resources:")
        lines.append(f"  - label: arXiv preprint (arXiv:{meta['arxiv']})")
        lines.append(f"    url: https://arxiv.org/abs/{meta['arxiv']}")
    lines.extend(
        [
            "---",
            "",
            '{{ page.authors | join: ", " }}',
            "",
            "## Paper summary",
            "",
            summary,
            "",
            "{% include paper-details.liquid %}",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    existing_dois, existing_arxivs, existing_titles, existing_slugs = load_existing_papers()

    orcid_url = f"https://pub.orcid.org/v3.0/{ORCID_ID}/works"
    works = json.loads(http_get(orcid_url).decode("utf-8"))
    groups = works.get("group") or []

    created: list[str] = []
    for group in groups:
        summaries = group.get("work-summary") or []
        if not summaries:
            continue

        doi = ""
        arxiv_id = ""
        raw_title = ""
        for s in summaries:
            if not raw_title:
                raw_title = (((s.get("title") or {}).get("title") or {}).get("value") or "").strip()
            for ext in (s.get("external-ids") or {}).get("external-id") or []:
                ext_type = (ext.get("external-id-type") or "").lower()
                ext_val = (ext.get("external-id-value") or "").strip()
                if ext_type == "doi" and not doi:
                    doi = ext_val.lower()
                elif ext_type == "arxiv" and not arxiv_id:
                    arxiv_id = re.sub(r"^arxiv:", "", ext_val, flags=re.IGNORECASE).strip()
                    arxiv_id = re.sub(r"v\d+$", "", arxiv_id)

        if doi and doi in existing_dois:
            continue
        if arxiv_id and arxiv_id.lower() in existing_arxivs:
            continue
        if raw_title and normalize_title(raw_title) in existing_titles:
            continue

        meta = None
        if doi:
            meta = fetch_crossref(doi)
        elif arxiv_id:
            meta = fetch_arxiv(arxiv_id)

        if not meta:
            continue
        if normalize_title(meta["title"]) in existing_titles:
            continue

        base_slug = slugify(meta["title"])
        slug = base_slug
        idx = 2
        while slug in existing_slugs:
            slug = f"{base_slug}-{idx}"
            idx += 1

        target = PAPERS_DIR / f"{slug}.md"
        target.write_text(render_paper_markdown(meta, slug), encoding="utf-8")

        existing_slugs.add(slug)
        existing_titles.add(normalize_title(meta["title"]))
        if meta["doi"]:
            existing_dois.add(meta["doi"].lower())
        if meta["arxiv"]:
            existing_arxivs.add(meta["arxiv"].lower())
        created.append(f"_papers/{slug}.md")
        print(f"Created {target.relative_to(ROOT)}")

    if not created:
        print("No new papers found on ORCID.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
