# Reading real shop boards for one part of Malad

Tag = the part you were given (`wa`, `wb` or `ea`). Work in a scratch folder outside the repo; only the results are committed.

1. Set up: `W=<scratch>/w; mkdir -p $W/mly $W/lst; cp malad/src/mapillary/*.py $W/mly/; cp malad/src/mapillary/ll.py $W/lst/; cp malad/src/mapillary/data/pts_<tag>.json $W/mly/; cd $W/mly; mkdir -p im cl ocr2 bd`. If the repo is not at `/home/user/agent-poc-project`, fix the path in `cam.py`, `bxr.py`.
   `pip install numpy shapely pyproj opencv-python-headless pillow onnxruntime rapidocr-onnxruntime==1.2.3`. The version of rapidocr matters: `text_detector(img)[0]` must return boxes. Check on one photo with a visible shop sign before running all.
2. `python3 fetch_tag.py <tag>` (background). It saves photos in `im/` and 3D reconstructions in `cl/`.
3. `det.py <tag> k 4` for k = 0..3 together, each pinned: `OMP_NUM_THREADS=1 taskset -c $k` (background, about 2 photos a second in all; it resumes if stopped).
4. `bxr.py <tag> 0 2` and `bxr.py <tag> 1 2`, then `pick.py <tag>`: makes `cand_<tag>.json` and review sheets `rv_<tag>_N.png`.
5. Look at every sheet. Write `sel_<tag>.txt`: a line `sheet N <width in px at which you saw it>`, then one line per board, `id x0 y0 x1 y1`, in the pixels of the sheet as you saw it. Crop tight to the board's edges. One id may give several boards.
   Keep: shop, office, clinic, school, bank, temple and society name boards that sit on a building and can be read.
   Leave out: number plates and signs on vehicles; people's faces or whole people; phone-number-only posters; political banners; mirrored, blurred or cut-off boards; trees, sky; duplicates (keep the best).
6. `python3 okset.py <tag>` writes `ok_<tag>.json`; fix whatever it prints as `check`. Make a contact sheet of the final crops and look at it.
7. Commit to your own branch, under `malad/boards_in/<tag>/`: `cand_<tag>.json`, `ok_<tag>.json`, `sel_<tag>.txt`, `meta_<tag>.json` cut down to the photos used (id and creator are enough), and `bd/` with only the images the ok boards use. Nothing else: no full photos.

Photos are by Mapillary contributors, CC BY-SA 4.0. The key is added to requests by the environment: never print it or ask for it.
