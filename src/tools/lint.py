#!/usr/bin/env python3
"""Health-check the LLM wiki."""
import argparse
import re
import sys
from datetime import datetime
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from llm.client import get_client, get_model


WIKI_ROOT = Path("wiki")


def find_all_wiki_pages():
    """Find all .md files in wiki/."""
    wiki_root = WIKI_ROOT
    pages = []

    for ext in ["*.md"]:
        pages.extend(wiki_root.rglob(ext))

    # Exclude index.md and log.md
    return [p for p in pages if p.name not in ["index.md", "log.md"]]


def extract_links_from_page(page_path):
    """Extract internal links from a page."""
    with open(page_path) as f:
        content = f.read()

    # Match [[link]] and [text](link) patterns
    wiki_links = re.findall(r"\[\[([^\]]+)\]\]", content)
    md_links = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", content)

    return {"wiki": wiki_links, "md": [link[1] for link in md_links]}


def find_orphan_pages():
    """Find pages with no inbound links."""
    wiki_root = WIKI_ROOT
    all_pages = find_all_wiki_pages()

    # Build link map
    linked_pages = set()
    for page in all_pages:
        links = extract_links_from_page(page)
        linked_pages.update(links["wiki"])

        # Also track .md links
        for link in links["md"]:
            if link.endswith(".md"):
                linked_pages.add(Path(link).stem)

    # Find orphans
    orphans = []
    for page in all_pages:
        if page.stem not in linked_pages:
            orphans.append(page)

    return orphans


def check_index_coverage():
    """Check if all pages are in index.md."""
    wiki_root = WIKI_ROOT
    index_file = wiki_root / "index.md"

    with open(index_file) as f:
        index_content = f.read()

    all_pages = find_all_wiki_pages()
    indexed = set()

    for page in all_pages:
        if page.stem in index_content:
            indexed.add(page)

    missing = set(all_pages) - indexed
    return missing


def lint():
    """Run wiki health checks."""
    wiki_root = WIKI_ROOT

    print(f"Linting wiki: {wiki_root}\n")

    # 1. Find orphan pages
    print("Checking for orphan pages...")
    orphans = find_orphan_pages()
    if orphans:
        print(f"  ⚠️  Found {len(orphans)} orphan pages:")
        for page in orphans:
            print(f"     - {page.relative_to(wiki_root)}")
    else:
        print("  ✓ No orphan pages found")

    # 2. Check index coverage
    print("\nChecking index coverage...")
    missing_from_index = check_index_coverage()
    if missing_from_index:
        print(f"  ⚠️  {len(missing_from_index)} pages missing from index:")
        for page in missing_from_index:
            print(f"     - {page.relative_to(wiki_root)}")
    else:
        print("  ✓ All pages indexed")

    # 3. Stats
    print(f"\nWiki statistics:")
    print(f"  Total pages: {len(find_all_wiki_pages())}")

    # 4. Ask LLM for suggestions
    print(f"\nAsking LLM for suggestions...")
    try:
        client = get_client()
        model = get_model()

        prompt = f"""This is a model serving benchmark wiki. Review the wiki structure and suggest:

1. Missing pages that should exist (e.g., entity pages for models, GPUs)
2. Improvements to organization
3. Potential contradictions to check

Wiki pages: {[p.name for p in find_all_wiki_pages()][:20]}

Keep suggestions brief and actionable."""

        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=500
        )

        print(f"  💡 Suggestions:")
        print(f"     {response.choices[0].message.content}")

    except Exception as e:
        print(f"  ⚠️  Could not get LLM suggestions: {e}")

    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Health-check LLM wiki")
    args = parser.parse_args()

    sys.exit(lint())
