#!/usr/bin/env python3
"""Bounded-concurrency Google Maps scrape over the outreach target list.

Scrapes a slice of outreach/targets.json (default first 6), max CONC at a time
(default 3 — NOT 54 headful Chromium at once; that freezes the box). Each scrape
is isolated (per-slug PROFILE_DIR) and VERIFIED: the resolved Maps listing name
must share a strong token with the target, else status=VERIFY_FAIL (quarantine,
don't mine). Writes data/<slug>/reviews.json + negatives.json and a batch manifest.

    python3 scrape_batch.py 0:6        # scrape targets[0:6]
    CONC=3 python3 scrape_batch.py 6:12
"""
import concurrent.futures
import json
import os
import subprocess
import sys
import urllib.parse as u

HERE = "/mnt/projects/dev/client-research"
SCRAPER = os.path.join(HERE, "scrapers/google_maps_reviews.mjs")
TARGETS = json.load(open("/mnt/projects/dev/quote-engine/outreach/targets.json"))["targets"]
CONC = int(os.environ.get("CONC", "3"))
GENERIC = {"auto", "cars", "car", "motor", "motors", "motorcars", "of", "the", "and",
           "dealership", "exotic", "exotics", "luxury", "imports"}


def scrape(t):
    slug = t["slug"]
    outdir = os.path.join(HERE, "data", slug)
    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, "reviews.json")
    env = dict(os.environ, SEARCH=t["maps_query"], OUT=out, SCROLLS="90",
               PROFILE_DIR=f"/tmp/gmaps-{slug}")
    if t.get("maps_url"):
        env["MAPS_URL"] = t["maps_url"]
    try:
        subprocess.run(["xvfb-run", "-a", "-s", "-screen 0 1300x1500x24", "node", SCRAPER],
                       env=env, cwd=HERE, timeout=420, capture_output=True, text=True)
    except subprocess.TimeoutExpired:
        return {**t, "status": "timeout"}
    if not os.path.exists(out):
        return {**t, "status": "no_output"}
    d = json.load(open(out))
    url = d.get("url", "")
    name = u.unquote(url.split("/place/")[1].split("/@")[0]).replace("+", " ") if "/place/" in url else "?"
    toks = [w.lower() for w in t["name"].replace(",", " ").split()
            if len(w) > 3 and w.lower() not in GENERIC]
    ok = any(tok in name.lower() for tok in toks)
    rs = d.get("reviews", [])
    negs = [r for r in rs if isinstance(r.get("rating"), int) and r["rating"] <= 3
            and (r.get("text") or "").strip()
            and not (("sorry to see" in r["text"].lower() and "star" in r["text"].lower())
                     or r["text"].lower().startswith("we are very sorry"))]
    if ok:
        json.dump({"source": "google_maps", "query": t["maps_query"], "url": url,
                   "name": name, "negativeCount": len(negs), "reviews": negs},
                  open(os.path.join(outdir, "negatives.json"), "w"), indent=2, ensure_ascii=False)
    else:
        # quarantine wrong landing
        os.replace(out, os.path.join(outdir, "_WRONG_reviews.json"))
    from collections import Counter
    dist = dict(sorted(Counter(r.get("rating") for r in rs).items(), key=lambda x: (x[0] is None, x[0])))
    return {**t, "status": "ok" if ok else "VERIFY_FAIL", "resolved": name,
            "total": len(rs), "neg": len(negs), "dist": dist}


def main():
    sel = sys.argv[1] if len(sys.argv) > 1 else "0:6"
    a, b = (int(x) for x in sel.split(":"))
    batch = TARGETS[a:b]
    print(f"scraping targets[{a}:{b}]  ({len(batch)} dealers, {CONC} concurrent)\n", flush=True)
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=CONC) as ex:
        for r in ex.map(scrape, batch):
            results.append(r)
            print(f"  {r['status']:12} {r['slug']:30} -> {str(r.get('resolved'))[:40]:40} "
                  f"neg={r.get('neg')} total={r.get('total')}", flush=True)
    man = os.path.join(HERE, "data", f"_batch_{a}_{b}.json")
    json.dump(results, open(man, "w"), indent=2)
    ok = sum(1 for r in results if r["status"] == "ok")
    print(f"\nDONE batch[{a}:{b}] — {ok}/{len(batch)} verified ok. manifest: {man}", flush=True)


if __name__ == "__main__":
    main()
