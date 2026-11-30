# news-image-20261129 — Sunday 29 November 2026 in one image (v9)

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/meongs123/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/meongs123/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

A make.fun bounty entry: a newspaper front page summing up the world's news
of **Sunday 29 November 2026** — 47 stories, 10 regions, 11 illustrated
cards, one-line briefs, and a DATE CHECK box naming the stories that are
*not* 29 November news.

v9 (1 Dec 2026 ~02:55 WIB) fixes the three convergent defects of mock-judge
panel 4 (Juri 10 + 11) vs v8: (a) the Ebola 6,025 KPI box is REMOVED from
the headline strip — replaced with "5,749 posts voted on in Ecuador"
(Ecuador's sectional elections, Sun 29 Nov; CNE call figure) — and the
DATE CHECK Ebola clause is rewritten to "Ebola 6,025 first reported Sun."
(the "govt data released Sat" phrase is gone); Ebola stays only in ALSO
#47. (b) Badge #4 Zelensky CONFIRMED → REPORTED (an offer in an
interview, not a confirmed fact); same logic for #7 Netanyahu
CONFIRMED → REPORTED. (c) The map now numbers ONLY the 11 picture cards
(bigger pins) — the 36 ALSO stories are small unnumbered dots; the legend
already read "numbers match pictures 1–11". See `brief-v9.md`.
v8 is untouched in `../entry-v8/`; v7 in `../entry-v7/`; v6 in
`../entry-v6/`; v5 in `../entry-v5/`; v4 in `../entry/` (fallback).

## The image

- Masthead: **Sunday 29 November 2026**, with the count strip
  (47 stories · 10 regions · 15 fields), a numbers strip
  (186 seats, 5,749 Ecuador posts, 54.3% Swiss YES, 1,017 drones,
  11 Kohlu miners, 14 W. Kordofan civilians) and region chips.
- Lead stories: **Spain's right wins 186 of 350 as Sánchez concedes**
  (parliament seat bar: PP 132, PSOE 116, Vox 52), **Iran says two
  tankers hit mines in Hormuz** (two Sun morning, a third Sat night —
  CLAIM), and **Zelensky offers a ceasefire on the current front line**.
- 11 illustrated lead cards, 36 numbered one-line briefs, a dotted world
  map with 11 numbered pins (cards 1–11) plus 36 small dots for the ALSO
  stories, and a DATE CHECK box (14 Saturday items
  named as left out — Myanmar, Afghan blast, Taiwan, Macy's, LA quake,
  Victoria, Palmeiras, S&P France, measles, Falklands, Kamchatka quake,
  Uganda trial, Mexico protest, Brent Fri close — plus Duterte Mon 30 Nov
  and the 1,246-drone night 27–28 Nov; Pakistan send-off note; plus a
  "Now known" line).
- Every picture is an original flat-vector drawing made in code. No
  photographs. Sources are tagged per story.

## Facts, frozen at build time (Mon 1 Dec 2026 ~01:30 WIB)

- Spain FINAL: PP 132 (32.5%), Vox 52 (16.1%), PSOE 116 (28.9%);
  PP+Vox+UPN(2) = 186/350, majority 176; Sánchez concedes and resigns
  as PSOE leader; turnout ~78–80%, highest since 1982; Feijóo next PM;
  Vox in national government for the first time since Franco.
- Davis Cup: Italy beat Spain 2–1, 4th straight title (Musetti/Vavassori
  beat Alcaraz/Granollers 6–2, 7–5 in the deciding doubles, Bologna) —
  now card #11 in v6.
- NASA CRS-25 launched 15:47 UTC Sun 29 Nov (Falcon 9 + Cygnus XL,
  ~11,000 lb cargo incl. Ohalo III); ISS capture ~02:35 EST 1 Dec.
- Shenzhou-23 landed 21:21 UTC Sun 29 Nov (05:21 Beijing Mon),
  Dongfeng, Inner Mongolia; Pakistan's second astronaut Muhammad Zeeshan
  Ali returned to Earth.
- Ebola DR Congo: 6,025 deaths, 12,254 cases, 8 provinces (govt data
  released Sat 28 Nov, first reported Sun 29 Nov).
- Kohlu, Pakistan: gunmen killed 11 coal miners, Sun 29 Nov.
- West Kordofan, Sudan: two drone strikes killed 14 civilians
  (8 in a vehicle, 6 in a restaurant), Sun 29 Nov.
- OPEC+: 2027 quotas deferred to 6 June 2027; Q1 2027 targets unchanged.
- Ecuador: sectional elections Sun 29 Nov, 5,749 posts at stake (CNE
  call: 5,742 local + 7 CPCCS); Quito mayor Pabel Muñoz
  leads with 39.9% (CNE preliminary count).
- Antonelli won the Qatar GP at Lusail (10th win of the season).
- France beat South Africa 40–34 in the Nations Championship final
  at Twickenham, London. Arsenal drew 2–2 with Man City at the Emirates.
- New in v7 (Sun 29 Nov, verified by web search 1 Dec ~01:45 WIB):
  Long March 6C launches 4 satellites from Taiyuan, 03:53 UTC
  (Xinhua 29 Nov 15:18; Launch Library 03:53 UTC, SUCCESS) — ALSO #26.
- New in v8 (Sun 29 Nov, verified by web search 1 Dec ~02:30 WIB):
  Hunger Games tops the Thanksgiving box office — studio estimates
  released Sun 29 Nov (AP 29 Nov 13:01 EST): $56.8m Fri–Sun, $83.5m
  five-day, $419.2m worldwide — ALSO #29, replacing Mike Love.

## Files

- `main.ts` — the entrypoint (Node 22, stdlib only): copies `entry.png`
  to `/output/entry.png` and guards the PNG signature, the 1 MiB cap,
  the 1024×1024 size, and a byte-identical round trip.
- `entry.png` — the image (1024×1024), drawn by `build.py`.
- `build.py` — the deterministic builder (Python 3, stdlib only): map,
  illustrations, HTML. It fails loudly on any recount mismatch.
- `stories29.py` — the 47-story slate with regions, fields and sources.
- `world-in-one-day-20261129.html` — the generated single-file page.
- New in v9 (Sun 29 Nov, verified by web search 1 Dec ~02:55 WIB):
  Ecuador's sectional elections filled 5,749 posts (CNE call figure,
  corroborated by post-election reporting 30 Nov; top-10 consensus
  figure — some aggregators print 5,731 for the local-only count) —
  now a KPI box, replacing the Ebola 6,025 KPI.
- `brief-v9.md` — the build brief (counts, changes vs v8, QA).

## Verify locally

```sh
python3 build.py            # regenerates world-in-one-day-20261129.html
mkdir -p out1 out2
MAKEFUN_OUTPUT_DIR=out1 node main.ts
MAKEFUN_OUTPUT_DIR=out2 node main.ts
sha256sum out1/entry.png out2/entry.png   # must match
```

## License

MIT — see `LICENSE`.
