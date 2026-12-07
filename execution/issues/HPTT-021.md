# HPTT-021 — Obtain current XML sitemaps and check coverage against the crawl

- **Epic:** E7 · **Priority:** P2 · **Owner:** SEO / Developer · **Effort:** S · **State:** READY
- **Depends on:** none · **Blocked by:** none
- **Evidence:** `[NOT AVAILABLE]`
- **Source:** Ubersuggest project sitemap URL · audit Appendix A

**Need:** sitemap files referenced by `https://www.hptourtravel.com/sitemap.xml` (product,
category, post, destination, page sitemaps).

**Fix:** supply the files; compare their URLs against the 10,000-URL crawl snapshot; list missing
and orphan URLs; check that no 404 or parameterised variant is included. Use `/seo-technical`.

**Acceptance:** coverage report attached to `../measurement/` with counts: in sitemap only, in
crawl only, both, and status codes for the sitemap-only URLs.

**Verify:** crawl re-run + sitemap diff. Update `../03-DECISION-LOG.md` only if a structural
decision is required.
