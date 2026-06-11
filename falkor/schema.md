# FalkorDB graph: `client_research`

Customer-research findings store. One graph, many clients.

## Nodes
- **(:Client)** `{slug, name, domain, sector, location, rating, review_count}`
- **(:Source)** `{slug, name, kind, url, scraped_at}` — e.g. Google Maps
- **(:Gap)** `{slug, name, rank, frequency, total_analyzed, severity, category, summary}`
  - `category` ∈ {customer_service, clinical_quality, …}
- **(:Quote)** `{text, author, rating, date}` — verbatim review evidence
- **(:Review)** `{author, rating, date, text}` — raw scraped review (full negative corpus)

## Relationships
- `(:Client)-[:HAS_SOURCE]->(:Source)`
- `(:Client)-[:HAS_GAP]->(:Gap)`
- `(:Gap)-[:EVIDENCED_BY]->(:Quote)`
- `(:Source)-[:HAS_REVIEW]->(:Review)`
- `(:Client)-[:HAS_REVIEW]->(:Review)`

## Conventions
- `slug` is the stable key for Client / Source / Gap (MERGE on it; ingest is idempotent).
- Re-running `ingest_findings.py` MERGEs the client and replaces its Gaps/Quotes,
  so the graph converges rather than duplicating.
