# ADR 0004: Static topic indexes and progressive search

Status: Proposed in PR #11; pending validation and review.

Topic pages use the four existing stream identifiers. Paper membership comes from STREAM; concept membership comes from TOPICS. Issue membership is derived from published paper relationships, so an issue's unregistered or draft papers do not establish topic membership.

Generate an HTML search index exclusively from published records. Filter titles and displayed metadata in the browser using case-insensitive AND substring matching and a content-type filter. No external service, analytics or network request is necessary for filtering. The complete link index remains browsable without JavaScript. Never include draft records. Render existing escaped text and use DOM textContent, not HTML injection.

Tradeoff: metadata search is intentionally simple; full-text ranking, fuzzy matching and a richer topic taxonomy are deferred until justified by corpus size. The static page grows with the corpus. CI validates search index coverage against published routes.
