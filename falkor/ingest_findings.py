#!/usr/bin/env python3
"""Ingest customer-research findings into the FalkorDB `client_research` graph.

Idempotent: MERGEs the Client on its slug and rebuilds that client's Gaps,
Quotes and raw Reviews each run, so re-ingesting converges instead of
duplicating. FalkorDB runs natively on localhost:6379 (graph module).
"""
import json
import os
from pathlib import Path

from falkordb import FalkorDB

GRAPH = os.environ.get("CR_GRAPH", "client_research")
HOST = os.environ.get("CR_HOST", "127.0.0.1")
PORT = int(os.environ.get("CR_PORT", "6379"))
ROOT = Path(__file__).resolve().parent.parent

CLIENT = {
    "slug": "turopark",
    "name": "Turó Park Clinics",
    "domain": "turoparkclinics.com",
    "sector": "private healthcare (medical + dental + aesthetic)",
    "location": "Barcelona, Spain",
    "rating": 4.4,
    "review_count": 516,
}

SOURCE = {
    "slug": "turopark_gmaps",
    "name": "Google Maps",
    "kind": "google_maps",
    "url": "https://www.google.com/maps/place/Tur%C3%B3+Park+Dental+Clinic",
    "scraped_at": "2026-06-11",
}

# rank, slug, name, frequency, total_analyzed, severity, category, summary, [evidence quotes]
GAPS = [
    dict(rank=1, slug="billing_refunds", name="Billing & refunds never processed",
         frequency=10, total_analyzed=72, severity="critical", category="customer_service",
         summary="Double-charges and charges for cancelled appointments, then weeks/months of stonewalling; patients escalate to chargebacks/PayPal disputes.",
         quotes=[
             ("Halina Pelc", 1, "It's been 2 weeks since cancellation… they keep giving me payment dates but… still need my details!!! I am left without 170 eur."),
             ("Justine Lin", 1, "Charged twice for ONE test… they start to ignore my emails. They finally refunded me after I opened a dispute on PayPal."),
             ("Zsuzsa L", 1, "Waited months for a refund… In the end I received 65% of the amount without an explanation."),
         ]),
    dict(rank=2, slug="price_opacity", name="Price opacity & surprise fees",
         frequency=22, total_analyzed=72, severity="high", category="customer_service",
         summary="No quote upfront; fragmented per-stage billing; surprise emergency/extra fees sprung after the fact.",
         quotes=[
             ("Jeffrey Ness2021", 1, "They refuse to give you insight in their prices (which they are by law obligated to provide)."),
             ("Laura J", 2, "€125 for an emergency appointment then a further €75 just for an X-ray so it overall cost €200 for a 15 minute consultation and X-ray."),
             ("Michael Trevena", 3, "Charge was €310.00 which I had not expected and reluctantly had to pay."),
         ]),
    dict(rank=3, slug="wait_times", name="Long waits despite booked appointment (no apology / overbooking)",
         frequency=21, total_analyzed=72, severity="high", category="customer_service",
         summary="30–60 min waits on booked, paid appointments, with no apology; same slot booked to multiple patients.",
         quotes=[
             ("Vita Mir", 1, "Every time I come there… I have to wait at least 30 mins!!! and I never heard an apology."),
             ("Michael Maximilian Mueller", 1, "They booked the same time with 3 people… and them not telling me anything."),
         ]),
    dict(rank=4, slug="covid_bait_switch", name="COVID-test bait-and-switch (legacy 2020–21)",
         frequency=19, total_analyzed=72, severity="medium", category="customer_service",
         summary="Sold a reserved online time slot, then sent patients to a partner lab to queue in the street; often cheaper booked direct. Pandemic-era cluster, likely not current but still drags the rating.",
         quotes=[
             ("Ornella Rodriguez", 1, "They sell you a covid test with a timeslot online, but then it turns out that there is no timeslot reserved for you and you have to queue in the street at a laboratory."),
         ]),
    dict(rank=5, slug="booking_payment_tech", name="Broken booking/payment tech",
         frequency=15, total_analyzed=72, severity="high", category="customer_service",
         summary="Website not working in English, payment flow double-charges, dropped Amex acceptance.",
         quotes=[
             ("Noah S.", 1, "They suddenly stopped to accept Amex card as payment… an 'international' private clinic decide not to? Just absurd."),
             ("Nomad Crew", 1, "The website does not work in English properly so I can't book an appointment there either."),
         ]),
    dict(rank=6, slug="cancellations_no_notice", name="Appointments cancelled / lost with no notification",
         frequency=10, total_analyzed=72, severity="high", category="customer_service",
         summary="Bookings lost or cancelled without telling the patient; no compensation for travel/hotel costs incurred.",
         quotes=[
             ("Cees", 1, "They lost our appointment, and even though we brought printed proof of the emails with their confirmation, they did not help us."),
             ("alicia demers", 2, "The clinic did not contact me to let me know my appointment was cancelled."),
         ]),
    dict(rank=7, slug="dead_comms", name="Dead comms — WhatsApp/email/phone unanswered",
         frequency=9, total_analyzed=72, severity="critical", category="customer_service",
         summary="Messages visibly read but not answered across WhatsApp, email and phone — especially when something needs fixing.",
         quotes=[
             ("kay nog", 1, "Terrible customer service through WhatsApp… they would see the messages each time and not reply."),
             ("Charles Bou Samra", 1, "They don't reply to your emails even though they read them."),
         ]),
    dict(rank=8, slug="reception_rudeness", name="Rude / dismissive reception",
         frequency=9, total_analyzed=72, severity="medium", category="customer_service",
         summary="Front-desk friction (clinical staff are exempted in reviews); dismissiveness, unfriendliness, one report of racial bias.",
         quotes=[
             ("C PM", 1, "Very rude receptionist. Spoke to me and other customers like we were dogs."),
             ("Manny R.", 1, "They were initially dismissive, and it was only when I burst into tears on the phone that they took my call seriously."),
         ]),
    dict(rank=9, slug="weak_followup", name="Weak clinical follow-up / results handling",
         frequency=6, total_analyzed=72, severity="high", category="customer_service",
         summary="Promised results callbacks never happen; result timelines slip badly.",
         quotes=[
             ("Manny R.", 1, "I was told they would call me back if anything was important. They never called… It turns out I was pregnant."),
         ]),
    dict(rank=10, slug="clinical_rework", name="Clinical rework — 'young/inexperienced' dentists",
         frequency=14, total_analyzed=72, severity="high", category="clinical_quality",
         summary="Secondary (quality, not service): redone root canals, missed decay/abscess, orthodontics that worsened; recurring 'doctors are very young' refrain that contradicts the premium positioning.",
         quotes=[
             ("Julia Reichelt", 1, "The dentist did a sloppy job and I ended up spending nearly 1500€ on a single tooth which is still not cured."),
             ("alexandra balota", 1, "The doctors are very young so they don't have much experience and have not seen many cases."),
         ]),
]


def q(graph, query, params=None):
    return graph.query(query, params or {})


def main():
    db = FalkorDB(host=HOST, port=PORT)
    g = db.select_graph(GRAPH)

    # Client + Source
    q(g, """
        MERGE (c:Client {slug:$slug})
        SET c.name=$name, c.domain=$domain, c.sector=$sector,
            c.location=$location, c.rating=$rating, c.review_count=$review_count
    """, CLIENT)
    q(g, """
        MATCH (c:Client {slug:$cslug})
        MERGE (s:Source {slug:$slug})
        SET s.name=$name, s.kind=$kind, s.url=$url, s.scraped_at=$scraped_at
        MERGE (c)-[:HAS_SOURCE]->(s)
    """, {**SOURCE, "cslug": CLIENT["slug"]})

    # Rebuild this client's gaps (idempotent: drop old, recreate)
    q(g, """
        MATCH (c:Client {slug:$slug})-[:HAS_GAP]->(g:Gap)
        OPTIONAL MATCH (g)-[:EVIDENCED_BY]->(qt:Quote)
        DETACH DELETE g, qt
    """, {"slug": CLIENT["slug"]})

    for gap in GAPS:
        q(g, """
            MATCH (c:Client {slug:$cslug})
            CREATE (g:Gap {slug:$slug, name:$name, rank:$rank, frequency:$frequency,
                           total_analyzed:$total_analyzed, severity:$severity,
                           category:$category, summary:$summary})
            CREATE (c)-[:HAS_GAP]->(g)
        """, {**{k: gap[k] for k in
                 ("slug", "name", "rank", "frequency", "total_analyzed",
                  "severity", "category", "summary")},
              "cslug": CLIENT["slug"]})
        for author, rating, text in gap["quotes"]:
            q(g, """
                MATCH (g:Gap {slug:$gslug})
                CREATE (qt:Quote {author:$author, rating:$rating, text:$text})
                CREATE (g)-[:EVIDENCED_BY]->(qt)
            """, {"gslug": gap["slug"], "author": author, "rating": rating, "text": text})

    # Raw negative-review corpus (replace this client's Reviews)
    q(g, """
        MATCH (c:Client {slug:$slug})-[:HAS_REVIEW]->(r:Review)
        DETACH DELETE r
    """, {"slug": CLIENT["slug"]})

    neg_path = ROOT / "data" / "turopark" / "negatives.json"
    reviews = json.loads(neg_path.read_text())
    for r in reviews:
        if not r.get("text"):
            continue
        q(g, """
            MATCH (c:Client {slug:$cslug}), (s:Source {slug:$sslug})
            CREATE (r:Review {author:$author, rating:$rating, date:$date, text:$text})
            CREATE (c)-[:HAS_REVIEW]->(r)
            CREATE (s)-[:HAS_REVIEW]->(r)
        """, {"cslug": CLIENT["slug"], "sslug": SOURCE["slug"],
              "author": r.get("author"), "rating": r.get("rating"),
              "date": r.get("date"), "text": r.get("text")})

    # Report
    res = q(g, """
        MATCH (c:Client {slug:$slug})-[:HAS_GAP]->(g:Gap)
        RETURN g.category AS cat, count(g) AS n
    """, {"slug": CLIENT["slug"]})
    n_rev = q(g, """
        MATCH (c:Client {slug:$slug})-[:HAS_REVIEW]->(r:Review) RETURN count(r)
    """, {"slug": CLIENT["slug"]}).result_set[0][0]
    print(f"Ingested into graph '{GRAPH}':")
    for row in res.result_set:
        print(f"  gaps[{row[0]}] = {row[1]}")
    print(f"  reviews stored = {n_rev}")


if __name__ == "__main__":
    main()
