# Proposed architecture

Independent Org-first publication at https://systemhalted.in/research/ using GitHub Pages project-site routing. No separate custom domain. Proposed routes: /research/, /research/YYYY/MM/DD/, /research/feed.xml, /research/concepts/, /research/about/. Keep issue source in org/issues/YYYY/, drafts in org/drafts/, pages in org/pages/, publisher in publish/, tests in test/. Build static HTML and RSS with Emacs Org export; ensure all internal URLs respect the base path. Deploy only after review and successful validation. Email distribution is deferred until a provider is selected.

The core static publisher and Pages deployment are implemented. Concept pages, paper registry, topic indexes and metadata search have been implemented; recurring publication is the next milestone. See [knowledge base design](knowledge-base.md) and the decision records below.

## Design decisions

- [ADR 0001: Knowledge base](decisions/0001-knowledge-base.md)
- [ADR 0002: Org-first publishing](decisions/0002-org-and-publishing.md)
- [ADR 0003: Editorial fidelity and evidence](decisions/0003-editorial-fidelity.md)

- [ADR 0004: Topics and search](decisions/0004-topics-and-search.md)
- [ADR 0005: Recurring publication](decisions/0005-recurring-publication.md)

[Weekly publication runbook](weekly-publication.md)
