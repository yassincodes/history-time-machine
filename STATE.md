# Time Machine: state, 2026-12-24 12:02 UTC
English only; search understands Arabic; characters answer in the visitor's language.

## Clean front and About page (everything clean: known/imagined info ONLY on the About page, never in the guide or on the front)
Front = the flat map in turquoise and white enamel (chosen by the user over a dark globe, which had no feeling of time travel), search and three tabs (Map, Link your agent, About) at the top, year, BC/AD, dial and Go at the bottom. A Globe button at the bottom left changes to the satellite globe and its dark look (`#machine.space`, S.ball; earth.js, NASA Blue Marble in site/img, fetched only then; without WebGL a plain ball). hist.js writes the names over both: TM.flatView and TM.earthView answer the same questions. No sentences; trouble only as #note over the map. Famous trips open as a list when the search box is tapped.
About (#about, function about() in app.js): this place and year, the three levels, landmark evidence, estimates, sources of scene and guide, per-fact sources of the talk notes, data credits (GeoNames CC BY 4.0 etc.).
Removed from scene, landmark cards and guide: the level line, the evidence line, Sources, estimate notes. Kept: "Imagined character, voiced by AI" in the talk header, and the walking hint that fades on arrival.
Same layout on all sizes. `site/agent.html` (Link your agent, a tab at the top beside Globe and About; the tabs carry the city and year along, and the internal name of the text is never shown on the site) shows and copies the text of one city and year. To publish, run `python3 atlas/tools/pack.py <folder>` and publish its files in place of site/agent.html and site/atlas.

## All of history, in text (the main work now)
618 of 2,532 places (24.4%), 71 of them written by agents on 2026-12-24 from Wikipedia pages only; 30 random events of those were read against their pages. 31 come from the cities that already have a 3D scene. Ouagadougou was left out on purpose: its pages know three places before 1900. `python3 atlas/tools/check.py` gives the numbers of today. The network of power (`site/atlas/power.json`) covers 363 cities; see `atlas/README.md`. `site/atlas/draft/` holds sentences a script pulled from Wikipedia: nobody has read them, and they are never counted in the percentage.
Cheap way, tried on Amman, Rabat, Peshawar, Tashkent and Cape Town: `atlas/tools/digest.py` cuts a city's pages to 17 to 34 KB, and one small agent writes from that, with well under half the reading per city of the first way. The facts sampled were right, but these five are thinner in named people, deeds and daily life; the next brief must ask for those.
The list is 2,532 places (those that stood in it twice are out): the 1,306 chosen from our data, plus Wikipedia's own list (`atlas/wiki-list.tsv`: the cities of its Vital Articles that existed before 1900, and ancient cities with pages in ten or more languages). Made by `atlas/tools/widen.py`. Still outside: old towns that are on neither list (Lamu, Hoi An), and nine ancient cities whose place nobody knows (Akkad among them).
309 cities were written in rounds; the last 96 by `atlas/tools/short.py`, at about a quarter of the cost. Towns with too few old buildings on their pages wait in `atlas/thin/`. Checked by script: 93% of their events have the year on the page named, about 3% have it nowhere on that page and do not say "about". From 2026-12-25 on, years are not typed by the writer: `atlas/tools/job.py` gives every dated sentence a number, the writer names the number, and the script puts in the year and the page. Script drafts (`site/atlas/draft/`, dated sentences quoted from Wikipedia, not read by anyone) now exist for 2,491 of the 2,532 places; they are not counted in the percentage.
Weak points: the check proves the form, not the truth. The new texts rest mostly on Wikipedia and UNESCO pages. In the 31 scene cities the eras and buildings are not yet tied to one source each (`src: null`), and where a size is only `model_plan` it is the ground plan of our model, not a measurement. In the first 68 cities clothes are known in 76% of the eras and food in 87%, but nearly always from the wider culture of the time (`people.wider`), not from the city itself. Real sizes there: 292 of 779 places; the rest have only the plan of our own model, or nothing. Language, money, population and city area are the emptiest fields now.
Lists of rulers in the scene cities are complete reigns; in the new cities only the rulers named in the pages read.

## Talking with people
talk.js: what is known in a year (notes), who a figure is (cast), the instructions (rules), the fact sheet on the city card. app.js: section "talking with people". life.js: a held figure stands still and faces the visitor.
Facts: site/talk/<city>.json, format in TALK.md, tools in talk-tools/ (chk_talk.py, merge_talk.py). Add the id to TM.talk.have([...]) at the end of talk.js.
Only entries valid in the arrival year, or over by then, reach the model. Uses the page's `sample` capability on the visitor's own account.
Cities with a talk file: baghdad. All others run on the travel guide only until their file is written (all cities should reach the same depth).
Tests: tests/chat1.js W H City year (whole flow in jsdom, fake Claude), tests/gen.js (exact prompts to file), tests/flow.sh.

## Integrated and live
31 cities with landmarks (Carthage has three files: carthage -814 to -30, carthage2 -29 to 900, carthage3 901 to 2026; see carthage/README.md), all 32 guides, 541 states / 6,088 reigns, 10,652 places with names by year, engine pieces speed/life/look/house.
The folders engine/, data/, batch2/ are the pieces as delivered; batch2/carthage2 has windows floating in the air, fixed only in site/.

## Carthage, all of it (December 2026)
`carthage/` holds the fixed list of 199 landmarks, the document with a link and the exact sentence for every fact, and the tools. The three scenes are written by `carthage/tools/scene_punic.py`, `scene_roman.py` and `scene_modern.py` (needs shapely); do not edit the JSON by hand. Streets are lived in: shopkeepers, buyers, workers and hammer sounds (`lively`, imagined and marked so); Punic streets are beaten earth with steps, Punic walls white with no ground-floor windows, as the document says. Real ground, shore and distances; the houses and streets after 1906 stand on their real outlines (`carthage/data/today.json`).
All 919 facts of the Carthage document were read against their sentences (29 December 2026): 57 now carry a second sentence (`also`), values that said more than their source were cut down or corrected, and what the source only supposes is marked `inferred`.
A new agent then built six landmarks from `carthage.json` alone (29 December 2026). What it missed is now in the document: ground height and drawn size (`built`, from `tools/measure.js`), which figure to follow (`data/choices.txt`), what no source gives (`missing`), one measurement in each fact. Still not in any source we read: most heights, the direction of most fronts, the ancient ground, most colours.
The year dial ends at 1900 for every place except where a file goes further (`TM.maxOf`), today only Carthage.
OpenHistoricalMap and twelve excavation reports or studies (Persee, OpenEdition) are used; of the Persee articles only the first page was readable. Books such as Hurst, Lezine and Rakob were not read. The `shedring` model has 29,716 triangles, above the limit in CONTRACT.md.

## The place from above (30 December 2026)
A tap on the small round map lifts the eye above the same 3D scene (`view.air`, `rise`, `land` in view.js; `above`, `goDown` in app.js). Drag, pinch, twist, wheel, arrow keys and three buttons move the picture. A tap on the ground, a roof or water lands at the nearest place where one can stand (`sight` and `findFree` in world.js). "Back to where I was" or Escape returns without moving. The year stays. It is shared code, so it works in every scene; it replaces the old flat map card.

## The trial copy of the whole site (30 December 2026)
`python3 tools/page.py <empty folder> <city folder>` makes the whole Time Machine with Carthage, Petra and one more finished city. Pompeii joins this way: it was made on this same engine, so it opens as a city like the others (`TM.addDoc` in city.js), with the same walk, guide, people and view from above. Its files are NOT in this repository, because the repository is public: they are read from its private page. The head of tools/page.py says what a city folder holds; Athens can come the same way and take the place of the scene it has now. `stops` in a city file names the years worth seeing: a tap on the year while walking lists them.

## Never tested
A real phone, a real graphics card, sound by ear, real answers from inside the page (they were tested with the same prompts outside it).

## Known weak points
Borders approximate. Ruler gaps: Tunis Hafsids 1394-1435 and early Ottoman, Carthage before 146 BC, Muhammad Ali, Charlemagne. Populations thin in Africa and Asia. Many positions and sizes in the second batch are estimates. Paris has few lamps at night.

## Decided against (do not build)
Stand still while the years run and the city grows around you.
