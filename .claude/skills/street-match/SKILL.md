---
name: street-match
description: Rebuild a stretch of a real street in the Malad 3D page so it matches street-level pictures, front by front. Use for any building, shop row, lane, junction or landmark in malad/, and before calling any such place finished.
---

# Street match

Never model from written notes. Trace from the picture, render from the same spot, compare, correct.

## Rules
- Do not use Apple Maps (street views, overhead or 3D pictures) or Google Street View, not even as reference: Apple's terms rule out derivative works and reuse of its content. Use Mapillary (CC BY-SA, with credit), openly licensed photos, OpenStreetMap, Overture and Sentinel-2. `see.py`, `face.py`, `along.py` and `view.py` open Apple pictures: do not run them. Every texture is painted by code.
- Write only words that can be read in a picture. An unreadable board gets marks, not a guessed name.
- Nothing is added because it is "typical". If no picture shows it, leave it out or list it as estimated.
- Leave out people's faces, phone numbers and tax or registration numbers.

## Steps (30 to 60 m of one side of a street at a time)
1. **From above.** `ref/mk <dir> top lat,lon,130,name`, overlay road lines and building outlines (see `src/lane_road.py` for a result). Correct the road's line and width in roads.json first: a wrong road spoils every front.
2. **Square-on views.** `along.py` (every 9 m along a road) or `face.py` (named points), run from `malad/work/ref`. Views that come out oblique are for order and names, not for measuring.
3. **Scale.** At the shop line a 1200 px view is about 15 m wide, 80 px per metre. Check it: the same wall seen in two neighbouring views must land within 0.3 m. If not, fit that view's own scale (up55's entry `t`).
4. **Trace.** Copy the structure of `src/up55.py`: one frame per row, one entry per picture (`[target z, floor pixel, scale]`), every part given in picture pixels. Flat things are painted on one elevation sheet and shown by `lay`/`box` at their real depth; grilles, roofs, balconies, awnings, tanks and pipes are geometry.
5. **Clear** the generated stand-ins there: footprints, listed boards, trees, stalls, parked vehicles, pavement.
6. **Compare.** `facecmp.js` from the same spots, then `facecmp.py`. Look at the pairs. List what differs in outline, height, colour, wear, words, and small things; fix the largest; repeat until no large difference is left.
7. **Check** driving and load (`jam.js`, `bump.js`, `pil.js`, `move.js`, `crash.js`), then show the user the pair and say what is estimated.

## Common faults
Colours too strong (pull saturation down about a third), walls too clean, tiles too large, layers on the sheet overwriting each other, new floor hidden under the generated pavement, traffic parked in the new fronts.
