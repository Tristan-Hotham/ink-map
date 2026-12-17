# A Tolkien-Style Map of the Whole World · Data sources and reuse

OpenStreetMap data remain under the ODbL. The Hull lost-village layer has separate non-commercial ShareAlike terms. The study licence does not cover the converted voyage tracks. Keep these layers and their credits separate.

The underlying OpenStreetMap extracts for fortifications and pilgrim routes are offered under ODbL 1.0 in the data folder of the public repository. Preserve the OpenStreetMap attribution in exports. Village tiles in data/life/lost_villages derive from Beresford’s Lost Villages, University of Hull, CC BY-NC-SA 4.0. The non-commercial and ShareAlike conditions stay with those data. Sea routes and wind summaries reflect conversions of the 2007 García-Herrera release of CLIWOC 2.1. The CC BY 3.0 licence on the original does not establish a licence for all intermediate conversions.

## Sources

- [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright)
- [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)
- [Beresford’s Lost Villages, University of Hull](https://dmv.hull.ac.uk/)
- [García-Herrera, CLIWOC 2.1, PANGAEA](https://doi.pangaea.de/10.1594/PANGAEA.743343)
- [GeoPackage conversion](https://stvno.github.io/page/cliwoc/)
- [Francisco Correoso, cliwoc_vis](https://github.com/kikocorreoso/cliwoc_vis)

The author’s code is MIT licensed. Third-party software and data keep their original terms. See LICENSE and the study documentation for other credits.

## Independent coordinate check · 2026

The [CLIWOC 2.1 archive at DANS](https://doi.org/10.17026/dans-2bx-dutg) lists CC0 1.0. The file checked was CLIWOC21.zip, SHA-1 dea695b8432f4d7c485dba0e0c7d556adf9bdb3d. The original analysis used converted files. The DANS licence applies to the DANS release. It does not establish the terms for the converters’ code, formatting, selection or metadata.

[Verification script](https://github.com/Tristan-Hotham/ships-before-steam/blob/main/code/check_dans.py). Run **python code/check_dans.py CLIWOC21.zip** in Ships Before Steam. Optionally supply the path to The Inked World’s data/sea/lanes.json as the next argument.

- Ships Before Steam. All 259,522 route positions across 6,524 passages matched the source logbook and a date within the passage. Coordinates were compared in hundredths of a degree after wrapping longitudes. For 3,799 positions there was more than one candidate observation.
- The Inked World. All 2,923 points on 90 lanes occur in the source. This is a location check only. It does not verify the identity of a ship or voyage.
- Winds. Matching candidates in date order reproduced the observation count, direction and steadiness together for 522/537 annual cells, 324/328 December to February cells and 349/356 June to August cells. The other 26 comparisons remain unresolved. This is a sensitivity check, not a reconstruction of all fields.

For a new analysis, start from the DANS data and document any new sorting, selection and conversions. Preserve the source credits for the historical analysis.
