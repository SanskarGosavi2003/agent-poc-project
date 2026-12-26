> STOPPED 2026-12-26: `see.py` shows Apple Maps pictures, whose terms rule out this use. Do not run it. The files here were written from those pictures and are to be redone from open sources; see `../../APPLE-SOURCES.md`.

# Matching a road so that someone who knows it recognises it
Goal: a person from Malad drives down the road and knows where they are without being told. Not every shop: the right corners, big boards, building colours and heights, temples, mosques, churches, gates, big trees, walls, stations, malls, showrooms.

Work from `malad/work/ref`: `../venv/bin/python see.py` prints the tool's help, the head of `../../src/match.py` prints the file format. Set `export ROAD="Road name"`.
1. `see.py road "Name"` lists the fronts in order. Mark what matters: corners, long fronts, listed names, tall buildings.
2. `see.py look tag b1 b2 b3 b4` (4 at most). Put the pictures of one call in one sheet and read that. About 15 to 20 views per km of street (both sides), at the places that matter; add a few points `x,z` where the list shows nothing but the road has something. No more than you need: the service is shared and slow on purpose. If it says STOP or THROTTLED, stop looking for good.
3. Write `../../src/match/<road>.json` straight from the pictures: colour and height of the building, shop kinds, boards at the metres the ruler shows, awnings, walls, gates, trees. Buildings missing on the map go in "n". Remove guessed walls/trees that are not there ("nowall", "clear").
   Height: count floors above the shops where you can see them (about 3.05 m each); otherwise leave h out.
4. `see.py cmp tag road.json b1 b2 ...` (up to 8 at a time), look, fix what differs most, once or twice at most. `see.py far tag x,z X,Z ...` shows the view a driver gets.
5. Next stretch. Write the file as you go (valid JSON at all times: write to a temporary file, then move it over).

Rules
- Boards carry only words you can read in the picture. If part is hidden, write only what is readable, or paint the board's colours with no words. Never invent or complete a name you cannot see.
- Never write: phone numbers, tax or licence numbers, doctors' or other private people's names, faces.
- Street views are reference only: they stay in `work/ref/see`; nothing from them is copied into the page or the repository.
- Do not run bld.sh, chk.sh or build.py, do not touch index.html, other people's match files, git, or anything outside `src/match/<your files>` and `work/ref/see`. Do not start other browsers or servers: see.py renders for you, two at a time over everybody. No installs or downloads.
- Buildings in a finished stretch are refused by match.py; leave them.
- Colours: take them from the sunlit wall and make them a little darker and greyer than they look; flat bright colours read as fake.
