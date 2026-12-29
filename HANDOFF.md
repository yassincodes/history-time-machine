# Time Machine: handoff

Read this first, then STATE.md (current state and weak points).

**The goal now is the text, not the 3D.** Its internal name is RESIM: the language agents read to reboot the simulation of the past. All of history, written so that an agent understands it: every city of the world, every era, its leaders, known people and what they did, its people and how they lived, the shape of the city, and every building. Someone points an agent at a city and an era, and the agent finds all it needs there to start rebuilding it.
- The files: `site/atlas/<city>.json`. Format and rules: `site/atlas/README.md`. The list, the checker and the percentage: `atlas/README.md`. The bar is at the top of the About page.
- Opening it to other people's agents comes later, not now.

- `site/` is the whole page: plain HTML and JavaScript, no build step. Everything else here is source data, tools and tests.
- Run locally from this folder: `python3 -m http.server 8000 --directory site`, then open http://localhost:8000
- "Talk" with people uses the `sample` capability of claude.ai artifacts, so it does not answer on localhost.
- The live page is a claude.ai artifact made from `site/`. To update it, publish `site/` to that same artifact as a new version, and keep its declared capabilities (sample, ui). Read the live version first: it may be newer than this copy.
- Formats: CONTRACT.md (cities and landmarks), GUIDE.md, NAMES.md, TALK.md. Some tests and tools hold paths from the machine they were written on (`/root/w/...`); adjust them.
- Left out of this copy: raw source downloads and older versions of the site. Some notes mention them.
- Data credits: DATA-SOURCES.md. Keep them when the data is reused.

Rules for the page
- English only on the page. Search understands Arabic.
- Everything clean: no explanatory sentences on the front. Known/imagined information is only on the About page.
- Every city matters equally, not only Baghdad.
- Do not build: standing still while the years run and the city grows.

Paused: new 3D scenes, and deeper facts for the cities other than Baghdad, for the talks (TALK.md).
Never tested: a real phone, sound by ear.

Carthage and Petra joined: this branch holds both. `python3 tools/page.py <empty folder>` makes their own private page (the whole site, both documents as pages); it is separate from the live page. Petra: read petra/ first, its document is the standard there.
Carthage: read carthage/README.md first. The document is the standard: the list, the document and the 3D scenes share the same numbers.
