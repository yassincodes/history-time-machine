# The text of history (internal name: RESIM)

The files are in `../site/atlas/`, one JSON file for each city. The format and the rules are in `../site/atlas/README.md`; the page serves the same files.

- `roster.tsv`: the 1,306 places the percentage counts. Every place that was at least an important regional city before 1900, plus the most important place of every country that would otherwise have none. Made by `tools/roster.py`. Do not make it again without need: it changes the percentage.
- `tools/check.py`: accepts or refuses, counts, and writes `../site/atlas/index.json`.

      python3 atlas/tools/check.py                    everything, and the percentage
      python3 atlas/tools/check.py aksum              one city, with every fault
      python3 atlas/tools/check.py point cairo 1200   everything known about one city in one year
      python3 atlas/tools/check.py todo cairo         what is still unknown

Next: more cities toward 10%, then the empty fields (clothes, food, known people, sizes). Letting outside agents in comes later.
