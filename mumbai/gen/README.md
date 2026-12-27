# Generators

The city in layers, each built by its own generator from the open map (Overture/OpenStreetMap) and judged by checks that share no geometry with it.

| File | What it does |
|---|---|
| `layers/use.py` | what a building really is (home, institution, office, shed, worship) and its mapped height |
| `layers/faith.py` | temples, mosques, churches, gurdwaras, Jain and Buddhist temples, fire temples, synagogues |
| `layers/works.py` | storage tanks, water towers, masts, helipads, statues, fountains |
| `layers/pumps.py` | petrol stations |
| `layers/sites.py` | building sites: frames going up, tower cranes |
| `layers/civic.py` | hospitals, schools, police and fire stations |
| `layers/harbour.py` | jetties on their mapped line; boats lying at them (how many is a guess, like parked cars) |
| `layers/shore.py` | takes away trees standing in the sea |
| `layers/courts.py` | tennis, badminton, basketball and other courts |
| `run.py` | runs what is out of date, twice each, keeps what the checks accept |
| `check.py` | the checks, and a self-test that plants faults and demands that each is found |
| `prove.py` | opens changed areas in a real browser; an area that fails goes back to its last good version |
| `fetch.py` | newest map release; refuses one that has lost data |

`.github/workflows/grow.yml` does all of it every night and after every change here. Results: branch `site-data`, folder `g`, with `STATUS.md` as the report.

A new layer: a file in `layers/` with `make(area)`, its name in `LAYERS` and `SRC` (run.py), its sizes in `SIZE` (check.py).

Heights: the packs keep the ground in decimetres and the page smooths it before drawing. `core.ground` and `check._smooth` each work that out by themselves; `prove.py` then measures every thing against the ground of the running page (`gnd` in `src/ramp.cjs`), so a mistake shared by both cannot hide.
