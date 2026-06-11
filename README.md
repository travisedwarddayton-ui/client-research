# client-research

Customer / prospect research toolkit: scrape public customer reviews, mine them
for service gaps, and persist structured findings in **FalkorDB** for querying
across clients.

## Layout

```
scrapers/google_maps_reviews.mjs   Playwright scraper for Google Maps reviews
data/<client>/                     Raw scraped reviews (reviews.json, negatives.json)
analysis/findings_<client>.md      Human-readable gap analysis
falkor/ingest_findings.py          Loads findings + evidence into FalkorDB
falkor/schema.md                   Graph model
```

## Review scraper

Real Chrome under Xvfb defeats Google Maps' signed-out "limited view" (which
strips the Reviews tab). Sorting by *Lowest rating* surfaces the complaint tail.

```bash
npm install
npx playwright install chromium
sudo apt-get install -y xvfb          # one-time

SEARCH="Turó Park Dental & Medical Center Barcelona" \
OUT="data/turopark/reviews.json" \
SCROLLS=80 \
  xvfb-run -a -s "-screen 0 1300x1500x24" node scrapers/google_maps_reviews.mjs
```

Output JSON: `{ source, query, url, scrapedAt, overall, totalExtracted, reviews[] }`
where each review is `{ author, rating, date, text }`.

## FalkorDB findings store

FalkorDB runs natively on `localhost:6379` (graph module). Findings live in the
`client_research` graph.

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r falkor/requirements.txt
python falkor/ingest_findings.py
```

Example queries (redis-cli / any RESP client):

```cypher
// Top customer-service gaps for a client, by frequency
GRAPH.QUERY client_research
"MATCH (c:Client {slug:'turopark'})-[:HAS_GAP]->(g:Gap {category:'customer_service'})
 RETURN g.rank, g.name, g.frequency, g.severity ORDER BY g.rank"

// Evidence quotes for a gap
GRAPH.QUERY client_research
"MATCH (g:Gap {slug:'billing_refunds'})-[:EVIDENCED_BY]->(q:Quote)
 RETURN q.author, q.rating, q.text"
```

## Clients researched
- **turopark** — Turó Park Clinics (turoparkclinics.com), Barcelona private healthcare. 516 Google reviews, 4.4★. See `analysis/findings_turopark.md`.
