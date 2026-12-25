# Carrying on from another computer
1. `python3 malad/src/local_setup.py` makes `malad/work/` with every script; needs python3 and node.
2. Change or add patch scripts (`up*.py`, run in order by `chk.sh`), never `index.html`. `bash malad/work/chk.sh` builds `malad/index.html` and checks the syntax. Copy changed scripts back to `malad/src/`.
3. Pictures: `bash malad/work/six.sh '[["v1",{"hour":15,"g":[camx,camy,camz,tx,ty,tz],"n":5}]]' '[["v4",...]]'` writes `malad/out/v.png` (needs playwright and Pillow). Metres, x east, z south, heights above local ground.
4. Coordinates: EPSG:32643 minus the centre of (72.8055..72.8785, 19.1675..19.2055); x = E - cx, z = cy - N.
5. Checks: `jam.js`, `bump.js`, `pil.js` (pillars against lanes), `bf.js`.

Now: up47 is Khandwala Lane (south 160 m from street views; the last 90 m still to look at). Next: Highway pillars, decks and metro line from street views, replacing the rules in up46.
