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

## KPIs to track after submission
AdSense site status transitions (Getting ready → Ready) · page RPM and impressions (account) · sessions and bounce (Rybbit, once accessible) · indexed pages and "Crawled – not indexed" (GSC) · CI gate green on every push.
