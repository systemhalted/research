# ADR 0005: Scheduled research with human approval

Status: Proposed in PR #12.

Use the existing ChatGPT Weekly Research Brief task as the research and authoring scheduler, not a second GitHub cron job. GitHub remains the source of truth for published content. The scheduled task reads repository instructions and existing issues, checks primary sources, and prepares a complete issue and verified paper/concept records in a dated branch. Open a draft PR when verification or review preparation is incomplete. Only propose publication-ready content after all claims are verified. Human approval and merge remain mandatory. The existing Pages workflow deploys merged content; no automatic merge, email distribution, or external API credentials.

If access or verification fails, report the blocker and retain unverified content in drafts. Do not invent verification metadata. Use one issue per week and reuse an existing open issue PR rather than duplicating it. See ../weekly-publication.md for the operational checklist.
