#!/usr/bin/env python3
"""Query the LLM wiki."""
import argparse
import re
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from llm.client import get_client, get_model


WIKI_ROOT = Path("wiki")


def read_index():
    """Read wiki/index.md to find relevant pages."""
    index_file = WIKI_ROOT / "index.md"

    with open(index_file) as f:
        return f.read()


def extract_links_from_index(index_content):
    """Extract markdown links from index."""
    # Match [text](path) pattern
    pattern = r"\[([^\]]+)\]\(([^)]+)\)"
    matches = re.findall(pattern, index_content)
    return matches


def read_page(page_path):
    """Read a wiki page."""
    wiki_root = WIKI_ROOT
    full_path = wiki_root / page_path

    if not full_path.exists():
        return None

    with open(full_path) as f:
        return f.read()


def query(question):
    """Answer question using wiki context."""
    print(f"Query: {question}\n")

    # Read index
    index_content = read_index()
    print(f"Found {len(extract_links_from_index(index_content))} indexed pages")

    # Extract and read pages
    links = extract_links_from_index(index_content)
    context_parts = []

    for text, path in links[:5]:  # Limit to top 5 pages
        content = read_page(path)
        if content:
            context_parts.append(f"# {text}\n{content[:2000]}...")  # Truncate for context

    # Build context
    context = "\n\n".join(context_parts)

    # Query LLM
    print("\nThinking...")
    client = get_client()
    model = get_model()

    prompt = f"""You are a knowledge base assistant for model serving benchmarks.

Answer the question based on the wiki context below. Provide citations using [[page]] format.

Context:
{context}

Question: {question}

Answer:"""

    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        stream=True
    )

    # Stream response
    for chunk in response:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)
    print()

    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Query LLM wiki")
    parser.add_argument("question", help="Question to ask")
    args = parser.parse_args()

    sys.exit(query(args.question))
