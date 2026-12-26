# Carrying on from another computer
1. `python3 malad/src/local_setup.py` makes `malad/work/` with every script; needs python3 and node.
2. Change or add patch scripts (`up*.py`, run in order by `chk.sh`), never `index.html`. `bash malad/work/chk.sh` builds `malad/index.html` and checks the syntax. Copy changed scripts back to `malad/src/`.
3. Pictures: `bash malad/work/six.sh '[["v1",{"hour":15,"g":[camx,camy,camz,tx,ty,tz],"n":5}]]' '[["v4",...]]'` writes `malad/out/v.png` (needs playwright and Pillow). Metres, x east, z south, heights above local ground.
4. Coordinates: EPSG:32643 minus the centre of (72.8055..72.8785, 19.1675..19.2055); x = E - cx, z = cy - N.
5. Checks: `jam.js`, `bump.js`, `pil.js` (pillars against lanes), `bf.js`.

Now: every road is being rebuilt with the `street-match` skill (.claude/skills/street-match/SKILL.md); `streets.json` (made by `streets.py`) is the register of what is traced. up47 (Khandwala Lane, south part) was modelled from notes and must be redone the same way.

## Highway, traffic and riders (up48 to up52)
- `src/metro_line.json`: ground line of the east metro, measured from Apple overhead pictures (reference only, pictures are not kept here). `src/metroroads.py` rewrites roads.json from the version in commit 04369e0 so roads sit on their real side of the columns. It is not part of chk.sh.
- up48: line, columns, portal frames, stations and the ground below them. Seen: line, frames, station roofs. Estimated: single column spacing (about 27 m), planting, line north of z = -1640 (old rules there).
- up49: no animals placed by chance. Add one only where a picture shows it.
- up50: curves through junctions, lane choice, give way; walkers avoid the open underpass; water stops the car and walker. Check: move.js.
- up51: seated people from `src/people/ride.py` into riders.json (publish it with the page). up52: softer headlights. Pictures: ppl.js, nite.js.

## Collisions, two-wheelers, traced street (up53 to up55)
- up53: vehicles, parked vehicles, stalls and posts collide with mass and friction; struck traffic slides and then returns to its lane. `crash.js` tests it.
- up54: Pulsar, RX and Dio with separate turning wheels. `vehicles/conv2.js` with `veh2.cfg.json` converts, `pack2.py` packs, `view3.js` pictures them. Riders re-seated in `people/ride.py`.
- up55: Khandwala Lane east row, z -386 to -331, traced from square-on views. `lane_road.py` moved the lane to its real line and 9 m width. Seen: every front, board and roofline. Estimated: building depths, the hidden left end of the jeweller, small print. The store's first word cannot be read and is left as marks.
- up55 `rowKit(o,draw)`: every traced row is one call. Plain blocks are always there; the painted sheet and small parts are made within 230 m and freed beyond 420 m (`rowsNear`). Bodies use `body`, collision uses `walls`.
- up56: Khandwala Lane west side, z -310 to -362 (Priti gate, A.V.S. Mart, Sanghvi, Sunhearrt, Parag Tiles, Karan Textiles, clinic, mandal). Seen: ground and first floor, boards, gate. Estimated: floors above the first, depth, gap at the gate, blank south end.
- up57: Khandwala Lane east side, z -328 to -277 (accountants' row, Raj Bike Point, stair, Sarang passage, Fatimadevi school gate, sheet fence, concrete frame). Measured with `rectify.py` (angled view flattened onto the shop line) and `topcrop.py` (overhead crop with outlines). Estimated: building depth, back of the frame, the school drive.
- Row surfaces (`rowMat`): every `wall`, `shut`, `win` and fence marks the sheet with a surface number, and the shader lays the matching scanned Poly Haven surface over the paint, plus relief from the paint itself. New bulk materials: `conc`, `old`, `bark`, `pave`. Helpers: `limb`, `wire`, `litter`, `sack`, `shift`. `lane2.sh` renders the pairs.
- `host.py` builds `malad/site` (git-ignored) for a static host, with three.js included. Run it after every build.
- `move.js` compares consecutive frames only; `node move.js <page>` tests another build.

### up58, up59 (Priti Apartment, inside)
- up58: gate moved to its measured place (name pillar z -317.1..-319.5, double pillar -321.0..-324.1), watchman's cabin, corner window, dish, rag roof with crates and knotted sheet.
- up59: New Liberty Footwear front, stained block along the drive, compound wall and planting, banyan, palms, ashoka, drive, parked cars, wing on stilts, cream block. Rows not parallel to the lane use `U:1` (picture centre given in metres along the row).
- Estimated: floors above the pictures, back faces, the yard behind the wing, car models. Temporary road works in the pictures left out.
- gate.sh compares with the pictures, yard.sh looks from inside, ray.js x,z lists the ground layers under a point.
- up55: palm, banana, hanging roots; bush takes a height factor.

### up60, up61 (rest of the shop rows, z -300 to -223)
- up60 west: Evolve, consultancy, paper mart, matching centre, clinic, trees, tea stall; side lane; Hari Smruti, Kumar's Cafe, Ambika Grain Stores, credit society, Kalastu, glass centre.
- up61 east: Khandwala Arcade (Kirti S.K. to Cosmos Bank), flats above, both gates. Outline 20779 is pulled back behind the new front.
- sq.py flattens a square-on view to scale. cams.py solves camera spots and shop edges together from several views: use it whenever two views disagree.
- west.sh, east.sh compare with the pictures. allchk.sh runs every check in four groups.
- Not copied from boards: phone, tax and licence numbers. Not modelled: road works.

### up63 (north corner with Datta Mandir Road, z -386 to -405 east, -366 to -398 west)
- Corner front (faces the main road, south side): pink house, Ajanta Grill Works, two-storey corner house with the dosa stall. Lane side: stall, blue-framed shop, navy-board shop, yellow house. West: low shuttered building, pipe fence, bamboo, pole, tree, tarpaulin heap. Small roofs behind replace the big block 40008, of which a strip stays on the main road.
- The pictures n390, e388, e398 look SOUTH from the junction, not at the point that was asked for: find the direction from the road's vanishing line and which side the row is on before measuring.
- Estimated: roofs behind, widths of the lane-side shops, west building south of z -378, unreadable boards left as lines.
- corner.sh compares with the pictures. Check run: 2 of 40 posts passed through, at (1145,-196) and (1225,-222), not in the new work; vehicle overlaps 11 in 4,228 (was 2 in 3,624), counted around (1300,-160).
- Daftary Road end of the lane: pictures k200, k192, k184 (Bata, Anupam, Sweet Drip kiosk) look west along Daftary Road; that front is building 20822.

### up66, up67 (whole buildings and gallis of Khandwala Lane)
- up66: settlement east of the lane, z -408 to -300, 107 roofs traced from the overhead (list R). Gallis open at z -359 (beside the temple) and z -329 (concrete gate). solidBox adds a house to the collision grid without a building entry. Estimated: heights, doors, windows, inner paving.
- up67: `shell(a,b,up,{f:'fblr',...})` puts window grids, slabs, pipes, parapet, stair head and tanks on the sides and roof of a traced row. Use it for every row on later roads: a row is not done while its back is a blank box. Outline corners must run the same way round as the neighbours in buildings.json, or windows face inwards.
- outl.js + outl.py: page outlines over the overhead picture (best way to find wrong buildings). gridtop.py: metre grid. The overhead has 3.54 px per metre at most. Tall roofs lean about 2 m east and 3 to 4 m south in it. Flyover view is flat here: no 3D buildings, so heights come from street pictures only.
- Web search for the societies' photos gave nothing usable (2026-12-26).

### up69-up71 (Daftary Road, north side, x 1126-1210)
- up69 Agrawal Clinic building (J. I. Ethnic Wear, Milan Timber Mart, Suburban Diagnostics) and its two walled side lanes; also removes the random black kerb railings everywhere (nothing supported them). up70 1, Khandwala Shopping Centre (JPC Shroff Sons, Rahul Electronic, New Asia Oil Centre, bag shop, Laxmi Stores, Bleach, Abhyudaya Bank boards) and the lane to the back galli. up71 Ellora Shopping Centre (Bata to R. S. Fruit Supplier).
- `STKIT(A)` (from up71) holds shared street things: foot, tree, awn, carton, crate, can, tubs, stools, shelf(x0,x1,yLow,yHigh,...), tarp, bars, jaali. Use it on every later row. `shut` takes the colour first. A picture sheet is one canvas: do not `lay` a wall over an area that also carries a board.
- `road.py` fetches views to one side of a road; `who.js` names what is drawn at a screen point.
- Estimated: floors above the first, sides, backs, depths.
- USER 2026-12-26: every single piece on the map at Khandwala Lane's level or better, most important places first.

- `pairview.py` gives the camera square on to a front; earlier comparisons of this stretch were turned about 34 degrees. Checked square on: shops, boards, heights agree. Still weak: tree crowns too thin, shelf goods too blocky, first-floor windows of Khandwala Shopping Centre.
- NEXT, south side (views in work/ref/df s1090-s1205): Shailesh Niwas (Ratna Shaila Jewellers), Rupshri Sadi lane, Sethia Darshan (Prakash Eye Care, Rajshree and Ratnamani Jewellers, arch, gate), Centre Plaza (Rahul Electronic, Gravity Traders, Dr. Bihani's, Olineo, Sudarshan Jewellers, Oppo) on 5 to 6 steps; its front is not parallel to the north row.

### up68 (compounds)
- Priti Apartment's rear building (4 levels, brown bands, cream piers, sheet eaves) from a photo on NoBroker's page for the society; looked at only. `wall(kind,h,line)` builds a compound wall with plinth, coping, posts and collision and leaves gaps at roads and buildings; `gate`, `cabin`, `pump`, `bench`, `bin`. Lines marked (s) are seen in the overhead, (e) are estimated plot edges. Cabins, pump rooms, benches: places estimated.
- USER 2026-12-26: search building names online for pictures; build internal compounds and walls wherever they can be worked out.

### up65 (vehicle steering)
- Traffic near the viewer steers like a vehicle: the back axle rolls along the heading, the heading changes only with distance rolled, turning circle per type in TURN_R. Never set c.ry directly for a moving vehicle. Small bends close together count as one. Vehicles avoid dead ends and no longer turn round on the spot there. Roads are not changed.
- slip.js: pivot (turning circle under 1.5 m), dv1..dv4.5 (metres off the lane), ins (inside a building), s30 (moving more than 30 degrees off the heading). PAGE=file compares another build. Before: pivot 3481, s30 261, fastest turn 3.76 rad/s. After: 0, 0, 1.82.

- Known: centre of a vehicle inside a building outline 54 times in 127,384 readings (was 26 in 126,251): (1615,-300) as before, and corners cut by about 1 m at (1325,-5), (1132,115), (1355,-295).
- USER REQUEST 2026-12-26: finish whole buildings (shape, floors, sides, backs, roofs) and every small galli off Khandwala Lane, from overhead, other angles and public web photos, then the next road the same way.

### up64 (south mouth, Daftary Road front, building 20822)
- Three-storey block: two unnamed shops, Anupam, Bata, Alibhoy; sweet kiosk under tarpaulin; compound wall with leaning grille. mouth.sh compares with the pictures. West side of the block is not seen in any picture and is left plain.
- Estimated: east side beyond the first windows, back, sheds towards the reading room. The planted divider of Daftary Road seen in k184 is not built yet (next: Daftary Road).
- Lane leftovers: some sacks in up55 look like eggs, tree crowns thin, brick strip by the reading room.

### up62 (south end, z -246 to -183 west, -221 to -207 east)
- Rajdeep Society stalls and flats, the path to Hari Smruti with its open gate, hoarding with cement board, sacks and hand cart, reading room, tea stall, Sargam. Parked two-wheelers are placed by eye.
- Estimated: upper floors, the path beyond about 20 m, all behind the sheet stalls.
- PK.push must not pass its list on as separate arguments (stack overflow, page does not load). allchk.sh now stops first if the page does not load.
- south.sh compares with the pictures. fit.py shows where ground points in a picture land for each possible camera spot.
- Known fault: vehicles turn too sharply (up to 3.48 rad/s, 4 to 6 sudden jumps a run) on bends outside the lane, worst near (1320,-550). turnwhere.js lists the places. The number changes with how traffic is dealt out, so compare places, not only the maximum.
- Still open in the lane: z -207 to Daftary Road on the east, a strip of brick by the reading room, tree crowns too thin.

## up72: Daftary Road, south side x 1137-1218
Shailesh Niwas (Ratna Shaila, Manubhai, Jain Dugdhalay, dental boards, side on Subhash Lane), Rupshri lane, Sethia Darshan with both gateways, Centre Plaza on its six steps, planted divider with twin lamps. South fronts face north: left end = EAST.
- Sethia Darshan is a tower of about 63 m straight on the road (its walls lean +0.18 x, +0.30 z per metre of height in the overhead picture close_se.jpg; base = roof corner minus lean x height). Pool on the roof. Centre Plaza by the same measure is about 28 m. Use this lean to get heights of other buildings.
- DONE = strips where nothing generated may stand (grass, moved lamps). Add one strip [x0,z0,x1,z1,half width] for every finished road.
- Estimated: Sethia's upper front windows, Centre Plaza's curved east end and backs, first floor above about 7 m on Shailesh Niwas, Subhash Lane shop boards other than Jain Dugdhalay and the dental clinic.
## up73: daylight of the whole map
All knobs in LT (also window.__city.LT): sun nearly overhead and a little north (as in the pictures), sky, bounce, haze, exposure, ACES film curve, contrast, white balance, wide occlusion. Night and dusk keep their old look (everything fades with LT.day).
- lt.sh + lightcmp.js/.py: builds, renders views_df.txt under the settings in work/lv.json and compares brightness levels and colour with the street pictures. Pictures: levels 18 45 76 126 165 191 223, RGB 119 123 115; page after up73: 14 37 86 138 175 199 214, RGB 131 128 120. Do not judge light by eye alone.
- bld.sh builds and fails loudly; speed.js times frames of two page files (up73 costs under 3 percent).
- Leaves pass sunlight; plaster is scanned less strongly; use kind 'plain' for painted walls, 'conc' only for bare stained concrete.

## up74: lit shops, better goods, paved edges; Daftary Road north side x 1203-1266
- Night: every `rowKit` row lights itself. `lay` marks pieces deeper than 0.3 m and lower than 4.4 m as shop interiors (0.8), boards 0.4, the rest of the front 0.14; plain goods inside the shop line go to the `lit` material; interiors at least 1 m wide throw a warm patch on the ground (`glowM`). Glass (`win`) is lit at random. `dark:1` in the row options turns it all off (trees, compounds, houses without shops).
- `clear` is see-through glass for sweet cases and shop windows; `gl` stays opaque, so never put `gl` in front of a painted interior.
- STKIT: `shelf` paints runs of packets, bottles and jars with labels and shade; `strips` hangs sachets; `jewel` paints necks, chains and ring trays.
- `paved()`: map of finished roads made from DONE and Khandwala Lane; the ground there is worn concrete, not earth. Adding a DONE strip is enough.
- New stretch: Ellora gate, wall and lane trees; chawl row (building 21039) Amar Fashion to Jai Shree Ram Dugdhalay; low row (21058) vada pav counter to Rashmin. Fronts, boards, wall and trees seen in street views; roofs behind the ridge, backs and the lane side past the first metres are estimated. Phone numbers and tax numbers on boards left out.
- A sheet is 1024 px high: at K px per metre nothing above 1024/K metres can be painted (K 200: 5.1 m, K 148: 6.9 m).
- Compare with view angle 51.8 (vertical), which is the street camera's; 80 is far too wide.
- Next: north side from x 1270 (new grey glass building behind black granite posts, building 21080, its drive and steps), then the south side x 1222-1270 at Shivaji Chowk, then on to x 1610; west of x 1126 after that.
- Checks on up74: same as up73 except traffic overlaps 3 (was 0): brief brushes at the junctions near (1412,-213), (1418,-240) and (1188,-266), away from this stretch; the test is seeded, and the new rows shift the random traffic. To fix: vehicles giving way where lanes cross. Frame time unchanged (42/45/48 ms).

## up75: street lighting
- User's note: Mumbai roads are very well lit at night, mostly whitish light. All lamps are now white LED.
- `LAMPS` rows `[x, footY, z, poleX, poleZ, strength, raised]`; two 3093x1645 maps (2.5 m a pixel: strength, foot height, mean direction) are read by every lit material through THREE.ShaderChunk (`lampAt`), so ground, walls, trees, people and vehicles are all lit. `LT.lamp` is the overall strength. No light is blocked by buildings (estimate).
- After the old lamp loop a second pass walks every road and lane and adds a lamp wherever the nearest one of enough strength is more than 17-18 m away. Lamp positions are estimated, not seen in pictures. Inside finished strips (DONE, Khandwala Lane) only light is added, no pole: model the real poles by hand.
- Dark asphalt gets a small sheen under lamps. Stars almost off, dim grey city glow.
- `__city.LAMPS` for tests; `lampq.js` lists lamps near a spot.
- Poles stand only more than 6 m from a road's ends and beside lanes wider than 3.6 m, 8 m clear of junctions and sharp bends and 1.3 m clear of any other lane (otherwise light only): the jam test stays at 1/3/5.

## up76: Shivaji Chowk, south side of Daftary Road x 1225-1286
- Kalpana Hospital building (21086) with Roopali Jewellers, Arihant Hardware, Neelkamal Aluminium, Rajguru Telecom, Lovely Kids Wear, Lucky Medical, Krishna Super Sale; upper floors, sides, back (back, east side and floors above the first are estimated). Kerb row: banyan, leaning tree, bus stop. Chowk row: memorial, flags, planter with gilded figures, trees, tin kiosk. Map building 47768 removed: street view shows the planter there, no house.
- A painted piece on a side wall: `lay(...,-60)` then move `T[T.length-1][0]` (see `side` in up76). Two things painted at the same u and height must be in separate rows (one canvas per row).
- Still to do here: gate and lane east of Roopali with Fone Shop (x 1288-1300), shed beside Roopali, Centre Plaza's curved east end, auto stand and shops on the east side of Shivaji Road (Eagle), black glass building on the north (21080), pedestrians crossing the plinth.

## up77: new glass building on the north side (21080), x 1268-1306
- Front row a (1273.5,-231.6), u along the shops, w towards the road: floor 1.2 m, three pale steps, tiled terrace, four grey steps, cut corner, side street shutters. Drive row west of it, tree row along the side lane. Map block 21081 removed: the pictures show the steps there.
- Estimated: height (about 22 m, from the roof's shift overhead), windows above the second row, back, side street's low wall and the exact places of its trees.
- `K.tree` branches are lists of points `[[x,y,w],...]`, not single points. Painting outside u 0..4096/K is lost: paint on a free part and move `T[T.length-1][0]`.
- `isDone(x,z,3)` clears generated poles only within (width - 3) m of a DONE line, so give widths over 6.

- **up78** (Daftary Road south side x 1286-1318): gate and lane beside Roopali Jewellers (moved 7 m east of the map line, as in the pictures), lean-to shed, Fone Shop corner and its shop row to the passage of Shalini Electric. Map block 20410 cut back to x 1319+. Seen: fronts, boards, first floor, gate, lane to the garden, shed, kerb. Estimated: floors above the second, back, lane beyond the garden. Red board: only PLYWOOD is readable.
  A black rectangle on screen means invalid shading (zero-size triangle, e.g. a shape hole touching the outline) spread by the glow filter: redraw the shape as one outline.

- **Reported by the user, to do with the Western Express Highway:** poles stand in the middle of the road; check every pole and pillar there against the street pictures.

- **up79 (daylight)**: the user found days washed out. Causes measured: colourless day light, gains of 1.07-1.15 after the film curve that clipped to white, too bright surface colours, sun overhead at opening time. Now: sun warm / sky cooler, less haze, colours eased to at most ~65% reflectance (one shader chunk), contrast and saturation graded after the curve, opens at 15:48. Knobs in LT; compare with lc2.js (PG=/path/page.html picks another build) + lightcmp.py. Nights unchanged within 4%.

- **up80** (Daftary Road south side x 1318-1350): Shukla Provision, Saloni Creation, Brahmani Mobile, Anshika hardware, Ambika Jewellers, Mumbai Kids, Trishul Furniture, bag shop, Gupta Stores, Nilkamal/Trishul, Mahesh Bag Repairing, and the building behind. Seen: fronts, boards, order. Estimated: shop widths (fitted between the passage at 1317.7 and the eye clinic's gate at 1350), building height, sides, back. Next: gate lane of the eye clinic (x 1350-1354.5), Sadhana, Supreme, Hotspot, alley, Sadguru (pictures s1349, s1357, s1365). Light spots for this carriageway added at x 1319, 1336, 1353.
- speed2.js old.html new.html compares two builds in turns; single speed.js runs are not comparable when the Mac is busy.
- **Known, both versions:** near Shivaji Chowk about half of the vehicles stand still after 3 minutes (ovl.js), pairs overlap at (1416,-212), (1400,-152), (1376,-40), (1240,-216): vehicles do not give way at junctions. Page load takes about 30 s on the Mac (loadt.js shows where).
- **up81**: people stand on the real surface. Rows note the ground slabs they lay with F.B('conc'|'stone'|'pave', top near the ground) and the footpath builder notes its strips (SLAB grid, slabAt). Lay the ground of a new row with such slabs, and check with feet.js (gap between feet and surface; before: a third to three quarters of people off by more than 12 cm).
- **up82** (Daftary Road x 1350-1376, south): eye clinic's gate and lane, Hotspot / Supreme / Sadhana building, alley, Sadguru, Riddhi Pan, Shyam Opticals, flower seller. Road overrides use the number in roads.json (r.ix), not the place in the built list (near ones differ by one). Lane 9866 carries no vehicles (gate). Views: views_rd.txt. under.js x,z tells what lies under a point. Next: Parwati Niwas (Arbuda mobile, Ramdev mobile, passage with the tree, Ujjwal Collection, stall centre, flower sellers), x 1376-1400; pictures s1373, s1381.

up83: Daftary Road south side x 1376-1402 (Parwati Niwas to the corner of Poddar Road); people walk between planters and shops at x 1357-1378 (offset 4.65 toward the shops); lane 9866 people kept to +-.5.
jschk.sh upNN.py: syntax check of a patch's drawing code before a build. loads.js page.html: does the page start, and where is it busy if not. views_pn.txt: cameras for up83.
The Mac sleeps with the lid closed (caffeinate does not stop that): every render then times out. Check `ioreg -r -k AppleClamshellState -d 1` before blaming the page.
up84 (written, not yet in chk.sh): K.shops / K.floors build shop fronts and upper floors from short lists. Use it for every new stretch, about 100 m per publish.

## up84 to up88 and road matching
- up84, up85: exact rows on Daftary Road and their fixes. up86: whole-map fronts, `extra.json` (made by names.py: listed names, estimated walls and gates).
- up87: reads `match.json` (made by match.py from match/*.json, one file per road): heights, colours, shops, real boards, awnings, missing buildings, trees, walls, gates. Format in the head of match.py, method in match/README.md. The page does not start without match.json: publish it with index.html.
- up88: hand-made vehicles (rickshaw, taxi colours, jeep, vans, pickups, cargo three-wheeler, tempo, tanker, mixer, buses, Bullet, delivery scooters). To add one: `add(name, behaviour class, length, width, height, wheels, parts)` and a share in VK.
- see.py: lists a road's buildings, lays a metre ruler over street views, renders our page beside them. Run from work/ref. bld.sh copies src over work, so edit scripts in src.
- vlook.js: close-ups of vehicles in traffic, `node vlook.js out.png auto:.6 best:.4:6` (kind:angle:distance).


## All of Mumbai (started 26 Dec 2026) -> ../../mumbai
- The city is 27 squares the size of the Malad page (7732 x 4112 m). Malad is square 0,0; the first number counts east, the second north. Names: mumbai/src/names.json.
- Data once for the city: get_map.py (Overture), get_ground.py, get_sat.py, get_heights.py c,r (about 2 min a square). `plan.py` lists the squares with buildings, land and stations.
- `square.py c,r [first step]` runs the Malad preparation scripts for that square (paths, centre and Malad-only rules swapped, see FIX) -> mumbai/work/sq/c_r. About 2-3 min. `all.sh 2 c,r ...` runs several.
- `engine.py` turns malad/work/app.html (after bld.sh) into city.html: drops the Malad block, switches off every test for a place in Malad, makes metro and railway stations from the map, reads its data from s/c_r/. Run it after every change of the Malad page.
- up89 (both pages): driving off an edge opens the next square with the same car, speed and hour; other areas are in the search box. Needs squares.json (publish.py writes it).
- Look and check: shot.cjs out.png c_r[@hour] m0 m5 top x,z,heading ; cross.cjs c_r n|s|e|w drives over an edge.

### Where Mumbai stands (26 Dec, 13:25) and next steps
- NOT published: city pages, up89 (edge crossing), Malad matched roads (match.json). The live page is still 1798268445-2c21. Malad's full checks have not run on the current build.
- all.sh batch 2 was still building; read work/log/*.log ("done in" = finished). 0,-5 and 0,-6 failed in batch 1 only because square.py was edited mid-run; batch 2 redoes them from `yard`. Don't edit square.py while all.sh runs.
- Then: publish.py (links, squares.json), cross.cjs 0_0 n (the first try reached city.html; it then failed because that square was being rebuilt, so the crossing is unproven), look at each square by day and @21.
- Underground lines (level < 0, Metro 3) are drawn as surface track: drop them from rails and rails2.
- Stations: square.py finish writes rst, plat, fob, stp, sbl from the map; engine.py draws platforms, bridges and stairs from them (seen at Borivali only). To add, from pictures: ochre end boards with black Marathi/Hindi/English on two posts; white diamond with red ring and dark blue bar on pillars; gabled sheet roofs, some blue and white striped; steel lattice portals over all tracks. Trains and masts already exist.
- Landmark stations not started. CSMT (square 0,-7): the map name sits on the office block; the heritage building is the unnamed footprints near x -1077..-986, z -1553..-1435 (north pavilion, centre, south pavilion), front facing west to the road, brown-yellow stone, pointed arches, gables, central dome, corner spires. Churchgate: 8-floor office block near x -1890..-1837, z -867..-762, slatted sun screens, mural on one corner, long sheds to the north. Bandra (0,-4 near -374,-1895): long low building, red tile roofs, central arch and small tower with pyramid roof. Find buildings by place, not index: indexes change on rebuild.
- South Mumbai has black and yellow taxis; the street views there showed no autorickshaws.
- view.py c_r top|look name,x,z[,metres]: a few reference views, same queue and STOP rule as see.py.

## CSMT and its junction (lm/0_-7.js, up107)
- CSMT stood in mumbai/src/landmarks.js (built into the page by engine.py) and is now in lm/0_-7.js only. Churchgate and Bandra are still in landmarks.js: move them out the same way, with their box in engine.py's Q, or there will be two.
- Seen in photos: both fronts, court, clock bay, tower and dome, gate, forecourt railing, islands. Estimated: outer long sides (repeat the court side's bays), back.
- up107: bare kind 1 also drops guessed bus shelters, kind 3 also trees; ground kind 3 is asphalt (y -.06). SITE.gates and SITE.stops are in metres, SITE.walls and trees in tenths.
- A flat with exactly four corners is laid as a rectangle and shows only when its corners run the right way round; if it is missing, reverse them.
- Island outlines: box minus the lanes (class width/2 + .45 m), not read off a render.
- Looking without the Mac: the published site holds the packed squares, so city.html, s/<c_r>.json and lm/ from there with three 0.170.0 render in any headless Chromium (--use-angle=swiftshader), about 30 s a run.

## 26 Dec 2026, published from the Mac
- Live: CSMT, BMC, High Court, Rajabai Tower, viaducts, ramps, lamp posts, sky moods. All checks no worse than before; ramp.cjs on all 26 areas: walls across lanes 798 to 0, solid things on decks 2572 to 0, poles in lanes or decks 4142 to 0.
- tracks.py ended three through roads at the railway (Milan Subway, N S Mankikar Marg, Lokmanya Tilak Terminus Road). Roads of class 4 and up are no longer cut: they cross on the level as before. Open: Milan Subway should dip under the line.
- places100.py has FRONT: where a visitor arrives when a building's middle faces the wrong street. After changing it run maps.py, which writes the search list.
- The sea change (look.py) is live too: 48 to 50 fps by the Gateway, same as before.

## Publishing from GitHub (`.github/workflows/publish.yml`)
- Push to `main` publishes to mumbai3d.pages.dev; push to `claude/dazzling-goldberg-nsgcjz` publishes to test.mumbai3d.pages.dev. No computer of ours has to be on.
- `ci/build.sh site-data` builds everything on plain Linux. The packed areas (`mumbai/work/page/s`) come from the branch `site-data`: after `publish.py` changes an area, commit its file there, or the change is not published.
- `ramp.cjs` with TRAFFIC=1 checks all 27 areas, `ci/gate.py` compares with `ci/limits.json`. Not checked there: frame rate (no graphics card).
- `malad/index.html` must equal what its sources build, otherwise the run stops.
