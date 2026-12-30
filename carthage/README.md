# All of Carthage

A journey through time from the first city to the last: a document with every landmark, and the same figures built in 3D.

> **The document is the standard.** Whoever wants to go on building or to change something starts here. A fact changes in the document first, with its source, and only then in the 3D.

## The document

- `LIST.md`: the fixed list of 199 landmarks.
- `doc/`: the readable document, one file for each age. Each fact has its link and the exact sentence it comes from.
- `carthage.json`: the same document for programs. `about` at the top explains every field. An agent that has only this file can build a landmark for a given year: place, ground, sizes, materials, colours, states over time, which figure to follow where they differ, what no source gives (`missing`), and what is imagined. This was tested: a new agent that had only this file built six landmarks from it, and what it could not find or understand was then added. A second new agent did the same with six others and looked for contradictions in all 199.
- `data/`: where we write. `list.txt` is the list, `facts-*.txt` the facts, `models.txt` what is imagined in the 3D, `choices.txt` which fact the 3D follows where the facts differ, and why, `measured.json` the sizes measured in the 3D, and for large buildings the place and size of each part (written by a program; `b.part('Name')` in a model names what is drawn from there on), `pages.txt` the short names of the pages.
- `pages/`: a saved copy of each page we read (Wikipedia, CC BY-SA 4.0, with its authors) and Wikidata (CC0). In `pages/web/` and `pages/ohm/` only the sentences and figures we used from excavation reports, studies and OpenHistoricalMap are kept; the links are in `pages/web.tsv`. Of the articles on Persée we read only the first page, because that is what the site shows to programs.

## To change a fact

1. Write it in `data/facts-<age>.txt`, under the landmark: `field: value in English ~ page key ~ a few exact words from the page`. If one sentence does not carry the whole value, add more pairs of `~ page key ~ words`, or cut the value down to what the sentence says.
2. Run `python3 carthage/tools/build.py`. It takes the full sentence from the saved page and refuses words that are not there. It also refuses text that is not English, and a landmark whose line in `models.txt` does not agree with the 3D.
3. Change the 3D in the scene script, and write in `data/models.txt` what is imagined.
4. Run the scene script, then `node carthage/tools/measure.js` (with `NODE_PATH` set to where Playwright is), then `build.py` again. `measure.js` measures every landmark in the finished 3D: the height of its ground and its drawn size. `build.py` stops when a landmark has not been measured.

## Rules

- A fact comes from the page, never from memory. What was not found says "Looked and did not find".
- When the sources differ, all the figures are kept, and `choices.txt` says which one the 3D follows.
- One measurement in each fact, and the value says what it measures: "The arena is 64.66 metres long", not "64.66 metres".
- Everything is written in English. Names and quotes also keep their own language.
- Limits of the list: the city of Carthage, its walls on the isthmus, the aqueduct that fed it, and the Jewish cemetery of Gammarth, because the source counts it to the people of Carthage. Sidi Bou Said, La Marsa and La Goulette are cities of their own.
- `site/atlas` is an old archive. No fact here is taken from it.

## The 3D

Three scenes one after another: `tools/scene_punic.py` (814 to 30 BC), `tools/scene_roman.py` (29 BC to 900), `tools/scene_modern.py` (901 to 2026). They write `site/cities/carthage.json`, `carthage2.json` and `carthage3.json`; streets, houses, walls and water are there. Every landmark of a scene carries `doc`, the ids of its entries in the document; `tools/docid.py` holds that table and stops a landmark that has no entry. `tools/shoot.js` takes pictures, and the pictures are in `pictures/`.
