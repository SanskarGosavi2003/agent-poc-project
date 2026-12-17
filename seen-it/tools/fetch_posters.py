#!/usr/bin/env python3
"""Fetch film posters from Wikipedia and write one JSON document per film,
ready to upload to the Seen it app's database as posters/<film id>.

Usage:
  fetch_posters.py films.json OUT_DIR
films.json: [{"id": "...", "t": "Title", "y": 1999}, ...]
Writes OUT_DIR/<id>.json = {"img": "data:image/jpeg;base64,...", "page": url, "src": "Wikipedia"}
and OUT_DIR/_missing.json listing films with no poster found.
Films that already have OUT_DIR/<id>.json are skipped, so it can be re-run.
"""
import base64, io, json, os, re, sys, time, urllib.parse, urllib.request
from PIL import Image

UA = "SeenItPosterFetcher/1.0 (single-user hobby script; low volume)"
API = "https://en.wikipedia.org"


def get(url, raw=False, tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=20) as r:
                data = r.read()
                return data if raw else json.loads(data)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if e.code == 429 or e.code >= 500:
                time.sleep(3 * (i + 1))
                continue
            return None
        except Exception:
            time.sleep(2 * (i + 1))
    return None


def is_match(s, year):
    if not s or s.get("type") != "standard" or not s.get("thumbnail"):
        return False
    desc = (s.get("description") or "").lower()
    title = s.get("title", "")
    text = desc + " " + (s.get("extract") or "")[:300].lower()
    if "film" not in text and "movie" not in text:
        return False
    years = {str(year), str(year - 1), str(year + 1)}
    return any(y in desc or y in title or y in text for y in years)


def summary(title):
    return get(f"{API}/api/rest_v1/page/summary/" + urllib.parse.quote(title.replace(" ", "_"), safe=""))


def search(t, y):
    q = urllib.parse.urlencode({"action": "query", "format": "json", "list": "search",
                                "srsearch": f"{t} {y} film", "srlimit": 3})
    r = get(f"{API}/w/api.php?{q}")
    return [h["title"] for h in (r or {}).get("query", {}).get("search", [])]


def find(t, y):
    for cand in (f"{t} ({y} film)", f"{t} (film)", t):
        s = summary(cand)
        time.sleep(0.25)
        if is_match(s, y):
            return s
    for cand in search(t, y):
        s = summary(cand)
        time.sleep(0.25)
        if is_match(s, y):
            return s
    return None


def shrink(data):
    im = Image.open(io.BytesIO(data)).convert("RGB")
    w = 220
    if im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=72, optimize=True, progressive=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def main():
    films = json.load(open(sys.argv[1]))
    out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    missing = []
    for i, f in enumerate(films):
        path = os.path.join(out, f["id"] + ".json")
        if os.path.exists(path):
            continue
        s = find(f["t"], int(f.get("y") or 0))
        if not s:
            missing.append(f)
            print(f"[{i+1}/{len(films)}] MISS {f['t']} ({f.get('y')})", flush=True)
            continue
        img = get(s["thumbnail"]["source"].split("?")[0], raw=True)
        if not img:
            missing.append(f)
            continue
        doc = {"img": shrink(img), "page": s.get("content_urls", {}).get("desktop", {}).get("page", ""), "src": "Wikipedia"}
        json.dump(doc, open(path, "w"))
        print(f"[{i+1}/{len(films)}] ok {f['t']} -> {s['title']}", flush=True)
        time.sleep(0.25)
    json.dump(missing, open(os.path.join(out, "_missing.json"), "w"), indent=1)
    print("missing:", len(missing))


if __name__ == "__main__":
    main()
