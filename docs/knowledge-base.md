# Knowledge base design

Status: Proposed implementation specification for the accepted knowledge-base direction.

## Content model

- org/issues/YYYY/YYYY-MM-DD.org: chronological full briefing.
- org/papers/: independent research records.
- org/concepts/: reusable foundational articles.
- org/drafts/: unpublished material.
- publish/: Emacs publisher and HTML templates.
- assets/: styles and figures.
- test/: validation.

## Routes

Existing: /research/, /research/YYYY/MM/DD/, /research/archive/, /research/about/, /research/feed.xml.
Proposed: /research/papers/, /research/papers/<stable-id>/, /research/concepts/, /research/concepts/<slug>/, /research/topics/, /research/topics/<slug>/.

Navigation target: Home, Issues, Papers, Concepts, Topics, About, RSS. Search is a later enhancement.

## Proposed metadata contract

Paper records: TITLE, ID, DATE (ISO calendar date), AUTHORS (semicolon-separated), SOURCE (original URL), DOI and/or ARXIV where applicable, EVIDENCE_STATUS, STREAM, CONCEPTS (comma-separated concept slugs), ISSUES (comma-separated issue dates). Stable IDs must not change when publication status changes. Use namespaced identifiers such as arxiv-2611.33490; route encoding for DOI-based IDs must be defined before implementation. The earlier bare arXiv route example is illustrative, not a binding URL contract.

Concept records: TITLE, ID (stable slug), DESCRIPTION, TOPICS, RELATED_CONCEPTS. Issue records retain existing TITLE, DESCRIPTION, DATE and draft behavior; proposed PAPERS field references stable paper IDs.

Streams: AI and Machine Learning, Computing Systems, Software Engineering, Science and Mathematics. Proposed machine identifiers: ai-ml, computing-systems, software-engineering, science-mathematics.

## Relationships and validation

Issues reference papers and concepts. Papers reference concepts and associated issues. Generate reverse links from canonical relationships; if both directions are authored, validate consistency. Reject duplicate identifiers, missing required metadata, dangling references, invalid dates and conflicting routes. Exclude drafts. Generate indexes deterministically. Validate internal links, RSS and asset references.

## Initial concepts

Type safety, Gaussian processes, linearizability, borrowability, LSM trees, double descent, memory safety, bounds checking, guarded loop versioning and alias analysis. Begin with concepts supported by reviewed issue content; do not create empty placeholder articles.

## Delivery sequence

1. Restore full inaugural briefing (PR #7, editorial verification outstanding).
2. Document decisions and metadata design.
3. Implement concept publisher and initial reviewed articles.
4. Implement paper registry and automatic backlinks.
5. Implement topic indexes and unified search.
6. Establish recurring ingestion and issue generation through reviewed PRs.

No knowledge-base routes or registry are implemented by this documentation change. Search technology, precise identifier encoding, math rendering and interactive component implementation remain open.
