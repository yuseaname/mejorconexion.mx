# Unsourced numeric claims — worklist (2027-01-01)

Pages with **≥5 specific numeric claims** (percentages, prices in MXN, speeds in Mbps, complaint counts) and **zero outbound source links** in the source file. This is the quantitative face of the AdSense "low value content" verdict: the site asserts figures everywhere with no evidence trail.

Pages: **83** of 237 non-draft content files (137 at creation on 2027-01-01; see progress log). By section: blog 72, internet-en-casa 6, guias 2, herramientas 1, planes-internet 1, planes-moviles 1

## Remediation rule (applies to every row)

1. **Verify or remove.** Every price/speed/percentage either (a) gets a dated primary source (vendor plan page, CRT/IFT/PROFECO document) or (b) is removed or restated as explicitly orientative ("precio de lista orientativo; verifica en el sitio oficial"). No invented precision.
2. **Add a sources block** at the end of money pages: `## Fuentes` with the links actually consulted and the read date; `{{< source-card fecha="…" >}}` near the top only when the page's figures were re-read that date.
3. **No page claims an original study, measurement or dataset the site does not have** (metodologia.md: no field measurements).
4. Thin pages (<500 words) in this list get merged into their canonical or expanded with sourced material before any date bump.

## Progress log

- **2027-01-01 (session 1):** inventory created — 137 pages.
- **2027-01-01 (session 2):** 2 fabricated pages replaced with sourced official data; 11 money pages given a `## Fuentes y fecha de los precios` block (they leave this list because they now carry outbound sources); 10 thin duplicate-topic pages merged into canonicals (removed). **Remaining: 123 pages.** Next: Wave 2 in batches of ~20, `blog/` first, verify-or-remove per the rule above.

- **2027-01-01 (session 2, Wave 2 batch 1):** top 20 by claim count done (hand-rewrites of fabricated attributions and invented measurement tables; 6 city pages given the verified CRT 2Q-2026 state coverage table; 20 `## Fuentes` blocks citing only pages verified that day; Netflix figure corrected to the official 15 Mb/s). Class fix across the whole tree: every fabricated test firm / dissolved-regulator citation / invented "velocidad real" or "estabilidad" table / fake PROFECO requirement removed (grep for the patterns returns 0). **Remaining: 103 pages** — they still lack outbound sources; most remaining claims are provider prices (labelled orientative) and Mbps recommendations. Next batches continue by rank.

- **2027-01-01 (session 2, Wave 2 batch 2):** rows 21-40 done — hand rewrites of the remaining invented speed/latency tables and rhetorical percentages, a technical correction (4096-QAM = +20% bits/symbol, not 25%), Netflix consumption table labelled against Netflix's published figures, CDMX and Veracruz given the verified CRT 2Q-2026 state table, 18 price notes, 20 `## Fuentes`. Class fix 4: per-technology degradation tables made qualitative, '20-40% tras la promoción' softened. **Remaining: 83 pages.**

## Inventory (sorted by number of unsourced claims)

| # | claims | inst. mentions | words | page |
|---|---|---|---|---|
| 1 | 63 | 2 | 826 | `blog/internet-chihuahua-ciudad-2026.md` |
| 2 | 62 | 2 | 931 | `blog/internet-leon-guanajuato-2026.md` |
| 3 | 62 | 1 | 3606 | `blog/internet-mas-barato-en-mexico.md` |
| 4 | 61 | 21 | 1481 | `blog/medidor-internet-speedtest-mexico.md` |
| 5 | 61 | 0 | 996 | `blog/internet-sin-contrato-mexico-2026.md` |
| 6 | 61 | 0 | 922 | `blog/internet-para-gym-gimnasio-mexico.md` |
| 7 | 60 | 3 | 952 | `blog/internet-para-streaming-twitch-mexico.md` |
| 8 | 60 | 0 | 3509 | `blog/mejor-internet-para-trabajo-remoto-en-mexico-2026.md` |
| 9 | 60 | 0 | 1335 | `blog/switch-ethernet-casa-mexico.md` |
| 10 | 60 | 0 | 1213 | `blog/mejor-extensor-wifi-mexico-2026.md` |
| 11 | 58 | 1 | 1153 | `blog/internet-queretaro-mejores-opciones-2026.md` |
| 12 | 57 | 0 | 927 | `blog/internet-para-clinica-consultorio-mexico.md` |
| 13 | 55 | 3 | 2038 | `blog/mejor-internet-rural-mexico-2026.md` |
| 14 | 55 | 0 | 893 | `blog/internet-para-youtube-creadores-mexico.md` |
| 15 | 54 | 0 | 823 | `blog/internet-ai-6g-mexico-2026.md` |
| 16 | 50 | 0 | 1404 | `blog/como-mejorar-wifi-en-casa-guia-2026.md` |
| 17 | 50 | 0 | 1253 | `blog/internet-para-zoom-y-videollamadas-mexico.md` |
| 18 | 49 | 0 | 1656 | `blog/internet-guadalajara-mejores-opciones-2026.md` |
| 19 | 49 | 0 | 1354 | `blog/mejores-routers-2026-mexico-guia.md` |
| 20 | 48 | 0 | 1176 | `blog/internet-en-monterrey-mejores-opciones-2026.md` |
| 21 | 33 | 3 | 1395 | `blog/instalar-internet-mi-mismo-mexico.md` |
| 22 | 29 | 2 | 2577 | `blog/internet-de-respaldo-mexico.md` |
| 23 | 29 | 0 | 732 | `blog/internet-roku-fire-tv-stick-mexico.md` |
| 24 | 28 | 6 | 1229 | `blog/cancelar-totalplay-sin-cargos.md` |
| 25 | 28 | 0 | 787 | `blog/mejor-internet-clases-en-linea-mexico.md` |
| 26 | 27 | 0 | 895 | `internet-en-casa/internet-para-estudiantes-mexico.md` |
| 27 | 26 | 7 | 1360 | `blog/cancelar-izzi-sin-cargos.md` |
| 28 | 26 | 5 | 1239 | `blog/cancelar-telmex-sin-penalizacion.md` |
| 29 | 26 | 2 | 759 | `blog/megacable-vs-telmex-comparativa-directa-2026.md` |
| 30 | 26 | 0 | 875 | `internet-en-casa/fibra-vs-inalambrico-mexico.md` |
| 31 | 25 | 0 | 2229 | `blog/dejar-de-pagar-renta-modem.md` |
| 32 | 25 | 0 | 816 | `guias/diferencia-mbps-vs-mb.md` |
| 33 | 25 | 0 | 445 | `herramientas/calculadora-velocidad-internet.md` |
| 34 | 24 | 0 | 1762 | `blog/mejores-routers-wifi-6e-mexico-2026.md` |
| 35 | 22 | 1 | 1258 | `blog/ajustes-router-mejorar-velocidad-internet.md` |
| 36 | 21 | 0 | 2764 | `blog/ip-fija-en-mexico.md` |
| 37 | 21 | 0 | 302 | `blog/como-ahorrar-internet-mexico.md` |
| 38 | 20 | 2 | 802 | `blog/velocidad-contratada-no-me-llega-mexico.md` |
| 39 | 20 | 0 | 1544 | `blog/como-compartir-internet-celular-mexico.md` |
| 40 | 20 | 0 | 1285 | `blog/configurar-qos-router-mexico.md` |
| 41 | 20 | 0 | 1148 | `blog/internet-para-tiktok-y-redes-sociales.md` |
| 42 | 20 | 0 | 312 | `blog/internet-para-familia-numerosa-mexico.md` |
| 43 | 18 | 0 | 1238 | `blog/router-lento-reiniciar-mexico.md` |
| 44 | 17 | 3 | 1336 | `blog/cuanto-consume-spotify-youtube-mexico.md` |
| 45 | 17 | 1 | 1193 | `blog/fibra-optica-que-es-y-como-saber-si-tienes.md` |
| 46 | 16 | 0 | 2144 | `blog/fibra-optica-vs-cable-mexico.md` |
| 47 | 16 | 0 | 1999 | `blog/mejor-velocidad-para-gaming.md` |
| 48 | 16 | 0 | 748 | `internet-en-casa/internet-sin-contrato-mexico.md` |
| 49 | 15 | 0 | 1601 | `blog/router-vs-modem-diferencia-mexico.md` |
| 50 | 14 | 4 | 1854 | `blog/cancelar-servicio-internet-mexico.md` |
| 51 | 14 | 1 | 1132 | `internet-en-casa/como-mejorar-wifi-casa-mexico.md` |
| 52 | 14 | 0 | 1845 | `blog/cable-coaxial-vs-fibra-optica.md` |
| 53 | 14 | 0 | 1814 | `blog/que-es-internet-simetrico.md` |
| 54 | 14 | 0 | 950 | `blog/como-aumentar-velocidad-internet-mexico.md` |
| 55 | 13 | 0 | 1128 | `blog/vpn-gratis-mexico-mejores-2026.md` |
| 56 | 13 | 0 | 1024 | `internet-en-casa/internet-para-jugar-online-mexico.md` |
| 57 | 13 | 0 | 705 | `blog/wifi-5-vs-wifi-6-vale-cambiar-mexico.md` |
| 58 | 13 | 0 | 366 | `blog/pilar-planes-moviles-datos-mexico-2026.md` |
| 59 | 12 | 0 | 722 | `blog/internet-camaras-seguridad-videovigilancia.md` |
| 60 | 12 | 0 | 584 | `planes-internet/_index.md` |
| 61 | 11 | 0 | 1876 | `blog/internet-con-telefono-incluido.md` |
| 62 | 10 | 1 | 1889 | `blog/velocidad-de-subida-importancia.md` |
| 63 | 10 | 0 | 754 | `blog/internet-casa-inteligente-mexico-2026.md` |
| 64 | 10 | 0 | 437 | `blog/ping-alto-gaming-mexico-solucion.md` |
| 65 | 9 | 6 | 1448 | `blog/glosario-internet-telecomunicaciones.md` |
| 66 | 9 | 2 | 930 | `blog/internet-lento-noche-mexico-2026.md` |
| 67 | 9 | 1 | 1987 | `blog/mejor-internet-estudiantes-mexico.md` |
| 68 | 9 | 0 | 1033 | `blog/wifi-se-desconecta-y-reconecta-mexico.md` |
| 69 | 9 | 0 | 146 | `blog/cuantos-dispositivos-conectar-router-mexico.md` |
| 70 | 8 | 0 | 2010 | `blog/mejores-opciones-esim-mexico-2026.md` |
| 71 | 8 | 0 | 1790 | `blog/internet-para-personas-mayores.md` |
| 72 | 8 | 0 | 1270 | `blog/internet-se-desconecta-solo-mexico.md` |
| 73 | 7 | 1 | 214 | `blog/por-que-internet-esta-caro-mexico.md` |
| 74 | 7 | 0 | 860 | `internet-en-casa/fibra-vs-coaxial-mexico.md` |
| 75 | 7 | 0 | 759 | `guias/cuantos-mbps-necesito.md` |
| 76 | 7 | 0 | 743 | `blog/velocidad-necesaria-videollamadas-mexico-2026.md` |
| 77 | 6 | 2 | 1410 | `blog/wifi-no-funciona-solucion-mexico.md` |
| 78 | 6 | 0 | 1334 | `blog/mejor-esim-para-viajeros-mexicanos-2026.md` |
| 79 | 6 | 0 | 853 | `blog/como-saber-si-tengo-fibra-optica-2026.md` |
| 80 | 6 | 0 | 724 | `planes-moviles/_index.md` |
| 81 | 5 | 17 | 1257 | `blog/atencion-cliente-internet-mexico-numeros.md` |
| 82 | 5 | 0 | 2036 | `blog/red-estable-home-office-mexico.md` |
| 83 | 5 | 0 | 788 | `blog/datos-moviles-que-son-cuanto-consumes-2026.md` |
