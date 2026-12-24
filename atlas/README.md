# The text of history (internal name: RESIM)

The files are in `../site/atlas/`, one JSON file for each city. The format and the rules are in `../site/atlas/README.md`; the page serves the same files.

- `roster.tsv`: the 1,306 places the percentage counts. Every place that was at least an important regional city before 1900, plus the most important place of every country that would otherwise have none. Made by `tools/roster.py`. Do not make it again without need: it changes the percentage.
- `tools/check.py`: accepts or refuses, counts, and writes `../site/atlas/index.json`.

      python3 atlas/tools/check.py                    everything, and the percentage
      python3 atlas/tools/check.py aksum              one city, with every fault
      python3 atlas/tools/check.py point cairo 1200   everything known about one city in one year
      python3 atlas/tools/check.py todo cairo         what is still unknown

Clothes, food and real sizes were filled on 2026-12-24 as far as the pages allowed. Next: the network of power below, or more cities toward 10%. Letting outside agents in comes later.

## Next in the language: the network of power (idea, not built yet)
Asked for on 2026-12-24: tie the people to each other, so an agent can see from the inside how power moved.
- One file, `../site/atlas/people.json`: every person once, with an id. Today a ruler of an empire is written again in each city: 457 of the 2,245 names stand in more than one city, and that is where the net already begins.
- One line for each tie: from, to, kind, years, src, sure. Kinds: parent, spouse, sibling, successor, appointed, serves, advises, teaches, allied, rival, at war, overthrew, killed, pays tribute to, patron of, trades with.
- Groups are points too: army, court, clergy, guilds, merchant families, tribes, so power that is not in one hand can be shown.
- Power itself: what each one holds (army, land, tax, faith, trade, water, birth) and over whom. Then `check.py point` can answer who leads, who stands behind them, who wants them gone, and what changed.
- A source is needed for every tie; a guess about motive is marked as a guess.
