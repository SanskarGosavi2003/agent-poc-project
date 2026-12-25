# Malad checks

The Western Express Highway is the worst area: metro piers, the metro track itself, planted beds and flyover walls all sit in its lanes. Elsewhere the main fault is shops sunk below the pavement.

- Checked version: commit 755b520. Two later commits on the working branch (shutters and parking near trees, shop boards) were not checked.
- `defects.json` has 1729 entries, worst first. Coordinates are metres, x east, z south. Severity 3 is worst.
- Entries from pictures give an estimated position, usually within about 10 m. The rest are measured.

## Ten most visible problems

1. **Metro runs through the Highway deck**, x 1719 to 1739, z -460 to -114. The track is up to 2.4 m below the flyover surface, so trains drive through the lanes. Pictures 01, 02.
2. **Metro piers stand in the lanes.** 99 pier centres are inside a road edge, 77 of them more than 1 m inside the Highway, a main or a secondary road. Worst on the Highway at z 280 to 560, -1800 to -1370 and 1090 to 1640, and on Link Road near (-843, -1420). Cars mostly drive straight through them: only 65 of 470 piers push the car back, so the driving tests do not flag this. Pictures 03, 07.
3. **Planted beds lie across the Highway** where flyovers meet the ground: (1793, 1166), Aarey flyover (1773, 1841) and Mahindra flyover (2270, -1879). Pictures 04, 05, 06.
4. **Flyover walls cross the lanes** where ramps join: (1716, -317) and (1712, -467). Pictures 01, 08.
5. **Shops and ground floors are sunk below the pavement.** Pavements sit about 0.5 m above the ground that buildings stand on, and slopes make it worse. 402 buildings on the Highway, main and secondary roads are 1 m or more down at their worst wall. Picture 13.
6. **Steps at flyover joins**: 1.12 m at (1722, -328), 1.00 m at (1730, 614), and ten more of 0.3 m or over on big roads.
7. **Buildings come up through raised roads**: Highway deck near (1713, 110), a main road at (1702, 480) and Goregaon Mulund Link Road at (357, 1419). Picture 09.
8. **Coastal Road ends in a building** at (-1244, -1085), about 25 m short of Marve Road, and is joined to nothing. Picture 10.
9. **Walls and paving in the carriageway**: a paved strip with loose kerbs near (-1203, -206), and the Link Road barrier across a side road at (-605, 1381). Pictures 11, 12.
10. **Buried cars and broken trees**: cars sunk into the pavement at Vishveshwar Nagar Road (1276, 1916) and (2942, 1088), branches through the car at (2292, 835), and torn sheets hanging from many street trees. Pictures 14, 15.

## Totals

| kind | sev 3 | sev 2 | sev 1 |
|---|---|---|---|
| pier-in-road | 77 | 22 | 0 |
| sunk-ground-floor | 67 | 537 | 370 |
| metro-through-road | 20 | 0 | 0 |
| step-in-road | 12 | 23 | 172 |
| building-through-road | 4 | 6 | 0 |
| planting-over-road | 4 | 0 | 0 |
| stuck-parked | 3 | 40 | 63 |
| wall-across-road | 3 | 1 | 0 |
| stuck-building | 2 | 103 | 73 |
| sunk-vehicle | 2 | 2 | 0 |
| stuck-compound | 2 | 0 | 8 |
| camera-inside-object | 1 | 1 | 0 |
| tree-through-car | 1 | 0 | 0 |
| road-does-not-join | 1 | 0 | 0 |
| pavement-in-road | 1 | 0 | 0 |
| stuck-loop | 0 | 17 | 5 |
| broken-junction | 0 | 10 | 2 |
| broken-tree | 0 | 9 | 0 |
| parked-inside-something | 0 | 8 | 0 |
| people-in-vehicle | 0 | 5 | 0 |
| grass-on-road | 0 | 4 | 8 |
| divider-odd-end | 0 | 4 | 1 |
| people-in-wall | 0 | 4 | 0 |
| people-hit-by-traffic | 0 | 4 | 0 |
| lamp-in-road | 0 | 3 | 0 |
| track-gap | 0 | 3 | 0 |
| metro-too-low | 0 | 3 | 0 |
| no-clear-line | 0 | 1 | 12 |
| floating-parts | 0 | 1 | 0 |
| blank-frontage | 0 | 1 | 0 |
| unfinished-road | 0 | 1 | 0 |
| bare-area | 0 | 0 | 1 |
| building-on-road | 0 | 0 | 1 |
| **total** | **200** | **813** | **716** |
## Driving tests

| test | edges driven | stops |
|---|---|---|
| clear road (dyn) | 17,228 of 17,228 | 184 |
| with parked vehicles (park) | 17,228 of 17,228 | 295 |
| lanes, short and cut-off pieces (extra run) | 3,101 of 3,403, the rest too short to drive | 14 |

- Cause, both main runs together: building 323, parked vehicle 107, circling without arriving 34, wall or fence 15.
- Class: 68 street, 101 service road, 14 secondary and 1 main in the clear run; 152, 124, 16 and 3 with parked vehicles. Neither run stopped on the Highway or a trunk road.
- Stops within a few metres of each other are merged in `defects.json`. Many are the test car cutting a corner and leaving the road; the notes say so, and those are rated 2 at most.
- Static sweep: 397 places where no line across the road is clear. All but 17 are at a dead end, against a building; dead ends are left out of the list.

## Other tests

- Bumps: 207 steps over 7 cm. Trunk roads are smooth; the worst are at Highway flyover joins, the most are on hill streets.
- People: nine people overlapped moving cars in 8 timed spots, at 4 of them.
- Crash driving, 4 runs: the car never ended up inside a building.
- Buildings on roads at ground level: one, on a lane at (-593, 832).

## Pictures

221 views were looked at: 114 on named roads, 30 random lanes, 53 at flyovers, junctions, stations and areas, and 24 close-ups. Goregaon station lies south of the map edge (z 2056), so it could not be checked. Repeated small faults such as grass on tarmac are listed where seen, not counted for the whole map.
