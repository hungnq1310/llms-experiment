# LLM Wiki Concept

This is an idea file, designed to communicate the high level concept. The specific implementation is built out in collaboration with this codebase.

## The Core Idea

Most people's experience with LLMs and documents looks like RAG: you upload a collection of files, the LLM retrieves relevant chunks at query time, and generates an answer. This works, but the LLM is rediscovering knowledge from scratch on every question. There's no accumulation.

**The idea here is different.**

Instead of just retrieving from raw documents at query time, the LLM incrementally builds and maintains a persistent wiki — a structured, interlinked collection of markdown files that sits between you and the raw sources.

## Key Difference: Knowledge Compounds

When you add a new source, the LLM doesn't just index it for later retrieval. It:

1. **Reads** the source
2. **Extracts** key information
3. **Integrates** into existing wiki pages
4. **Links** to related concepts
5. **Checks** for contradictions with existing claims

The knowledge is compiled once and then kept current, not re-derived on every query. The cross-references are already there. The contradictions have already been flagged. The synthesis already reflects everything you've read.

## Architecture

```
┌─────────────────┐
│  Raw Sources    │  Immutable source materials
│  (data, docs)   │  - benchmark JSON results
└────────┬────────┘  - config files
         │           - external references
         ▼
┌─────────────────┐
│  Wiki           │  LLM-generated markdown files
│  (knowledge)    │  - summaries
│                 │  - entity pages (models, GPUs)
└────────┬────────┘  - concept pages
         │           - comparisons
         ▼           - evolving synthesis
┌─────────────────┐
│  Schema         │  Instructions for LLM
│  (CLAUDE.md)    │  - how wiki is structured
└─────────────────┘  - conventions to follow
                       - workflows for operations
```

## Operations

### Ingest

You drop a new source into the raw collection and tell the LLM to process it.

**Flow:**
1. LLM reads the source
2. Discusses key takeaways with you
3. Writes summary page in wiki
4. Updates the index
5. Updates relevant entity and concept pages
6. Appends entry to log

A single benchmark result might touch 10-15 wiki pages.

### Query

You ask questions against the wiki. The LLM:

1. Searches for relevant pages
2. Reads them
3. Synthesizes answer with citations

**Important:** Good answers can be filed back into the wiki as new pages. A comparison you asked for, an analysis, a connection you discovered — these are valuable and shouldn't disappear into chat history.

### Lint

Periodically, ask the LLM to health-check the wiki:

- Contradictions between pages
- Stale claims newer sources have superseded
- Orphan pages with no inbound links
- Important concepts mentioned but lacking their own page
- Missing cross-references
- Data gaps that could be filled

## Indexing and Logging

Two special files help navigate the wiki:

### index.md

Content-oriented catalog of everything in the wiki. Each page listed with:

- Link
- One-line summary
- Metadata (date, source count, etc.)

Organized by category (benchmark-results, decisions, entities, etc.). The LLM updates it on every ingest.

### log.md

Chronological, append-only record. Each entry starts with:

```
## [YYYY-MM-DD] <operation> | <title>
```

Parseable with unix tools:
```bash
grep "^## \[" wiki/log.md | tail -5  # Last 5 entries
```

## Domain-Specific: Model Serving Benchmarks

This wiki is adapted for LLM model serving benchmarks (Qwen, Llama, Mistral, etc.):

### Entities

- **Models:** qwen3.6-int4, llama-3-70b-awq, mistral-7b-gptq, etc.
- **GPUs:** RTX3090, RTX4090, RTX5090, H100, A100
- **Configs:** quantization, tensor-parallel, batch sizes

### Key Questions

- "Is this model suitable for this config on this GPU?"
- "What's the best config for low-latency serving?"
- "How does INT4 quality compare to FP8?"
- "What did we learn about MTP speculation?"

### Knowledge Compounding Example

First run: "llama-3-70b int4 on RTX3090 gets 89 tok/s"

Second run: "llama-3-70b int4 on RTX3090 with MTP n=5 gets 100 tok/s"

→ LLM updates model page, notes MTP improvement
→ Links to speculation concept page
→ Cross-references GPU page

Third run: "llama-3-70b int4 on RTX4090 gets 120 tok/s"

→ LLM compares 3090 vs 4090
→ Updates GPU comparison page
→ Notes Ada Lovelace advantage

## Tools

The `src/tools/` directory provides scripts:

- `ingest.py` — Add benchmark results to wiki
- `query.py` — Ask questions against wiki
- `lint.py` — Health-check wiki

See `skills/llm-wiki.md` for usage.

## Further Reading

Original concept by Andrej Karpathy. This implementation adapts the pattern for model serving benchmarks with:

- Markdown (.md) reports for data visualization
- OpenAI-compatible LLM client for flexibility
- Config-based quality metrics for extensibility
