# Malad subway (railway underpass)

Tags: **[S]** seen in a picture I looked at · **[M]** measured from this project's own map data (`roads.json`, `buildings.json`, `base.json`) · **[R]** reported in text by a source, not checked by eye · **[E]** estimated.
Hex colours marked * are medians sampled from the still, so they include its lighting and compression; the rest are judged by eye. Positions are project metres (x east, y south). Traffic drives on the left.

**Best evidence:** two stills showing two portals. Nothing found shows the middle of the tunnel in daylight, and no source gives official dimensions.

## Where it is
- [M] West mouth near (676,-298), about 180 m east of SV Road by an approach lane. East mouth meets Datta Mandir Road at (840,-300). About 280 m north of Malad station.
- [M] Two one-way carriageways, 9.5 m each: eastbound on the north (y about -306 under the tracks), westbound on the south (y about -290).
- [M] Five track centrelines cross at x 748 to 775. Allowing 2.5 m each side gives about 32 m. [R] A sixth line was added in 2024, which the map may not have; with it the covered length is about **37 m** [E].
- [M] The underpass roads carry level 0 in `roads.json`, so nothing in the map data drops them under the tracks.

## Portal A: turquoise, train passing above (still ByJfyULV2TI hq1)
- [S] Wide, low rectangular opening with a flat top. No arch.
- [S] Abutments and wing walls painted dull turquoise, #607274* (real paint probably nearer #5F9EA0).
- [S] Along the top edge a deck girder with yellow and black hazard blocks, #E0B020 / #222222. A silver-grey local train runs directly above it.
- [S] The road runs almost level up to the mouth. The railway is on a low embankment, so this is a shallow dip, not a deep ramp.
- [S] Approach: wide worn grey concrete, #8D8D88*. Left: corrugated blue sheet wall, #4F8FB5, and stacked scrap. Right: one large spreading tree just beside the portal, parked van and motorcycles, a 3-storey pale building with a red sign and blue tarpaulin awnings.
- [S] A second dark recess shows right of the main opening, behind the parked vehicles.
- [E] I take this as the **west** side: the video is of the Malad fish market, which another video places on Sainath Road near the station. The still itself carries no place name.

## Portal B: bare, dirty (stills ej-rYKpFM2I, titled "Malad Subway During Monsoon")
- [S] Flat deck on very dark abutments, black-brown with grime, #332F24. Rough exposed masonry at the left corner, smoother grey-brown cement retaining wall #7F7A73* further out.
- [S] A pale cream pipe about 0.2 m thick runs the full width along the top edge of the deck, #C9C4AE. An orange hose loops over the right-hand wall.
- [S] Left approach wall about 2 m high near the camera, with vegetation and rubble on top. Grey steel overhead-line masts and wires stand on the embankment above.
- [S] Pedestrians use the right-hand side of the opening, and a metal railing guards that side at the mouth.
- [S] Road surface: interlocking paver blocks, wet dark brown, #534C43*. Suggest #7A7065 when dry [E].
- [S] Beside the approach: a post with yellow and black bands, blue-green diesel dewatering pumps #1F3336 with a fat green suction hose, rubble.
- [E] Side unknown. Use it for the east portal until a photo proves otherwise. Older footage; the wall may have been painted since.

## Inside
- [S] Very dark, daylight visible at the far end, vehicles in the opening and people along the side.
- [S] In every still of portal B the vehicles in the opening face the camera. That fits one direction per opening.
- [E] So model **two separate one-way boxes** with solid ground between them, matching the 16 m gap between the map carriageways and the second recess at portal A.

## Sizes to use
| Item | Value | How |
|---|---|---|
| Clear height | 3.3 m (range 3.0 to 3.5) | [E] a small hatchback (1.59 m tall) is about 64 px where the opening is about 140 px; a motorcyclist in portal A gives about 3.0 m |
| Clear width per box | 9 to 10 m | [E] motorcyclist scale at portal A; map width 9.5 m |
| Raised footway | 1.2 m wide, 0.3 m high, railing 1.0 m | [E] |
| Deck and girder depth | 1.0 m | [E] |
| Road dip below surroundings | 1.0 to 1.5 m | [E] level look of portal A plus repeated flooding |
| Length covered | 37 m (32 m if only five tracks are modelled) | [M] track spread plus [E] sixth track and margin |

## Driving through
- **West to east:** blue sheet wall on the left, large tree and shops on the right, turquoise wing walls, dark box, then out to the T-junction with Datta Mandir Road.
- **East approach, Datta Mandir Road:** [S] long compound wall painted with army murals (a camouflaged tank on sky blue, jungle greens), then a bright yellow panel and green gates; footpath with red and white kerb and square drain grates; median with yellow and black kerb and shrubs; large trees; white 5-storey blocks opposite. The walk video covers Datta Mandir Road; how close this wall is to the subway is not known.
- **East to west:** grimy retaining walls and pumps, dark box, then the open concrete area towards SV Road.

## Dressing
- [S] Flooding: brown water #B49A62 up to a car's windows (July 2024 report), white-painted steel railings beside the flooded road, a yellow mobile crane.
- [R] One dewatering pump failed in June 2018; the subway is closed to traffic in heavy rain.

## Not found
Height-limit sign, bridge number, name board, tunnel lighting, any official width, height or length (three separate searches, including city and railway news, found none).

## Sources
Viewed 25 December 2026. YouTube: only the public preview stills were looked at, not the videos. No pictures are stored in this repository.

- https://www.youtube.com/watch?v=ByJfyULV2TI : portal A, frame hq1
- https://www.youtube.com/watch?v=ej-rYKpFM2I : portal B, all four frames
- https://www.youtube.com/watch?v=SdxXS5fmt30 : car recovered from the flooded subway, TV9
- https://www.youtube.com/watch?v=mQvbPvAkTXU : night flood, NDTV
- https://www.youtube.com/watch?v=jcu7zpdpAZo : listing places the fish market on Sainath Road
- https://www.youtube.com/watch?v=fcwx-NG97oA : Datta Mandir Road walk
- https://www.railpost.in/6th-line-western-railways-project-to-commission-goregaon-kandivali-stretch-starts-27th-august/ : sixth line at Malad
- https://togethervcan.in/?p=1931 : pump failure, June 2018
