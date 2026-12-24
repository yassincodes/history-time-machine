# Time Machine: handoff

Read this first, then STATE.md (current state and weak points).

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

Paused: deeper facts for the cities other than Baghdad, for the talks (TALK.md).
Never tested: a real phone, sound by ear.
