# Changes Petra needs in shared files

None of these is made. They touch files that other cities use too.

1. `site/city.js`, `TM.DOCS`: Petra is listed for the years -300 to 1900. The scene covers -7000 to 2026.
2. `site/app.js`: the year dial ends at 1900, so the ruins as they are today cannot be reached from the site.
3. `site/world.js`, `raw`: the engine has no real ground heights. `site/lm/petra.js` wraps `TM.World.prototype.raw` and acts only on a city that has `land`. The same few lines belong in `world.js`.
4. The city contract allows `half` up to 850. Petra uses 1850, because no distance is shortened.
5. `DATA-SOURCES.md`: credits for OpenStreetMap (ODbL) and the Copernicus DEM (ESA, DLR, Airbus) are missing.
6. Places outside the square (Little Petra, Beidha, Sabra, Aaron's tomb, Wadi Musa town) need scenes of their own. `TM.DOCS` has one scene for each city.
