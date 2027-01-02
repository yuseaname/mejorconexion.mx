# AdSense Readiness Audit — mejorconexion.mx (2027-01-01)

Audited against Google's published requirements, fetched the same day: Eligibility (support.google.com/adsense/answer/9724), "Make sure your site's pages are ready for AdSense" (7299563), Ad placement policies incl. the Spanish label wording (1346295), Required content / Google advertising cookies (1348695), Google Publisher Policies (9335564), AdSense Program policies (48182), EEA/UK/CH consent requirement (13554116). Live checks are cache-busted curl against the deployed site; content metrics are from a fresh `hugo --minify --gc` build (319 HTML pages, 262 sitemap URLs).

## Verdict

**Not yet — but close.** Every *technical* blocker is now cleared and deployed (run `53180224415`). What remains before you submit the site for review is one owner decision (the dead newsletter form), one owner verification (author bylines), and a content-quality wave (thin pages, duplicate-topic clusters, sourcing). Traffic is unreadable (Rybbit site `095d6520421b` is in another account).

## Requirement checklist

| # | Google requirement (source) | Status | Evidence |
|---|---|---|---|
| 1 | Own the site, access to its HTML (9724) | **PASS** | Hugo site, self-hosted (Hostinger), repo = source of truth, CI deploys |
| 2 | Applicant 18+ (9724) | **OWNER** | — |
| 3 | Unique, original, relevant content (7299563, 9724) | **PARTIAL** | 262 URLs; median 1,447 words (content pages); internal body replication low (3 pairs ≥ 0.20 Jaccard); 3 exact-phrase originality probes matched only our pages. Gaps: 15 pages < 500 words; ~15 duplicate-*topic* clusters; 179/233 content pages carry no external citation |
| 4 | Clear, easy-to-use navigation (7299563) | **FIXED today** | Main menu linked `/section/` → **403 on all 8 sections, on every page**; now `/section.html`, live 200. Residual: 36 alias refresh-stubs serve 200; 45 pages have ≤ 1 internal inlink |
| 5 | Layout invites, elements work (7299563) | **FIXED / 1 GAP** | Fixed: 70 broken images on 36 pages; 144 "related" cards were empty, unclickable anchors; 49 pages with two `<h1>`; 48 pages printing literal `{rel=…}` code. **Gap:** newsletter form on every article posts to `#` (dead button) |
| 6 | Privacy policy: Google ad cookies, opt-out, vendor disclosure (1348695) | **PASS** (since run 53177702941) | "Publicidad y cookies de Google" section: DART cookie, adssettings.google.com opt-out, policies.google.com/technologies/ads |
| 7 | Ad placement: label only "Anuncios"/"Enlaces patrocinados" (1346295 ES) | **FIXED today** | Was "Publicidad"; now "Anuncios" (736 slots), privacy + transparency pages in step |
| 8 | Ad placement: no misleading headings, no accidental-click geometry, not on non-content pages (1346295) | **PASS** | Explicit label above every unit, reserved min-heights, trust/legal/search/404 pages carry zero ad code; 3 slots per article, 1 on list/section/home |
| 9 | Program policies: prohibited / misrepresentative / scraped content (9335564, 48182) | **PASS / OWNER VERIFY** | No prohibited content (consumer telecom guidance). AI assistance disclosed in the editorial policy. **Verify:** the three bylined authors' credentials are real — fabricated bios are "misrepresentative content" |
| 10 | Site behavior: no pop-ups/unders, no forced redirects (48182) | **PASS** | Newsletter box is inline (not a modal); no interstitials; redirects only www→apex and city dirs |
| 11 | Consent for EEA/UK/CH users (13554116) | **CONDITIONAL** | No CMP on site. Required only to serve *personalized* ads to EEA/UK/CH users; Mexico-first traffic → enable AdSense's own "Privacy & messaging" consent message when the site is added (account-side), revisit a certified CMP if EEA traffic shows up |
| 12 | Crawler access + discovery | **PASS / OWNER** | robots.txt allows all, sitemap declared, ads.txt valid, `google-adsense-account` meta present; Google already indexes the site. **Owner:** `google_site_verification` is empty in hugo.toml — confirm Search Console verification (DNS?) and sitemap submission |
| 13 | Mobile experience / performance | **UNMEASURED** | PSI anonymous quota exhausted this session and the browser lane (Clawbrowser proxy) is exhausted; `.psi-baseline` is from August. Needs a real run before submission |

## Fixed and deployed today (commits `580659d` earlier run, `c14891e` run `53180224415`, live-verified)

- **Main navigation 403s** — `data/navigation.yaml`, hardcoded homepage/404 links, 44 content links and 6 raw-HTML hub links used `/section/`; with `uglyURLs` the hubs are `/section.html`. All ten menu targets now 200 live.
- **70 broken images on 36 pages** (`./images/...` promptforge conventions that never existed) removed; 1 relocatable path fixed. 0 broken `<img>` now.
- **7 internal links** to wrong/missing slugs and **4 extension-less relative links** → correct targets; the `/compare/internet` 404 (promised a filter tool) → real decision guides; **2 related-lists pointing at 6 never-written articles** → retargeted; leaked "**Internal links:**" label → "Guías relacionadas:".
- **144 unclickable related cards** (`[](url)` + unlinked heading) → `### [Title](url) {#slug}`; guías hub had 2 cards pointing at the wrong page.
- **49 pages with two `<h1>`** → one.
- **Ad label "Publicidad" → "Anuncios"**; 2 titles still saying 2025 → 2026 (bodies are 2026).
- Earlier today: AdSense restored (ADR-007), 46 missing descriptions, 48 literal-attribute leaks, privacy ad-cookies section, homepage title.
- **New CI gate `scripts/check_build.py`**: every internal href and `<img src>` must resolve in the build; exactly one `<h1>` per page. Verified it fails on the previous tree (27 / 61 / 51) and passes now (0 / 0 / 0).

## What's still missing — ranked

**P0 — before you press "Submit for review"**
1. **Owner: AdSense account state.** Is `mejorconexion.mx` added as a site in the account (`pub-5566942094411042`) and what is its status (Getting ready / Approved / Needs attention / Not added)? Per ADR-006 only LITWD was ever approved. Do not resubmit while a review is already in progress.
2. **Owner decision: the newsletter form.** `email-capture.html` posts to `#` on every blog article — a visible button that does nothing. Either hide it until an ESP is wired (recommended for review), or wire a real endpoint.
3. **Owner verification: author bylines.** Ing. Roberto Mendoza (ESME-IPN), Lic. Patricia Núñez (UNAM), Mtro. Daniel Cruz. If any is a persona, the bio credentials must be real or the byline restructured ("Equipo Mejor Conexión" is already used on many pages).

**P1 — content quality (1–2 weeks)**
4. **15 thin pages (< 500 words):** `cuantos-dispositivos-conectar-router` (284), `internet-para-trabajadores-digitales-nomadas` (292), `telmex-vs-megacable-2026-comparativa` (294), `diferencia-internet-residencial-empresarial` (295), `que-pasa-si-no-pago-internet` (346), `cuanto-tarda-instalar-internet` (354), `por-que-internet-esta-caro` (355), `cuanto-cuesta-instalacion-internet` (398), `internet-para-dispositivos-iot` (408), `totalplay-vs-izzi-2026-comparativa` (408), `internet-para-estudiantes-universitarios` (434), `como-ahorrar-internet` (445), `internet-para-familia-numerosa` (460), `pilar-solucionar-problemas-internet` (487). Expand with real data or merge into the canonical page and 301.
5. **Duplicate-topic clusters (cannibalization):** `guias/diferencia-mbps-vs-mb` ≡ `blog/diferencia-mbps-mbps-guia-facil-mexico`; Telmex-vs-Megacable ×2; Totalplay-Izzi-Telmex ×2; internet-barato ×4; cambiar-proveedor ×4; fibra-vs-coaxial/cable; fibra-vs-inalámbrico/satelital; clases-en-linea ×2; videollamadas ×2; `cobertura/<city>` vs `blog/internet-<city>-mejores-opciones` ×4. Pick a canonical, differentiate intent or 301.
6. **Sourcing:** 179 of 233 content pages have zero external citation. Add dated primary sources (IFT/CRT, PROFECO, vendor pages) at least on money pages — competitors in this niche already do (nPerf/Ookla data with sources).
7. **Internal linking:** 45 content pages have ≤ 1 inlink; add 2–3 contextual links from the top-traffic pages once traffic is readable.

**P2 — hygiene**
8. 36 alias refresh-stubs serve 200 (`blog/mejor-internet-2026.html`, `blog.html`, `contact.html`, `/page/1/`): add `static/.htaccess` 301s, drop frontmatter aliases, drop stubs in CI.
9. Draft `blog/mejor-internet-para-estudiantes-mexico.md` contains leaked prompt fragments (`# or just implied - but HTML should probably include an`) — delete or rewrite before anyone flips `draft: true`.
10. **Freshness:** the telcel page cites CRT 4Q-2025 coverage; CRT has published 2Q-2026 (Telcel 86.6 / AT&T 69.2 / Movistar 68.2 4G garantizada). Re-verify prices/coverage on the money pages before any date bump.
11. `herramientas.html` (75 words) and the two placeholder city hubs (Puebla, Querétaro, Jan-2026 stubs vs GDL/MTY with Respuesta Rápida).

**P3 — conditional / blocked**
12. EEA/UK/CH consent (item 11) — account-side consent message when the site is added.
13. Mobile visual + performance QA at 390/1280 — blocked on PSI quota and the Clawbrowser proxy top-up (Discord ask).
14. Traffic access: share the other Rybbit account's key or move site `095d6520421b` into the portfolio org.

## "Low value content" — diagnosis (owner reported the rejection reason, 2027-01-01) and remediation

**What Google means.** AdSense's site review ("make sure your site's pages are ready": unique, original, relevant content that "contributes your own original content — specialist knowledge, improvement ideas, reviews, or your personal thoughts") rejects as *low value* the profile this site had: hundreds of pages with the same template, specific-looking numbers with no evidence trail, invented "studies", thin pages, duplicate topics, and no identifiable author. It is a content-value verdict, not a technical one — the technical checklist above being green is necessary, not sufficient.

**Quantified (fresh build):**
- **135 of 258 content pages carry ≥5 specific numeric claims (prices, speeds, percentages, complaint counts) with zero outbound source links** — inventory and per-page worklist: `NUMERIC-CLAIMS-INVENTORY-2027-01-01.md` (119 in `blog/`, 13 of them also thin).
- **Two pages fabricated evidence** (now replaced, see below): an "original study" of 10,000 speed tests and 5,000 PROFECO complaints with a made-up quality index; and a provider table of "velocidad promedio 2026" and "tasa de quejas PROFECO por 100k" with no source at all.
- 15 content pages under 500 words; ~15 duplicate-topic clusters; 13 short pages with >30 % boilerplate.
- Authorship was three invented personas with credentials (ESME-IPN, Tec de Monterrey, UNAM) and an AI-generated headshot — misrepresentative content under the Publisher Policies.

**Done this session (all deployed):**
1. Honest single-author byline everywhere; persona pages retired with a public retraction note on the author page, editorial policy and corrections log; AI assistance stays declared; the methodology page's honest "no field measurements" stance is now consistent site-wide.
2. Both fabricated pages replaced with real, cited content: the CRT *Quién es quién en cobertura móvil* 2Q-2026 data page (national 3G/4G/5G garantizada + diferenciada by operator, AT&T/Movistar 4G by state, methodology, what it does not measure, sources), and an honest "what the public data does and doesn't say" page (no complaint-rate ranking published because the denominator is not public).
3. Newsletter form (posted to `#`) hidden.
4. Earlier today: navigation, broken images, unclickable related cards, duplicate H1s, ad label wording, descriptions, literal-code leaks — all fixed and gated in CI.

**Remaining waves (in order) before resubmitting:**
- **Wave 1 — money pages (≈15 pages).** The 4 provider comparison pages, the "mejor internet" hub pages and the top-traffic articles: every figure either gets a dated primary source or is removed/restated as orientative; add a `## Fuentes` block; refresh the telcel page's CRT figures from 4Q-2025 to 2Q-2026 once the PDF is available (it is login-walled for automated fetch: owner downloads it from portal.crt.gob.mx and drops it in the repo).
- **Wave 2 — integrity sweep over the inventory (135 pages).** Verify-or-remove per the rule in the inventory file; do it in batches of ~20, blog first. Any page that cannot be sourced becomes an honest explainer or is merged.
- **Wave 3 — consolidation.** Thin pages merged/expanded (0 pages <500 words); duplicate-topic clusters resolved with a canonical + alias redirect.
- **Wave 4 — genuine first-hand value (owner).** The strongest signal a sole author can add is real experience: a dated log of the owner's own connection (speed tests at peak/off-peak with screenshots, router tested at home) published as "Lo que medimos en casa", linked from the methodology. Optional but decisive for E-E-A-T.
- **Then:** request indexing in Search Console for the homepage and the 10 money pages, wait for recrawl (≈2 weeks) so the reviewer's crawl sees the fixed site, and resubmit.

**Honest expectation.** An AI-assisted aggregator of public data can pass AdSense, but "low value content" rejections commonly take 2–3 cycles; the decisive factor is demonstrable original value, not cosmetic fixes. Waves 1–3 are executable by the agent; Wave 4 needs the owner.

## Session 2 (2027-01-01 evening) — owner inputs ingested, waves 1 and 3 started, mobile fixed

**Owner inputs:** the CRT 2Q-2026 PDF, the Search Console *Page Indexing* export, and the byline decision ("Mejor Conexión or Edgar Rangel is fine" → real name used).

**GSC Page Indexing diagnosis (export of 2027-01-01):** indexed pages fell from **177 (early Oct) to 113 (late Dec)** while the site sat unchanged — Google is pruning this content on its own, independently of AdSense. Not indexed: 257 pages, of which **122 "Crawled – currently not indexed"** and **50 "Discovered – currently not indexed"** (the indexing face of "low value"), 39 "Not found (404)", 16 "Page with redirect" (alias stubs), 13 "Alternate page with proper canonical", **9 "Blocked due to access forbidden (403)"** (the nav section roots — fixed in session 1), 7 noindex (authors/search, intended), 1 duplicate-canonical. The export is aggregated (no per-URL list); the per-URL *Pages* export would let Wave 2 target exactly the 172 crawled/discovered-not-indexed URLs.

**Shipped this session (all live-verified; runs `53183956062`, `53184920346`):**
1. **CRT dataset** — `data/cobertura-crt-2q2026.yaml`: national 3G/4G/5G garantizada + diferenciada by operator, 4G garantizada by state for Telcel/AT&T/Movistar, Telcel 5G by state. Every figure transcribed from the PDF's chart pages (the numbers are images, not text) and vision-verified against renders.
2. **Telcel page refreshed** 4Q-2025 → 2Q-2026 (86.6% 4G, 38.2% 5G, Oaxaca 66.2%, AT&T 26.4% / Movistar 28.0%); corrected a latent error ("99%+ en GDL, MTY" — state-level Telcel is 93.9% Jalisco / 79.2% Nuevo León); the source line now separates the coverage read date (Jan 2027) from the price read date (Aug 2026). CRT data page enriched with the Telcel column.
3. **Byline → Edgar Rangel** (205 files), author page at `/authors/edgar-rangel.html` in first person (honest method, retraction history), schema `author` = `Person`, policy pages in step; `/authors/equipo.html` and the persona URLs redirect to it.
4. **Wave 1 (sources):** 11 money pages carry `## Fuentes y fecha de los precios` (official plan pages per provider, price-read basis stated, IFT, PROFECO, CRT). No same-day price read is claimed.
5. **Wave 3 (consolidation):** 10 thin duplicate-topic pages merged into canonicals (3 unique sections folded in first); sitemap 259 → 249; thin content pages <500 words: 13 → 3.
6. **Mobile QA at 390px** (Playwright venv, local HTTP serve, before/after readout): comparison tables overflowed the page (telcel scrollW 522, data page 466) and secondary text rendered at 13.17px. Fixed in `assets/css/design-system.css` (`--text-sm` → 0.875rem; tables become their own scroll container ≤640px). After: scrollW 390 everywhere, 0 small-text elements, desktop metrics byte-identical.
7. Stale numeric-prefixed hrefs (`/blog/04-…`) in `telmex-vs-totalplay` fixed.

**Inventory:** `NUMERIC-CLAIMS-INVENTORY-2027-01-01.md` — 137 → **123 pages remaining** (110 in `blog/`).

**Remaining before resubmitting:** Wave 2 (verify-or-remove over the 123, ~20 per batch) → finish Wave 3 (3 thin pages; duplicate clusters: students ×4, clases-en-linea ×2, routers wifi-6/6e/2026, city pages) → the 36+ alias refresh-stubs → `.htaccess` 301s (GSC counts 16 as "page with redirect") → Wave 4 owner measurement log → GSC request indexing (home + 10 money pages) → ≈2 weeks → resubmit. Owner asks: per-URL GSC *Pages* export (to target the 172 not-indexed URLs precisely).

## KPIs to track after submission

AdSense site status transitions (Getting ready → Ready) · page RPM and impressions (account) · sessions and bounce (Rybbit, once accessible) · indexed pages and "Crawled – not indexed" (GSC) · CI gate green on every push.

---

## Readiness status — 2027-01-01 (end of session), verified live

| Google requirement (answer id) | Status | Evidence |
|---|---|---|
| Eligibility (9724): own site, HTML access, unique content, policy compliance | ✅ | 228-URL sitemap, CI-gated build (246 pages, 0 broken links/imgs/h1), no scraped content |
| Pages ready (7299563): original/relevant content, navigation, own contribution | ⚠️ | Sources on 143 pages, CRT 2Q-2026 dataset on 18 city/state pages, corrections log; **no first-hand measurements yet (owner log pending)** |
| Ad placement (1346295): label "Anuncios"; no ad code on trust/search/404/stub pages | ✅ | label ×4 "Anuncios"; 0 ad code on privacy/about/contacto/corrections/metodología/editorial/transparencia/buscar/404 + all 90 alias stubs |
| Required content (1348695): privacy discloses Google, prior-visit cookies, Ads Settings opt-out | ✅ | live privacy page: Google named, "visitas anteriores", adssettings + policies.google.com/technologies/ads |
| Publisher Policies (9335564): no misrepresentative content, real publisher identity | ✅ | single real author (Edgar Rangel, Person schema), invented personas/studies removed and logged in corrections |
| Program policies (48182): no pop-ups / invalid-click encouragement | ✅ | none present |
| CMP for EEA/UK/CH personalized ads (13554116) | n/a for now | Mexico-first traffic; revisit if EEA traffic becomes material |
| Discovery: robots, sitemap (fresh lastmod), canonicals, ads.txt + meta, GSC verified, mobile | ✅ | robots allows all + sitemap; lastmod 2027-01-01 on 226 URLs; canonicals; ads.txt + ca-pub-5566942094411042; mobile QA done |
| Content profile | ✅ (hard metrics) / ⚠️ (residual) | 0 thin, 0 orphans, 0 unsourced-claim pages, median 8 inlinks, 1 h1 each. Residual: 6 small-city pages template-similar (J 0.20–0.35); boilerplate >30 % on 5 pages |

**Not ready yet — in order:** (1) Google has not recrawled the remediated pages: 94 live URLs were last crawled on pre-remediation content (GSC-RECRAWL-PLAN). Resubmitting before recrawl risks a verdict on stale signals. Owner: resubmit sitemap in GSC + Request indexing for Tier 1 (~10–12/day) + wait ≈2 weeks. (2) Owner first-hand measurement log ("Lo que medimos en casa") — the strongest E-E-A-T lever; publish as a dated page linked from metodología. (3) Owner-only: AdSense account → site status must not be "review in progress" when resubmitting. Expectation: "low value content" commonly takes 2–3 cycles; resubmit only after (1) and (2).
