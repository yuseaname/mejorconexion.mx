# MejorConexion.mx — Growth Log

## Entry 1 — 2026-08-10: Initial Audit & Phase 1-2

### Analytics Baseline (90 days)
| Metric | Value |
|--------|-------|
| Sessions | 340 (~3.8/day) |
| Bounce Rate | 80% |
| Pages/Session | 1.42 |
| Avg Duration | 41s |
| Google Traffic | 89 sessions |
| MX Traffic | 236 (69%) |

### Changes Made
1. **Technical**: .htaccess (security, caching), 3 broken links fixed
2. **Duplicates**: 6 duplicate articles deleted (5 groups consolidated)
3. **Revenue**: Email capture (Spanish), affiliate disclosure, 3 AdSense slots, mid-article ad
4. **UX**: Blog browse-by-topic grid, newsletter CSS, section.html body rendering
5. **Content**: 69/157 articles have Respuesta Rápida (fleet agents working on remainder)
6. **Homepage**: "Las Guías Más Leídas" section featuring top 6 traffic articles
7. **Top pages rescued**: Telcel vs ATT (110 sess), Velocidad internet (35 sess), CDMX (35 sess)

### Fleet Used
- 3 Minimax M3 agents (Ollama Cloud) for content work
- Goose Prime (GLM-5.2) for technical/revenue/template work
- OpenAI provider unavailable (localhost:8080 down)

### Commits
- Phase 1-2: Technical + duplicate consolidation
- Revenue features: Email capture, affiliate, ads, blog listing
- Section.html fix + blog browse rendering
---

## Entry 2 — 2026-08-10: Final Status

### Content Coverage
- 148/156 articles (95%) have Respuesta Rápida sections
- Top 5 traffic pages all rescued with Respuesta Rápida + internal links
- AI patterns removed from key articles

### Revenue Features Deployed
- Email capture on all blog articles (Spanish newsletter signup)
- 3 AdSense slots per article (below_title + mid_article + end_article)
- Affiliate disclosure on about page + shortcode
- Homepage "Las Guías Más Leídas" (top 6 traffic articles)

### Total Commits: 6+

---

## Entry 3 — 2026-08-18: Post-Deploy Learn + Lede-Defect Fix Cycle (Squad SQ-002)

### Analytics (Aug 11–18 vs May 12–Aug 10 baseline)
| Metric | Baseline (91d) | Aug 11–14 (post-TOP10) | Aug 15–18 (post-UX-remediation) |
|---|---|---|---|
| Sessions/day | 3.6 | 25.3 | 18.3 |
| Bounce | 80.2% | 90.1% | **80.8%** |
| Pages/session | 1.45 | 1.09 | **1.55 (best ever)** |
| Duration | 43s | 19s | 38s |

- **Traffic surge is Bing/AI-led**: bing.com 56, google 21, duckduckgo 16, copilot 7, chatgpt 3 (referrer sessions, Aug 11–18). Google-era assumptions no longer apply.
- **Aug-15 UX remediation validated at site level** despite the surge (p/s 1.09 → 1.55).
- Winners: `internet-en-cdmx-por-colonia-2026` (255s, 20% br in post window), `izzi-vs-totalplay-telmex-megacable-2026` (50% br), `internet-totalplay-planes-precios-2026` (25% br).

### Root Cause Found: broken ledes (Commander inspection + Worker A structural audit)
- **90 articles** had literal `**` markdown in front-matter `description`, rendered raw in the visible lede (first thing visitors see) and in meta descriptions (SERP snippets). Correlated with the entire 0s-engagement cluster. Introduced ~Aug 11 content pass.
- Theme bug: section-card fallback `truncate 120 .Plain` double-escapes entities (`.Plain` keeps entities; template escapes again) → `AT&amp;amp;T` on 4 list pages.
- `telcel-vs-att-vs-movistar` (historical #1): title had pre-escaped `AT&amp;T` → visible "AT&amp;T"; **no description at all** (no lede/meta).
- `internet-satelital-rural-mexico`: stale "guia 2025" title, no description.

### Changes (commits c5c8409, 299df2c, 5afb715 — deployed via Actions, live-verified)
1. Stripped `**` from 90 descriptions; backticks from 3 more
2. telcel: title fixed to raw `AT&T`, description added
3. satelital: title 2026 + description
4. Theme `section.html` card fallback: `.Plain | htmlUnescape` **[PORT-WORTHY — sibling adsense-base copies share the bug]**

### Squad (SQ-002)
- Worker A (ornith:9b): 12-page structural audit — all PASS (ruled out rendering/structure; text-level defect was above its checklist)
- Explorer (gemma4:12b): intent-mismatch theory (how-to pages Bing-AI-answered) — contributory, not primary
- Scout (lfm2.5): blocked (tool restrictions) — site inventory still owed

### Open items for next cycle (priority order)
1. **telcel-vs-att-vs-movistar traffic collapse** (102 sess/91d → ~6/8d): investigate rankings/both-URL indexing now that title/meta fixed
2. `que-significa-la-velocidad` regression (17s→0s, clean lede — cause unclear; Bing AI answering educational queries?)
3. `/cobertura/mejor-internet-cdmx` vs colonia-page cannibalization (intent migrated)
4. `por-que-internet-telmex-es-lento`: 63.9s engagement but 91.7% bounce — needs next-step internal paths
5. Site inventory sweep (orphans/thin) — re-dispatch with fixed packet
6. Measurement: re-check Rybbit Aug 25 (7d post-fix) — expect 0s-cluster pages >10s TOS and bounce <85%

### Verification evidence
- Local build: 317 pages, 0 lede `**`, 0 `&amp;amp;`, 0 backtick ledes
- Live (cache-buster fetches): telcel title/lede/meta ✓, qos/control-parental ledes ✓, section cards ✓



---

## Entry 4 — 2027-01-01: Re-activation for AdSense (ADR-007) — drift root-caused, quality pass, repo ≈ live

### Why the site sat still
- ADR-006 (Aug 23) removed AdSense in the repo (`f9c034b`) but **never deployed**: `deploy.yml` still asserted `test -f public/ads.txt` + `grep ca-pub… public/index.html`, which that commit deleted → CI run `32679462261` **failed** → live stayed on `de34d89` (AdSense live). Repo and live disagreed for 4+ months; nobody watched the red run.
- Owner direction 2027-01-01: the site's purpose is AdSense monetization → ADR-006 reversed for this site only (ADR-007 in `../project-atlas/DECISIONS.md`).

### Live state at open (cache-busted curl)
- AdSense loader `ca-pub-5566942094411042` on home + articles; `ads.txt` = `google.com, pub-5566942094411042, DIRECT, f08c47fec0942fa0`; footer "Usamos Google AdSense"; trust pages ad-free; 6 Amazon links plain (no `rel`).
- Homepage `<title>` = "Mejor Conexión | Mejor Conexión", no meta description. 46 real pages without description; 48 pages printing literal `{rel=…}`/`{style=…}`/`{slot-id=…}` text; 4 titles with raw markdown links.
- Traffic: **unreadable** — Rybbit site `095d6520421b` lives in another Rybbit account (404 under the portfolio key). Last known: Aug 18 (18–25 sessions/day, Bing/AI-led surge, 80.8% bounce).

### Changes (commits `e1abbf3`, `580659d`, `e7462c7` — **pushed 2027-01-01 on owner go; Actions run `53177702941` green, all 9 steps incl. the new ratchets + rsync**)
1. Revert of `f9c034b` (partials, slots, ads.txt, loader, CSS, footer disclosure).
2. 116 inline attribute blocks stripped (49 files) + `layouts/_default/_markup/render-link.html` (Amazon → `rel=sponsored nofollow noopener`, external → `nofollow noopener`, internal untouched).
3. 43 meta descriptions written from each article's Respuesta Rápida; `head.html` description fallback (page → parent section → site) + `params.home_title`.
4. 4 broken titles; 2 `</figure>`-glued markdown blocks; 20 `[✓ …]{style}` span leaks; 4 redundant hub heroes removed.
5. `privacy.md`: "Publicidad y cookies de Google" (DART, adssettings, policies.google.com/technologies/ads).
6. `google-adsense-account` meta; `deploy.yml` ratchets: attr-leak pages == 0, non-stub pages without description == 0.

### Verified (fresh build `/tmp/mcx-fix`, 319 html / 262 sitemap URLs unchanged)
CI artifact checks PASS · FAQPage 221 ≥ 200 · 503 JSON-LD blocks parse · 0 attr leaks · 0 no-desc · 0 trust pages with any ad code · Amazon 6 → 6, all `rel=sponsored` · 15,105 internal anchors, 0 with target.

### Live after deploy (cache-busted curl, 2027-01-01 18:05 GMT; `last-modified` = deploy time, edge `DYNAMIC`)
Homepage title/description/`google-adsense-account` + loader + 1 slot · `ads.txt` intact · `internet-lento-en-la-noche-solucion`: 0 `{…}` leaks, 2 external anchors `rel="nofollow noopener"`, 3 slots · `ciudades.html`: 0 `slot-id` leaks · Amazon anchors `rel="sponsored nofollow noopener"`, `&tag=litwd-20` clean · privacy: DART + adssettings + policies links, 0 ads · fixed titles live · new description live on router page · telcel 0 literal `**` · www→apex 301 · 262 sitemap URLs. Caveat: the un-busted homepage still served the pre-deploy edge copy (`cache-control: max-age=3600`) — self-expires within the hour; other spot-checked pages were already fresh.

### Open items (priority order — next waves)
1. ~~Push go~~ **DONE 2027-01-01** — deployed and live-verified (see above). Re-check the homepage title un-busted after the 1 h edge expiry.
2. **AdSense account state** (owner read, D1): is mejorconexion.mx listed as a site and what status? Do not submit for review until items 3–5 clear.
3. Duplicate-topic clusters (~15, title jaccard ≥ 0.5): `guias/diferencia-mbps-vs-mb` ≡ `blog/diferencia-mbps-mbps-guia-facil-mexico`; Telmex-vs-Megacable ×2; Totalplay-Izzi-Telmex ×2; internet-barato ×4; cambiar-proveedor ×4; fibra-vs-coaxial/cable, fibra-vs-inalámbrico/satelital; clases-en-linea ×2; videollamadas ×2; `cobertura/<city>` vs `blog/internet-<city>-mejores-opciones` ×4 cities → pick canonical, 301 or differentiate intent.
4. 36 alias refresh-stubs serve 200 (`blog/mejor-internet-2026.html`, `blog.html`, `contact.html`, `/page/1/`) — add `static/.htaccess` 301s + drop frontmatter aliases + CI stub drop.
5. Thin/odd: `herramientas.html` 75 words; `ajustes-router` reuses one image 4×; `cobertura/puebla|queretaro` are 2026-01 placeholders vs GDL/MTY with Respuesta Rápida.
6. Traffic access: share the other Rybbit account's key or move site `095d6520421b` into the portfolio org; then a deep-dive before any content wave.
7. Visual ad-QA at 390/1280 once Clawbrowser proxy traffic is topped up (Discord ask).


---

## Entry 5 — 2027-01-01: Full AdSense-readiness audit → remediation deployed (run 53180224415)

Full report: `ADSENSE-READINESS-AUDIT-2027-01-01.md` (requirement-by-requirement, Google sources fetched same day).

### Found and fixed (commit c14891e, live-verified)
- **Main navigation was broken on every page**: 8 menu items linked `/section/` → 403 live (uglyURLs emits `/section.html`). Now 200 on all ten targets.
- 70 broken images on 36 pages (never-generated promptforge paths) removed; 7 wrong-slug + 4 extension-less internal links fixed; `/compare/internet` 404 → real guides; 2 related-lists → 6 never-written articles retargeted.
- 144 "related" cards were empty unclickable anchors → linked headings. 49 pages with two `<h1>` → one. Ad label → "Anuncios" (ES placement policy wording). 2 stale 2025 titles.
- New CI gate `scripts/check_build.py` (links/images resolve, single H1) — fails on the old tree (27/61/51), passes now (0/0/0).

### Verdict
Technically ready; before submitting: owner reads (AdSense site status; bylined authors' credentials real), owner decision (dead `action="#"` newsletter form → hide or wire ESP), content wave (15 pages < 500 words, ~15 duplicate-topic clusters, sourcing on 179 pages). Unmeasured: mobile/performance (PSI quota + browser proxy exhausted). Conditional: EEA/UK/CH consent (account-side consent message).


---

## Entry 6 — 2027-01-01: "Low value content" rejection — root cause, what was fixed, the wave plan

Owner facts: sole author; AdSense rejected for **low value content**; GSC verified; newsletter hidden.

### Root cause (quantified)
- 135 of 258 content pages carry ≥5 specific numeric claims with **zero outbound sources** (`NUMERIC-CLAIMS-INVENTORY-2027-01-01.md`).
- Two pages fabricated evidence (an "original study" of 10,000 speed tests / 5,000 PROFECO complaints with a made-up index; a provider table of invented speeds and complaint rates) — replaced with the official CRT 2Q-2026 coverage data and an honest explainer (commit c695d37, run 53182234184).
- Three invented author personas with credentials + an AI headshot — retired; single honest byline "Mejor Conexión"; retraction on the author page, editorial policy and corrections log (commit b55b47a, run 53181535677 after a Setup-SSH transient rerun).

### Deployed today (all live-verified)
ADR-007 AdSense restore · descriptions/leaks/privacy · nav 403s, broken images, dead cards, H1s, label · honest authorship · two fabricated pages replaced · newsletter hidden · `scripts/check_build.py` gate in CI.

### Before resubmitting
Wave 1 money pages sourced (telcel CRT 4Q25→2Q26 once the PDF is in the repo) → Wave 2 verify-or-remove over the inventory → Wave 3 thin/duplicate consolidation (0 pages <500 words) → Wave 4 owner first-hand measurement log → GSC request indexing for homepage + 10 money pages → wait ≈2 weeks → resubmit.


---

## Entry 7 — 2027-01-01 (evening): owner inputs ingested; waves 1+3 started; mobile overflow fixed

Inputs: CRT 2Q-2026 PDF (numbers are chart IMAGES — pdftoppm renders + vision verification), GSC Page Indexing export, byline = Edgar Rangel.

GSC diagnosis: indexed 177 (Oct) → 113 (Dec) on an unchanged site; 122 crawled-not-indexed + 50 discovered-not-indexed; 39 × 404; 16 redirects (alias stubs); 9 × 403 (nav roots, fixed in session 1).

Shipped: `data/cobertura-crt-2q2026.yaml` + telcel page 4Q25→2T26 (incl. a latent "99%+ GDL/MTY" error) · byline Edgar Rangel, `/authors/edgar-rangel.html`, Person schema (cbc6b1f, run 53183956062) · 11 money pages with `## Fuentes y fecha de los precios` · 10 thin duplicates merged (3 sections folded; 3 stale `/blog/04-` hrefs fixed) · mobile 390px: table overflow (scrollW 522/466 → 390) and 13.17px secondary text (→ 0) fixed in `--text-sm` + table scroll rule, desktop identical (0f421eb, run 53184920346). Sitemap 259 → 249. Inventory 137 → 123.

Next: Wave 2 over the 123 (blog first) · finish consolidation (students ×4, clases ×2, routers, cities) · alias stubs → .htaccess 301s · owner measurement log · per-URL GSC Pages export (owner) · request indexing · resubmit after ≈2 weeks.


---

## Entry 8 — 2027-01-01 (night): Wave 2 batch 1 + integrity class fix (commits 82a57f0, 02c0305, f6d662e; runs 53186318379, 53186748047 green; 53186470149 died at Setup SSH — transient)

Batch 1 = top 20 pages by unsourced numeric claims. Hand-rewrites (count-asserted) of every fabricated attribution found: "Segun datos de la Cofetel 2026, 82%…" (Cofetel dissolved 2020); "pruebas in situ en 12 ciudades" + two provider tables with invented "Estabilidad (pruebas 2026): 96% sin caidas" and "latencia 12 ms"; "latencias 10-14 ms en pruebas independientes"; a fake "user speed test" table (85-95% de la velocidad prometida) + "Opiniones Reales" heading renamed; "estudio de Airbnb"; "80%/35% cobertura"; "68% FTTH segun IFT"; "60% nunca cambia la contrasena"; Wi-Fi 6 "+40%"; "80% de la velocidad contratada" reframed as an example; Netflix corrected to the official 15 Mb/s (was 25). City pages (Tijuana/BC, Puebla, Cancun/QROO, Toluca/MEX, Merida/YUC, Culiacan/SIN) got the verified CRT 2Q-2026 state table (Telcel/AT&T/Movistar 4G garantizada; Telcel 5G where transcribed). 19 price tables carry an orientative-price note; 20 "## Fuentes" blocks cite only what was verified that day (Netflix ES, Zoom ES, Teams, IFT, PROFECO, CRT, Wi-Fi Alliance, official plan pages).
Class fix site-wide: invented test firm "VelocidadMex" + "datos recolectados en 50 puntos de cada ciudad" tables (lento-noche x2 copies, izzi-todo, saturado, fibra-vs-cobre row), "estudio de la FTC", fake PROFECO "3+ pruebas bajo 70%" + "15-30 dias", "encuestas de usuarios 2026", "fallas per capita" ranking, INEGI 50% (contradicts ENDUTIH -> qualitative + link), Ookla claim kept and cited (speedtest.net/awards/mexico). Grep for the class patterns: 0 hits. corrections.md row added.
Inventory 123 -> 103 (90 blog). LESSON: gate the push on the residue grep — a duplicate markdown copy of a deleted Pandoc table shipped in 02c0305 (caught before it went live only because that deploy died at Setup SSH).


---

## Entry 9 — 2027-01-01 (late): Wave 2 batch 2 (inventory rows 21-40) + class fix 4 (commit e13f238, run 53189543068 green, live-verified)

Hand rewrites (count-asserted): "Basado en Speedtest y reseñas de usuarios" per-plan speed table (telcel-hogar), "datos de cobertura recopilados en 2026" + "fibra llega al 90% de la CDMX", "pruebas realizadas en México… los usuarios reportan" + "25ms"/"10-30 ms" (starlink → orientative + official speed map), "reduce el ping de 80-100 a 30-50 ms" (router-gaming), "5G consume 10-20% más batería", "bajan las reservaciones 20-40%", "1.5-2.5% de los ingresos", VPN "50%/10-20%/50-70%", "99% de los hogares" ×6, "70% de los casos de packet loss". Technical correction: 4096-QAM = 12 bits/symbol = +20% over 1024-QAM (page said 25%). Netflix consumption table labelled (0.3/1/3/7 GB per hour match Netflix's published figures; intermediate rows are estimates; plan prices de lista). CDMX + Veracruz get the verified CRT 2Q-2026 state table. 18 price notes; 20 Fuentes. Class fix 4: degradation tables (buffering-netflix, barato-menos-300) qualitative; "20-40% tras la promoción" softened ×3. Residue grep 0 BEFORE push. Inventory 103 → 83 (72 blog).


---

## Entry 10 — 2027-01-01 (night 2): Wave 2 batch 3 (inventory rows 41-60) + class fix 5 (commit d5401d4, run 53198058869 green, live-verified)

Hand rewrites: router 'probabilidad de saturado' 90/80/70/60/40% table → qualitative (+ invented ISP equipment cost removed); fabricated FTTH forecast '60-70% para 2027-2028' removed; generic 'latencia típica 5-20 ms' rows (×4 pages) and a per-provider gaming latency table → qualitative; 'penalización de 20-80%' restated (+ a description carrying a literal '…'); URL-encoded link text fixed; Spotify consumption corrected (40-150 MB/h from official 96/160/320 kbps; page said 0.5-1 GB) + Instagram/Facebook/WhatsApp rows marked estimates; TikTok/Instagram '70-800 MB/h' removed; mobile-plans pillar '95%+/80%/75%' → verified CRT 2Q-2026 4G garantizada (86.6/69.2/68.2). Tree-wide: 'elimina el 90%' ×10, '95%+' ×4, '30-80%', '+50%', '80% de las veces' rhetoric → qualitative; 'Por el equipo editorial' → Edgar Rangel. 12 price notes; 20 Fuentes. FALSE ALARM logged: Hugo heading attribute blocks `{#id style=…}` on 17 hub/list pages render as h2 attributes, not literal text — stripped then restored byte-for-byte from the git diff; ratchet widening reverted. Inventory 83 → 63 (56 blog).


---

## Entry 11 — 2027-01-01 (night 3): Wave 2 batch 4 — INVENTORY CLEARED (commits f3639c6 + 2271c91, runs 53199080657 / 53199206488 green, live-verified)

Final 63 pages: fabricated "Según pruebas en México" power-cost claim removed (also ~7× wrong arithmetic) → formula; per-provider/technology latency cells, invented speed tables and DNS "measurements" made qualitative; rhetoric ×~20 made qualitative; 5 city pages (Chihuahua, Guanajuato, Querétaro, Jalisco, Nuevo León) get the verified CRT 2Q-2026 state table → 13 city pages total; 33 price notes; 63 Fuentes blocks. Class fix 6 tree-wide: promo heuristic ×12, 70 "X-Y ms" cells → qualitative bands, DNS prose "5-10 ms desde la mayoría de ciudades" softened. INVENTORY 137 → 0. Content files with ## Fuentes: 143. Intentionally kept: speed-test guide ping-quality thresholds (labelled orientative). LESSONS: (1) a cell regex that consumes the trailing pipe skips the adjacent cell — use a lookahead; (2) "measured in Mexico" DNS/latency tables are the same fabrication class as provider speed tables; (3) abort-before-write caught two wrong path prefixes in a row. NEXT: Wave 3 clusters (students ×4, clases ×2, routers, cities) → thin pages → alias stubs → .htaccess 301s → owner measurement log → GSC request indexing → resubmit after ≈2 wk.


---

## Entry 12 — 2027-01-01 (late night): WAVE 3 CONSOLIDATION (commits 9409205, 2caf55a, 39991d9, 3b6ce16; runs 53201876661 / 53202045743 / 53202324471 green)

18 duplicate/thin pages retired into 15 canonicals (same search intent): Mbps-vs-MB ×2, lento-en-la-noche ×3, trabajo remoto ×2, Izzi ×2, comparativa 3-4 proveedores ×2, proteger red ×2, estudiantes ×4 → 1, familia numerosa → familias grandes, portabilidad → cambiar sin perder número, cambiar de proveedor ×2, internet barato ×2, videollamadas ×2; 4 thin pages folded as honest sections (no invented deadlines/amounts). Retired URLs keep front-matter aliases (chains inherited) + 59 server-side 301s in static/.htaccess. Sitemap 249 → 232, pages 266 → 249, FAQPage 212 → 198 (CI floor re-based 200 → 190 with reason). Troubleshooting pillar expanded (10-minute diagnostic + bitácora mínima). Link hygiene surfaced by the merge: 114 inbounds retargeted, 39 raw-URL link texts → titles, 30 encoded hrefs verified, ~170 filename/trailing-slash hrefs normalized to true URLs (trailing-slash links 403 on Hostinger), 2 pages linking to a DRAFT fixed.
**INCIDENT (honest log):** the first generated .htaccess block contained 9 self-redirect rules for accented-slug pages (their own accented alias → percent-encoded URL; mod_rewrite matches the DECODED path) and percent-encoded targets without [NE]; live for ~15 min (9 accented pages 301 → %25C3 404), CDN kept 5 of them up to 1 h. Fixed in 3b6ce16 (self-redirects excluded by decoded comparison, [NE] added, unaccented-filename 301s added); verified 200 on all. Root causes: (1) a `.strip()` before `splitlines()` mangled a block alias list; (2) `os.path.dirname` returns "" for root files → `//contacto.html` site-wide (caught by gate, fixed); (3) a draft page chosen as canonical (cluster scan skipped drafts, canonical picker didn't) → reverted to the published page; (4) self-redirect check appended ".html" twice and kept the trailing `$` anchor → compared nothing. Gate + live curl caught each before/at push; nothing fabricated shipped.


---

## Entry 13 — 2027-01-01 (night): INTERNAL LINKING FIX (commit f5c0e91, run 53203436695 green, live-verified)

GSC summary export re-read (Chart.csv: indexed 177 → 113 Oct→Dec on an unchanged site; 122 crawled-not-indexed, 50 discovered-not-indexed). The per-URL list was not in the export (it is the overview; per-URL needs clicking a reason row → Export). Build inlink analysis found the cause: related-posts.html linked every article to the SAME two oldest pages (`first 2`), so 54 content pages had ≤2 internal links and 25 had exactly one (all city guides + all business-vertical guides). Fixed: keyword-aware deterministic related partial (3 distinct links/article); new business pillar (942 w) linking 9 orphaned verticals; ciudades hub links the 13 city guides; pillars link remaining orphans. ≤2-inlink pages 54 → 10 (all hub-linked). Pending from owner: per-URL GSC export (optional now) and the first-hand measurement log; then GSC request indexing for the money pages + resubmit after recrawl.


---

## Entry 14 — 2027-01-01 (late night): RECRAWL ENABLED (GSC drilldown read; commits 7fa5a50 + a8f759a; runs 53204394371 / 53204507508 green, live-verified)

Drilldown "Crawled - currently not indexed" (122 URLs): 94 live canonical pages (89 last crawled before November → Google judged the PRE-remediation content), 16 retired today (301), 6 www/sitemap/404 (nothing). ROOT CAUSE of no recrawl: the live sitemap's <lastmod> was the front-matter date (Aug 2026/Jan 2026) — CI's shallow clone has no git history for :git. Fixed: explicit lastmod 2027-01-01 on 222 changed pages + [frontmatter] lastmod config → live sitemap now 226 × 2027-01-01. Second city duplicate cluster consolidated: cobertura/{monterrey,guadalajara,puebla,queretaro} + cdmx (1.6–3.7k w) = canonical; CRT 2Q-2026 tables, price tables and Fuentes moved in; blog twins retired with alias+301 (CDMX target fixed: /cobertura/mejor-internet-cdmx.html). Pages 250 → 245, sitemap 228. LESSONS: section hubs are /<section>.html (directory roots 403) — true-URL map must know that; a section-move check must test for the artifact (CRT marker / price table / Fuentes), not the word. DELIVERED: GSC-RECRAWL-PLAN-2027-01-01.md — Tier 1 (27 money pages + the two unindexed section hubs planes-internet/planes-moviles, 227 inlinks each) for manual 'Request indexing' (~10-12/day), Tier 2 (67). Owner: resubmit sitemap in GSC, request indexing, measurement log; resubmit AdSense after ≈2 wk.
