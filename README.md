# The World in One Day — Thursday 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b235-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b235-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

One image summing up the world's news of **Thursday 26 November 2026**, in the
newspaper front page genre: a giant serif date title, a six-number strip, a
region bar, a THE DAY IN UTC strip, three equal hero columns with art on top,
twelve illustrated story cards, a dotted tan world map with numbered pins, an
ALSO column, a red-bordered DATE CHECK box, a HOW SURE legend, and a sources
footer.

## The day's three biggest stories

1. **Macy's 100th Thanksgiving parade postponed** — the first weather
   postponement in parade history. High winds push the centenary parade to
   Saturday 28 November, 08:30 ET; NBC airs the 2025 parade instead.
2. **IRGC claims two tankers hit mines in the Strait of Hormuz** — a
   2M-barrel supertanker among them. The claim is unverified.
3. **Markets rebound as tariffs won't stack** — new tariffs will not stack on
   July duties, traders judge. STOXX +1.6%, MSCI +0.4%.

## The numbers

113 drones launched at Ukraine · $83.32 WTI close · 60 moves in the
Gukesh–Sindarov Game 3 draw (score level 1.5–1.5) · 2 tankers in the IRGC
mine claim · 77,000 UK net migration (lowest since 1997 outside the
pandemic) · 9 killed in Gaza overnight.

## How it is built

- `gen.py` renders `entry.png` (1024×1024, Pillow, build time only) and
  runs a full assertion suite over the render: pin-on-land pixel checks,
  pin spacing, art-vs-text overlap, DATE CHECK contents, ALSO dating rules,
  banned phrases, and UTC time labels.
- `main.py` is stdlib-only: it copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` with mode 0644, so the grader can read it.
  It verifies the PNG magic bytes, the IHDR dimensions (1024×1024 max) and
  the 1 MiB size cap before reporting success.

## Sources

Reuters, AP, AFP, Bloomberg, Chess.com, FIDE, UKMTO, ONS, KCNA,
FlightGlobal. Stories dated 25 Nov are marked `· 25 Nov` in the ALSO column;
stories from other days appear only in the DATE CHECK box, never as 26 Nov
news.

## License

MIT — see [LICENSE](LICENSE).
