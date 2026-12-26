---
name: road-checkpoints
description: Checkpoints every road in the Malad 3D page must pass, from first pictures to publishing. Use when starting, resuming or finishing any road, lane, junction or compound in malad/, and before saying a road is done.
---

# Road checkpoints

`street-match` says how to model one front. This says what must be true of a whole road, in order. Khandwala Lane (up55 to up64) is the worked example. Copy the list into `src/HANDOFF.md` under the road's name and tick it there; a road is done only when every box is ticked or its gap is written down.

## 1. Before modelling
- [ ] Overhead picture taken; road line, width, junctions and dividers compared with `roads.json` and corrected first.
- [ ] Sources allowed: Mapillary (with credit), openly licensed photos, OpenStreetMap, Overture, Sentinel-2. No Apple Maps or Google Street View pictures of any kind, not even as reference. Where the lines below say street views, overhead picture or 3D aerial view, only these sources count.
- [ ] Street views saved for both sides, both ends, every side lane, gate and compound mouth. Few at a time; stop if throttled. List the stretches with no view.
- [ ] Every picture labelled with what it really shows. The view may look another way than asked: check with the road's vanishing line, which side the row is on, and a landmark already built.
- [ ] Generated things there listed: outlines, boards, trees, stalls, lamps, parked vehicles, pavement, weeds.

## 2. Measuring
- [ ] Camera spot solved (`cams.py`, `fit.py`), then proved: render the page from it, and road, far buildings and poles must line up before anything is built.
- [ ] Shop edges agree within 0.3 m between two views. If not, trust posts' feet and overhead outlines.
- [ ] Heights checked against something known: a person 1.7 m, a door 2.1 m, a shutter 2.4 to 2.7 m.

## 3. Building
- [ ] Every front in order, no gaps, none twice. Each has its own depth, roof edge, awning, step and wear.
- [ ] Open shops have a real inside (back wall, shelves, counter), not a dark sheet. No solid block standing in front of it.
- [ ] Compounds, side lanes, gates and stairs built as far as pictures show, with the same care as the fronts. Open gates are open.
- [ ] Corners: both faces of the corner building, and what is seen down the other road.
- [ ] Ground matches: earth, concrete, tiles, kerb, drains, manholes. No generated brick showing through.
- [ ] Small things from the pictures: poles, cables, meters, bins, tables, sacks, plants, parked two-wheelers. Nothing added because it is "typical".
- [ ] Words only where readable. Unreadable boards get marks. No phone, tax or licence numbers, no personal names, no faces, no copied artwork.
- [ ] What stands behind the front, and the roofs from above, are believable.

### Whole buildings and gallis (a road is not done without these)
- [ ] Every building touching the road is right all round, not only its front: footprint, number of floors, roof shape and what is on it, sides, back, stairwells, compound walls.
- [ ] Every small galli off the road is built: mouth, width, bend, paving, drain, doors, steps, wires, and the houses along it.
- [ ] Sources tried for each, in order: overhead picture, street views from other roads and angles, the 3D aerial view, then public photos and listings on the web (reference only, never copied into the page). Write down which source gave what.
- [ ] Read every building and society name off the boards first, then search each NAME online ("<name> Malad East"): flat and shop listings often show the compound, the back, the gate and the number of floors. NoBroker project pages have had real photos (Priti Apartment: courtyard side and gate). Square Yards pages mostly show stock pictures. Floor counts in listings disagree with each other: trust a count only when a picture agrees.
- [ ] Take out generated things the pictures do not show on this stretch: railings, street trees, stalls, parked vehicles, grass, name boards.
- [ ] Order of work across the map: main roads first, then named lanes, then unnamed gallis; nothing is dropped.
- [ ] Anything no source shows is built plainly to fit its neighbours and listed as estimated.

## 4. Looking
- [ ] Each picture beside a render from the same spot (one script per stretch: `south.sh`, `corner.sh`, `mouth.sh`). First view is a warm-up and is not judged.
- [ ] Also from above, close up at walking height, and along the road both ways: these show floating, buried, doubled and smeared things the matched view hides.
- [ ] Compare in this order: outline, height, position, colour, wear, words, small things. Fix the largest; repeat until no large difference is left.
- [ ] Look for: board painted twice, name hidden by its awning, stripes or stains too strong, smears (two random numbers used for one edge), whites too white, props inside walls, people or cars standing in props.

## 5. Checks
- [ ] `chk.sh` prints the page size; page loads; `allchk.sh` run after the last change. If one check times out because others are running, run that one again alone.
- [ ] Every number worse than last time explained by place (`turnwhere.js`, position of posts passed through), not waved away. New faults on this road are fixed; old ones elsewhere are written down.
- [ ] Never say results match the last version without comparing them.

## 6. Finishing
- [ ] `streets.json` stretch marked done; HANDOFF lists what was seen, what is estimated, what is open.
- [ ] Commit and push to the working branch; read the live version, publish over it, run `host.py`.
- [ ] Show own renders (never the reference pictures) and say what is estimated. Then start the next road without waiting.

## Light and heights (added 2026-12-26)
- Compare the light by numbers: put the road's street views in `malad/work/views_*.txt`, run `bash lt.sh a` in malad/src. The middle level and the red/green/blue means should be within about 15 of the pictures. If one road is off, suspect its materials (too stained, too dark) before touching the map-wide light in up73.
- Painted walls are `plain`; bare stained concrete is `conc`. Shop interiors must stay dark, awnings must throw shade, whites must look white.
- Get building heights from the lean of the walls in the overhead picture (about 0.18 m east and 0.30 m south per metre of height in close_se.jpg; measure it again for every other picture).
- Add the finished stretch to `DONE` so that no generated grass or lamp stands in it, and look at the stretch at 13:00, 17:30 and 20:30.

## Night and goods
- Look at every new stretch at 21:00 as well as by day: open shops glow, light falls on the pavement, shut shops stay dim, trees and compounds stay dark.
- Goods must read as packets, bottles, jars, clothes or sweets from 5 m, never as plain blocks. Glass in front of goods is `clear`, not `gl`.
- Compare at the street camera's angle (51.8 degrees vertical) from the same spot; a wider view hides mistakes in size.
- Make sure the pictures are new: delete the old renders first and stop if the build failed.

## Street light at night
- Mumbai roads are very well lit, mostly by whitish LED light. Render every finished road at 21:00 from the driver's height as well as at 13:00.
- The whole road surface must be readable between two lamps, never black; faces of buildings, people, trees and vehicles must be lit too, and pale concrete must not burn out to flat white.
- Every pole seen in a picture is modelled; its light goes into `LAMPS`. Lanes and gallis are lit as well.

- Look for black blocks from several spots: a hole in a shape must never touch its outline (zero-size triangles give invalid shading, and the glow filter spreads it over the screen). Draw such shapes as one outline.

- Daylight must never look washed out: no gain after the film curve, warm sun against cooler sky shade, no surface brighter than real paint. Compare the brightness levels with the street pictures (lightcmp.py) at 13:00, 15:30 and 16:30, and the night average with the live version.

- People must stand on the ground: run feet.js page.html x,z at the new stretch; nobody may float, and the paving of a row must be laid as ground slabs so that they are found.
