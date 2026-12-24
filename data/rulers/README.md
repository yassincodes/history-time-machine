# States and rulers, English
- regions/r_*.json: guide regions (contract part B). ruler_sources.csv: Wikidata item of every ruler and office.
- guide/: rome, carthage, tenochtitlan (new), beijing (rulers added).
- build.py: writes data/guide.json (states) and data/rulers_<region>.json (loaded per place). guide.js: matching loader.
- test_guide.js: node test, 80 cities. scripts/: rq*.py queries, table.py states and areas, realms.py, drop.json, gen.py, check.py, ctl.py, cities3.py.
Areas are drawn by hand and approximate. Rulers and dates come from Wikidata statements.
