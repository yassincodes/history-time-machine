# Data sources and credits

The files in `data/` and the place and ruler files in `site/` are built from these sources. Values were selected, matched, merged and simplified.

- Wikidata, https://www.wikidata.org: CC0. States, rulers, dates, populations, names (`data/names/wikidata/`, `data/rulers/wdq/`).
- Pleiades, https://pleiades.stoa.org: CC BY 3.0. Ancient places. R. Bagnall et al. (eds.), Pleiades: A Gazetteer of Past Places.
- GeoNames, https://www.geonames.org: CC BY 4.0. Today's cities.
- Reba, Reitsma and Seto 2016, Spatializing 6,000 years of global urbanization from 3700 BC to AD 2000, https://doi.org/10.1038/sdata.2016.34: CC BY 4.0. City populations, after Chandler and Modelski.
- E. Buringh, European urban population 700 to 2000, https://doi.org/10.17026/dans-xzy-u62q: CC0.
- T. Hotham, The Renamed World, https://github.com/Tristan-Hotham/renamed-world: CC0. Built on Wikidata.
- Wikipedia, https://en.wikipedia.org: CC BY-SA 4.0. Facts in `site/atlas/`, in our own words; each file lists its pages.
- UNESCO World Heritage Centre, https://whc.unesco.org: facts in `site/atlas/`, in our own words; each file lists its pages.

Single facts looked up on other pages name the page next to the fact, in each file's `src`, `sources` or last column.

`site/three.min.js` is three.js, MIT licence, Copyright 2010-2023 Three.js Authors.

## Picture of the globe
`site/img/earth.jpg`: NASA Blue Marble, public domain; the copy comes from the npm package three-globe (MIT). `site/img/earth-height.jpg`: the elevation picture from the same package, saved as JPEG. A modern view, whatever the year.

## Carthage: ground, shore and ruins
- Shore, lagoons and outlines of ruins: Overture Maps 2026-12-16.0, base theme, made from OpenStreetMap (© OpenStreetMap contributors, ODbL). Used in `carthage/data/land.json` and the city files of Carthage.
- Heights: Terrain Tiles on AWS (Mapzen/Tilezen; SRTM, GMTED and others). Used in `site/cities/carthage.dem`. These are the heights of today.
- Facts: Wikipedia (CC BY-SA 4.0) and Wikidata (CC0), each with its page and sentence in `carthage/`.

## Petra, Little Petra, Mount Aaron and Wadi Musa: ground and buildings
- Heights: Copernicus DEM GLO-30, © DLR/Airbus, provided by ESA. These are the heights of today.
- Shapes on the ground and building outlines: Overture Maps 2026-12-16.0, made from OpenStreetMap (© OpenStreetMap contributors, ODbL) and other building data.
