# Proposed architecture

Independent Org-first publication at https://systemhalted.in/research/ using GitHub Pages project-site routing. No separate custom domain. Proposed routes: /research/, /research/YYYY/MM/DD/, /research/feed.xml, /research/concepts/, /research/about/. Keep issue source in org/issues/YYYY/, drafts in org/drafts/, pages in org/pages/, publisher in publish/, tests in test/. Build static HTML and RSS with Emacs Org export; ensure all internal URLs respect the base path. Deploy only after review and successful validation. Email distribution is deferred until a provider is selected.

This is a design proposal, not an implemented or tested publisher. GitHub Pages must be configured and inherited-domain routing verified before launch.
