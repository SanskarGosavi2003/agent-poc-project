# Street survey: make the 3D buildings and road edges match real photos

Goal: for every building beside the road, record what the real one looks like, read off dated street photos. The map now uses generated guesses.

## Set up
1. `mkdir -p /tmp/mly && cp malad/src/mapillary/*.py /tmp/mly/ && cp malad/src/mapillary/data/pts_<TAG>.json /tmp/mly/ && cd /tmp/mly` (skip the fetch if this machine already holds the photos for the tag)
2. `python3 fetch_tag.py <TAG>` downloads photos and camera positions. The Mapillary key is added by the environment: never print it or ask for it. If it fails, run it again.
3. `python3 survey.py <TAG> 260` picks the photos that show the most buildings and marks each building's map number on them, in `sv_<TAG>/`. `index.json` lists, per photo, position, road number, and `[building, px0, px1, floors in the map now]`.

## Look at every picked photo yourself (4 at a time on a 2x2 sheet is fine if details stay readable)
Marks can be off by a few metres: check with the neighbours before trusting a mark. Leave a building out when cars, people or trees hide it. Never guess.

Write `survey_<TAG>.json`:
{"b": {"<building>": {"p": photo id, "sure": 1-3, "floors": n incl. ground, "type": T, "wall": "#rrggbb", "trim": "#rrggbb", "roof": "flat|sheet|tile", "age": "new|worn|old", "ground": "shops|shutters|parking|wall|plain", "note": short}},
 "e": [{"p": photo id, "road": road number, "side": "left|right" (as the camera sees it), "surface": "asphalt|concrete|paver", "tone": "grey|brown", "edge": "none|plain|yellowblack|broken", "footpath": "none|paver|tiles|concrete|dirt", "barrier": "none|railing|wall|tinblue|tingrey|tingreen|yellowbmc|fence|hedge", "divider": "none|concrete|yellowblack|hedge|railing", "note": short}]}
T: shops, shopsflats, flats, tower, office, glass, shed, hut, bungalow, school, hospital, temple, church, mosque, petrol, building_site (netting, cranes), empty (nothing stands there), other.
Colours: read them as the paint would look in neutral daylight, not in shade or at dusk.
If two photos disagree, use the newest.

## Rules
- Describe buildings and streets only. No people, no number plates, no private phone numbers.
- Do not change anything else in the repository. Do not open a pull request.

## Hand in
Put `survey_<TAG>.json` and `sv_<TAG>/index.json` (not the photos) in `malad/survey/<TAG>/`, commit on branch `claude/malad-survey-<TAG>`, push. Commit and push after each 60 photos so partial results can be used. Then send a short message to the session that started you: counts, and what you could not see.
