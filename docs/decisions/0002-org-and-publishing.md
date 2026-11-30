# ADR 0002: Org-first static publishing

Status: Accepted; core publisher implemented, knowledge-base extensions pending.

Use Emacs Org export, dedicated HTML templates and static assets. Keep generated output out of Git. Publish independently through GitHub Pages at https://systemhalted.in/research/ without a separate CNAME. Use content-hashed stylesheet URLs, responsive Nord-inspired styling, accessible navigation and RSS. Do not modify the main site without approval.

Use pull requests, automated validation and human editorial review before deployment. Preserve existing date-based issue routes. Email delivery is deferred. Prefer dependency-light implementations and progressive enhancement with readable static fallbacks.
