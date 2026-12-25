# The text of history (internal name: RESIM)

The files are in `../site/atlas/`, one JSON file for each city. The format and the rules are in `../site/atlas/README.md`; the page serves the same files.

- `roster.tsv`: the 1,306 places the percentage counts. Every place that was at least an important regional city before 1900, plus the most important place of every country that would otherwise have none. Made by `tools/roster.py`. Do not make it again without need: it changes the percentage.
- `tools/check.py`: accepts or refuses, counts, and writes `../site/atlas/index.json`.

      python3 atlas/tools/check.py                    everything, and the percentage
      python3 atlas/tools/check.py aksum              one city, with every fault
      python3 atlas/tools/check.py point cairo 1200   everything known about one city in one year
      python3 atlas/tools/check.py todo cairo         what is still unknown
      python3 atlas/tools/check.py power rome -44     who ruled, who held what, who stood with or against whom

Clothes, food and real sizes were filled on 2026-12-24 as far as the pages allowed. The network of power covers 49 cities. Next: the 25 network files in `net-left/`, then more cities.

Tools for new cities, all working from a local cache of Wikipedia pages (`RESIM_CACHE`): `pull.py` reads the pages slowly, `draft.py` turns them into drafts, `digest.py` cuts one city to what a writer needs (the cheap way), `bulk.py` takes thousands of pages at once from Wikipedia's own download copy, `source.py` searches a page and verifies a city against its pages, `finish.py` fills rulers and positions, `net.py` joins a network file or refuses it, `follow.py` packs the page that follows the work, `pack.py` packs the site. Letting outside agents in comes later.

## The network of power (started 2026-12-24)
`../site/atlas/power.json`, written for 49 cities: 560 people, 208 groups, 513 ties, 212 turns. `net-left/` holds the files `net.py` refused, mostly because a year is not on the page they name. The form is in `../site/atlas/README.md`.
- It is not in the percentage: that still counts cities only.
- Every line names its page. A script looked for both names and every year in that page, and the killings and overthrows were looked at once more. That does not prove each sentence; most `what` texts are our own short wording.
- Thin places: Baghdad 1258 to 1830, Rome 1100 to 1290 and 1530 to 1840, Istanbul before 527 and 1261 to 1450. Only the turning points are written, not every year. `faith`, `land`, `trade` and `water` are not used as kinds of power yet.
- Sources are Wikipedia pages only.
