# Time Machine: state, 2026-12-24 12:02 UTC
English only; search understands Arabic; characters answer in the visitor's language.

## Clean front and About page (everything clean: known/imagined info ONLY on the About page, never in the guide or on the front)
Front = search, map, year, BC/AD, dial, Go, plus two round buttons on the map (whole world, i = About). No sentences; trouble only as #note over the map. Famous trips open as a list when the search box is tapped.
About (#about, function about() in app.js): this place and year, the three levels, landmark evidence, estimates, sources of scene and guide, per-fact sources of the talk notes, data credits (GeoNames CC BY 4.0 etc.).
Removed from scene, landmark cards and guide: the level line, the evidence line, Sources, estimate notes. Kept: "Imagined character, voiced by AI" in the talk header, and the walking hint that fades on arrival.
Map on a 390x780 phone: about 634 px high, was about 290 to 340. Same layout on all sizes. Test: tests/front.js W H tag mapHeight.
Known small bug, not touched: typing a year above 1900 while AD is on, then tapping BC, gives 1900 BC (choose BC first).

## Talking with people
talk.js: what is known in a year (notes), who a figure is (cast), the instructions (rules), the fact sheet on the city card. app.js: section "talking with people". life.js: a held figure stands still and faces the visitor.
Facts: site/talk/<city>.json, format in TALK.md, tools in talk-tools/ (chk_talk.py, merge_talk.py). Add the id to TM.talk.have([...]) at the end of talk.js.
Only entries valid in the arrival year, or over by then, reach the model. Uses the page's `sample` capability on the visitor's own account.
Cities with a talk file: baghdad. All others run on the travel guide only until their file is written (all cities should reach the same depth).
Tests: tests/chat1.js W H City year (whole flow in jsdom, fake Claude), tests/gen.js (exact prompts to file), tests/flow.sh.

## Integrated and live
31 cities with landmarks (Carthage has two files: carthage to -146, carthage2 from -145), all 32 guides, 541 states / 6,088 reigns, 10,652 places with names by year, engine pieces speed/life/look/house.
The folders engine/, data/, batch2/ are the pieces as delivered; batch2/carthage2 has windows floating in the air, fixed only in site/.

## Never tested
A real phone, a real browser, sound by ear, real answers from inside the page (they were tested with the same prompts outside it).

## Known weak points
Borders approximate. Ruler gaps: Tunis Hafsids 1394-1435 and early Ottoman, Carthage before 146 BC, Muhammad Ali, Charlemagne. Populations thin in Africa and Asia. Many positions and sizes in the second batch are estimates. Paris has few lamps at night.

## Decided against (do not build)
Stand still while the years run and the city grows around you.
