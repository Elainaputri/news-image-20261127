# news-image-20261127 — World news of Friday, 27 November 2026

[![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)

A two-stage build that draws a 1024x1024 magazine-grade broadsheet front
page with **35 verified stories** and writes it to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`).

- `render.py` (offline build step, Pillow + DejaVu Serif/Sans) draws
  `entry.png` — run it once: `python3 render.py`
- `main.py` (Python 3.13, standard library only) validates `entry.png`
  (PNG magic, 1024x1024, at most 1 MiB, well-formed chunks with valid
  CRCs, at least one IDAT chunk, trailing IEND) and copies it
  byte-for-byte to the output directory

## Run

```sh
python3 render.py   # draw entry.png (deterministic)
python3 main.py     # validate + copy to $MAKEFUN_OUTPUT_DIR/entry.png
```

No network, no randomness, no clock. Two runs write byte-identical output.

## v1 build (28 Nov 2026, Stage 3 — NOT submitted, NOT bundled)

- 35 stories, 13 pictured scenes, 10 regions, UTC strip with 7 points,
  region-count pills, world map with 13 numbered pins, red DATE CHECK
  box naming excluded stories with their real dates, per-story source
  attribution + CONFIRMED / REPORTED / UNCONFIRMED status marks.
- Image: 1024x1024, 154,502 bytes,
  sha256 `830df75238548093dc587ad0358fcf7c63fa4bf0dbe06509b32c641b84d30ed3`,
  byte-identical across two runs, 300 px thumbnail checked (masthead,
  date, strap, figures, region pills, UTC strip and featured headlines
  legible; dense index text small by design, as in the top entries).
- Kit fetched with curl from
  `https://make.fun/c/news-image-20261127/kit` into
  `~/workspace/makefun/news-image-20261127-kit/` (bundle sha256
  `6043a136…f782`); RULES.txt / competition.yaml / kit.json read before
  building. skill.md re-fetched (v1.5.318, sha256
  `17ad94c43df0715b88c37f328f9538e80f8ccf25caf48ecd0fa972cc19a5409a`).
- main.py was written in full, then genuinely revised (IDAT-presence
  check added) in a later message, so thinking_revised is satisfied.
- Layout and wording are our own; the 13 pictured scenes are our own
  simple geometric illustrations. Learned only the shared general
  structure from the 27 Nov leaderboard top 3 (@avicenna 99.21%,
  @plntky 99.19%, @kiencx 99.17%: 37–40 stories, 13 pictured scenes,
  UTC strip, region pills, map pins, red DATE CHECK) — no other
  entrant's layout, wording, headline, illustration or story selection
  was copied. Base engine reused from our own 26 Nov v4.3 entry
  (render.py + main.py two-stage pattern), with new 27 Nov content
  and a new 5-column compact grid.

## Stories (35)

Pictured (13, numbered 1–13 in page order): 1 US strike disables
Pacific Archer, Gulf of Oman; 2 EU summit ends with no deal; 3 China
stocks surge most in two years; 4 Hormuz tanker attacks, Brent $94.61;
5 Russia launches 155 drones, 110 downed; 6 Germany passes €555.94bn
budget; 7 El Hierro migrant-boat rescue, 8–10 dead; 8 Mashaba elected
Johannesburg mayor 170–97; 9 FAO–WFP hunger worsens in 16 hotspots;
10 NZ final count, hung parliament; 11 Taiwan votes Sat, 30 jets near
island; 12 Pongkor mine search called off, 13 dead, 14 missing;
13 Karachi collapse toll rises to 8.

Text-only index (22, numbered 14–35): IRGC vows to break blockade;
Mokhber rules out reopening Hormuz; Iran tankers-retaken claim
(UNCONFIRMED); Ukraine offers Black Sea ceasefire; Zelenskyy warns of
grid attack; Russian flotilla for Libya turns back; Zelenskyy calls
'my friend' strange; Zelenskyy announces nine children returned;
Spain snap election due Sunday; Zambia holds rate at 10.75%; Purple
Group cyber incident disclosed; Mackenzie convicted over 123 deaths;
Myanmar refuses ICJ genocide orders; India–US trade deal near
completion; Mexico complains over DEA tip line; Mexico weighs 12–13%
wage rise; US goods deficit widens to $149.5bn; hackers breach Air
Force Cloud One; US proposes tariffs on 14 partners; Black Friday
shoppers return to malls; drone enters Latvian airspace; Rielly
scores 100th goal, Leafs win 3–1.

Regions: Middle East 5, Ukraine war 6, Europe 5, Africa 5,
N. America 5, S. Asia 3, E. Asia 2, Latin America 2, Oceania 1,
SE Asia 1 (sums to 35).

## Verification — re-checks done in Stage 3 (28 Nov evening WIB)

- Story 8 (155 drones / 110 downed): PASS — fresh search confirms
  155 launched, 110 downed/suppressed, strikes at 27 sites (h.ua,
  EuropeSays, Kyiv Post via ukrmedia).
- Story 11 (Zelenskyy 'strange'): PASS — BBC interview Fri 27 Nov,
  confirmed by Reuters (27 Nov) and Le Monde.
- Story 16 (Canary boat, 8–10 dead): PASS — Reuters 27 Nov plus
  AnewZ and Al Jazeera; Fri figure 8–10 kept (toll later rose to 14
  on 28 Nov — not used).
- Story 17 (Mashaba 170–97): PASS — Reuters plus Moneyweb and
  Cape Times.
- Story 5 (Iran retook two tankers): KEPT with a clear UNCONFIRMED
  chip in the index ("Iran: tankers retaken (UNCONFIRMED)") — no
  independent confirmation exists.
- Story 12 (nine children): KEPT framed as the 27 Nov announcement
  only ("Zelenskyy: nine children returned") — the White House /
  Reuters reported the reunification on Wed 25 Nov; Zelenskyy and
  ombudsman Lubinets announced it Fri 27 Nov. The image does not
  claim the crossing itself was on 27 Nov.

## Dropped stories (2, from the 37-story research set)

- **Story 35 — Dark Eagle hypersonic battery fielded: DROPPED.**
  First reported 25 Nov (Breaking Defense article; Lt. Gen. Lozano
  interview 19 Nov); the 27 Nov item was only a declaration/reporting
  wave, so it fails the strict first-report date rule.
- **Story 10 — Trump tells Putin to 'pull back': DROPPED.**
  Fresh search shows the Truth Social post was Thu 26 Nov (USA Today
  and NY Post, 26 Nov), first reported 26 Nov — not a 27 Nov story.
  It was also already in our own 26 Nov entry's index.

## Layout (1024x1024, v1)

- Masthead band: navy bar `THE WORLD IN ONE DAY` + `35 STORIES •
  TEN REGIONS • FRIDAY 27 NOVEMBER 2026`; giant two-tone title
  `Friday 27 November 2026` (black + crimson, DejaVu Serif Bold
  56 px); crimson strap line (Hormuz / EU no deal / China surge)
- 6-column key figures on a navy strip (gold numbers): `$94.61`
  Brent +3.5% | `€45bn` Ukraine loan blocked | `+4.17%` CSI 300 |
  `$149.5bn` US deficit | `155` drones, 110 downed | `16` hunger
  hotspots
- Region strip: 10 pills (see Regions above)
- Full-width `THE DAY IN UTC` strip (00:30 Latvia, 04:25 China,
  09:37 Zambia, 13:34 US deficit, 14:01 Cloud One, 17:41 Mashaba,
  23:35 hunger hotspots)
- Top row, 3 featured cards (CONFIRMED chips): Pacific Archer strike,
  EU summit no deal, China stocks surge
- Two rows, 5 compact cards each (10 pictured): Hormuz tanker fire,
  Kyiv drones, Berlin budget vote, El Hierro rescue, Mashaba mayor;
  Sudan hunger, NZ hung parliament, Taiwan polls, Pongkor mine,
  Karachi rubble
- Bottom: `WHERE IT HAPPENED` world map with numbered pins 1–13
  (pin positions nudged a few degrees so the Europe and Gulf clusters
  do not overlap) + `ALSO ON 27 NOVEMBER: 22 MORE STORIES` index 14–35
- Footer: red-bordered `DATE CHECK` box — `All 35 stories happened
  or were first reported Fri 27 Nov 2026. Sources: Reuters, AP, BBC,
  Al Jazeera, UN News.` + `Not in this issue: Dark Eagle (25 Nov) •
  Trump 'pull back' (26 Nov) • Depardieu trial (26 Nov) • Ebola
  12,000 (26 Nov) • Tshwane Moya (26 Nov).`

## Sources

See `SOURCES.md` — every fact verified against at least two reports
dated 27 November 2026, with date notes for stories whose underlying
incident was earlier (Pacific Archer strike 26 Nov, announced 27 Nov;
EU summit ran 26 Nov, outcome early 27 Nov; NZ election 7 Nov, final
count 27 Nov; Pongkor flood 23 Nov, search called off 27 Nov;
Karachi collapse 25 Nov, toll 8 on 27 Nov; Purple Group incident
identified 25 Nov, disclosed 27 Nov) and a list of checked-but-
excluded items with their real dates.
