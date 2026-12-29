# Changes Petra made or needs in shared files

These files are used by other cities too.

## Made, each in a commit of its own

1. `site/city.js`: Petra runs from -7000 to 2026. A place whose `TM.DOCS` row ends after `TM.MAX` gets that end as its own last year (`k.o.last`).
2. `site/app.js`: the year counter ends at `top()`, the last year of the chosen place. Every other place still stops at 1900.
3. `site/city.js`: a fifth entry in a `TM.DOCS` row names the model file under `site/lm` when it is not the place's own. New rows: `littlepetra`, `aaron`, `wadimusa`.
4. `site/places.js`: three places, Little Petra, Mount Aaron and Wadi Musa.

## Still wanted

1. `site/world.js`, `raw`: the engine has no real ground heights. `site/lm/petra.js` wraps `TM.World.prototype.raw` and acts only on a city that has `land`. The same few lines belong in `world.js`.
2. The city contract allows `half` up to 850. Petra uses 1850 and Wadi Musa 1640, because no distance is shortened.
3. `DATA-SOURCES.md`: credits are missing for OpenStreetMap and the building outlines of Overture Maps (ODbL), and for the Copernicus DEM (ESA, DLR, Airbus).
4. Search: "Wadi Musa" shows Petra first and Wadi Musa second, because `site/data/hist.txt` gives Wadi Musa as an old name of Petra.
