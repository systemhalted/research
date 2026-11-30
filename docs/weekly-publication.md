# Weekly publication runbook

## Before drafting
Read AGENTS.md, EDITORIAL.md and docs/knowledge-base.md from main. Inspect published issues, paper records, concepts and open PRs. Use the previous seven days and avoid repeating papers. Check original source metadata, publication status and each factual/numerical claim against primary sources. Record exact source URLs and relevant sections or figures. If full text is unavailable, omit unsupported claims or withhold the paper.

## Authoring
Preserve the complete briefing structure and technical depth. Use Org tables, code, mathematical notation and accessible SVG where appropriate; label conceptual reconstructions and never invent data. Use existing concepts or add substantive reviewed reference articles. Paper metadata must satisfy the publisher's verification gate. Do not add unverified records to the public index.

## Review and deployment
Use a branch named issue/YYYY-MM-DD and a single PR per issue date. Prepare incomplete work under org/drafts; publication candidates belong in org/issues/YYYY/ only when source checks are complete, on the review branch. Include a verification checklist and source evidence in the PR description. Check existing PRs and reuse rather than duplicate. Run available build/test checks; report actual CI state, not assumed success. Never merge automatically. After human merge, GitHub Pages publishes through its existing workflow. Report the PR URL, proposed issue URL and blockers to the user along with the full briefing. If GitHub is unavailable, deliver the briefing and report that no PR was created.

## Review checklist
- [ ] No repeated featured paper without explicit reason.
- [ ] Original metadata and all quantitative claims verified.
- [ ] Evidence status and limitations clear.
- [ ] Full issue and associated records consistent.
- [ ] Figures accessible, data provenance documented.
- [ ] CI and review findings resolved before merge.
- [ ] AI disclosure present; no email distribution or automatic merge.
