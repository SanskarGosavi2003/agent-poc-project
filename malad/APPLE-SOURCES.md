# Parts modelled from Apple Maps pictures (list made 2026-12-26)
Apple's Maps terms rule out derivative works and reuse of its content without written agreement. No Apple picture is in the page or the repository, but the shapes, colours, heights, positions and board words below were taken by looking at or measuring them. No new lookups. Each part is to be redone from open sources (Mapillary with credit, openly licensed photos, OpenStreetMap, Overture, Sentinel-2) or taken out.

| Part | Where in the build | How it was used |
|---|---|---|
| East metro line, columns, portal frames | up48, metro_line.json, metroroads.py | positions measured from overhead pictures |
| Khandwala Lane: fronts, gates, compounds, roofs, settlement behind | up55, up56, up59, up60, up61, up66, up67, up68 | traced from street views and overhead pictures |
| Daftary Road and Poddar Road fronts | up77, up83, up85 and the patches between them (to check one by one) | street views |
| 16 road files: akvaidya, chincholi, chunilal, daftary, dattamandir, karwa, linknorth, linksouth, maladmarve, mbdesai, mgroad, poddar, ranisati, svmid, svnorth, svsouth | match/*.json through up87 | written from street views |
| Stations looked at: CSMT, Churchgate, Bandra | mumbai/src (to check) | up to 10 street or overhead pictures |
| Daylight levels | up58 onwards (to check) | brightness compared with street views |

Not from Apple: base map, outlines and heights (open data); shop boards from Mapillary photos (credits.txt); the ten Fort and Colaba landmarks, whose file says general knowledge and map outlines.

Still on this Mac, git-ignored: the saved pictures in malad/work/ref.
