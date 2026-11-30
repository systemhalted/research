# ADR 0001: Research knowledge base, not just a newsletter

Status: Accepted design direction; implementation pending.

## Context
Weekly issues are useful chronological publications but repeat foundational concepts and make individual research difficult to discover.

## Decision
Maintain independently addressable issues, paper records and concept articles in Org. Treat the newsletter as one output of the knowledge base. Author reusable knowledge once, reference it from multiple issues and generate indexes and backlinks at build time.

## Consequences
Stable identifiers and explicit relationships are required. No database or CMS is required initially. Preserve historical issue URLs and full educational depth; do not replace historical analysis with mutable summaries.
