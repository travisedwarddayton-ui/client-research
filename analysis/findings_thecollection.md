# The Collection (Porsche, Coral Gables) — operational gap analysis

**Client:** The Collection — luxury automotive group, Coral Gables FL (Porsche, Audi,
Ferrari, Maserati, McLaren, Aston Martin, Jaguar, Land Rover). 200 Bird Rd.
**Source:** 508 Google reviews scraped 2026-06-18 (sorted lowest-first), the Porsche
service-center listing. Rating distribution: 1★ 85 · 2★ 9 · 3★ 19 · 4★ 35 · 5★ 360.
**Complaint tail mined:** ~100 reviews with substantive text at ≤3★ (owner-reply
artifacts removed).

## Thesis

Sales and the showroom keep their five stars — even angry reviewers say "the
dealership itself deserves five stars." Almost every complaint is **service-department
and front-office, not product**: owners can't reach anyone, cars sit for weeks with no
status, estimates balloon into four-figure surprise bills, and there's no loaner while
they wait. At Porsche price points each frustrated owner is a lost service annuity *and*
a lost next car — and they increasingly say so publicly and defect to Champion, West
Palm, or South Miami.

## Ranked gaps (by frequency in the complaint tail)

| # | Gap | ~Freq | Severity | Category |
|---|-----|-------|----------|----------|
| 1 | Unreachable — calls/emails unanswered for days/weeks; can't book service | 12+ | critical | reachability |
| 2 | Service-status opacity — owners must chase for every update; cars held weeks–months | 18+ | critical | status_tracking |
| 3 | Surprise / opaque pricing — quote-vs-final gaps, distrusted upsells | 12+ | high | estimate_transparency |
| 4 | No loaner / alternate transport during long service | 8+ | high | loaner_capacity |
| 5 | Appointment availability — month+ waits even for safety recalls/emergencies | 6+ | high | capacity_planning |
| 6 | Repeat visits — fixes don't hold, prior history not referenced | 7+ | high | first_time_fix |
| 7 | Online booking/website disconnect — web reservations don't reach service | 3+ | medium | integration |

## Evidence (verbatim, real reviewers)

**Unreachable**
- Nicholas (1★): "over a week without any response to my calls or emails… as a dealership specializing in high-end exotic cars, I expected better."
- Angel Alvarez (1★): "I called 4 times without an answer waiting 8 hours to pick my car up."
- Frank Ramas-Smith (1★): "Sent 3 emails and heard nothing. Just kept hearing automatic replies asking for my VIN which I sent 3 times."
- Sherrie Lee (1★): "calling and leaving messages for service advisors for 2 weeks with no one returning calls."

**Service-status opacity / cars held**
- Flora Fiorillo (1★): "Communication was minimal and I had to chase for everything… They kept the car for 32 days."
- Alexandra Haime-Salanic (3★): "No updates, no callbacks, radio silence until I finally lost it." (a 3-day job took 2 weeks)
- Daniel Mac-Crohon (1★): "over a month—and it's still not fixed… lack of communication and support."
- Mikkael Sekeres (1★): "I had to chase down the service representative during both of those weeks to get any information."

**Surprise / opaque pricing**
- Christina Chan (1★): "charged over $4,300 for a 'full service'… several of the services performed did not appear necessary."
- Pavel Chouprinov (1★): "Oil change… $845, over the phone was quoted five hundred something. Total rip off."
- BILLIONAIRES MIAMI (1★): "Service advisors are trained to scam you… They add lots of things you don't need."

**No loaner**
- Carlos Ramirez (1★): "Begging for a loaner that was never available for a warranty repair that took close to 3 weeks."
- Carlos Garcia (1★): "My car was there for nearly 2 months! No courtesy car."
- Austin Siegel (1★): "no longer giving out loaners when cars are brought in for service."

**Appointment availability**
- Patty Guerrera (1★): "I have an emergency and they don't have appointments for a month and a half. For a luxury brand this should be a no no."
- Kristen Munroe (1★): "a month to schedule an appointment… And it's life threatening."

**Repeat visits / fix doesn't hold**
- Jimmy Serrano (1★): "They do not thoroughly check the vehicle nor reference notes/repairs from previous visits."
- zeinab mojdekanlou (1★): "$1,900 for service, and just two days later my car showed a 'refill coolant' warning."

**Website/booking disconnect**
- John Bestille (1★): "Making a reservation on the website does not show up at the service area when you get there. Do not use that and call instead."

## Defection signal (why this is expensive)

Owners explicitly name where they go instead: Champion (Broward), Porsche West Palm,
South Miami, Porsche Ft Lauderdale, Collins. Several escalate to "Porsche corporate."
stephen dull (1★): "how else was I encouraged to write a review on Google?" — a public
review is the only escalation path owners have, which is precisely the reputation leak
a complaint-triage loop closes.

## Recommended engagement shape

- **Service reachability & inquiry capture** → gap #1 (the entry wound).
- **Proactive service-status tracking** + **transparent estimate/approval workflow** → gaps #2, #3 (the core trust loss).
- **Loaner/capacity management** + **reputation & complaint triage** + **service analytics / first-time-fix** → gaps #4–#6 (the full operational picture).
