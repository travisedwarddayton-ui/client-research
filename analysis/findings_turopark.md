# Turó Park Clinics — customer-service gap analysis

**Client:** Turó Park Dental & Medical Center (turoparkclinics.com / turoparkmedical.com)
**Sector:** Private, expat-focused medical + dental + aesthetic clinic, Barcelona
**Source:** Google Maps — **4.4★ across 516 reviews**
**Method:** Scraped 414 reviews sorted lowest-first, capturing the full negative tail
(73× 1★, 6× 2★, 4× 3★ = 83 critical; 78 with text, 72 after removing the clinic's
own reply posts). Frequencies below are across those **72 analyzed** complaints
(themes overlap; one review can hit several).

## Headline
The doctors and dentists are praised *even inside 1★ reviews*. Almost every
complaint is **operational / front-office, not clinical**. The recurring emotional
note is not "bad medicine" but *"they don't own their mistakes and they don't
answer"* — "all image, no substance."

## Gaps (ranked)

| # | Gap | Freq | Severity | Category |
|---|-----|------|----------|----------|
| 1 | Billing & refunds never processed (double-charges, cancellations) | 10/72 | critical | customer_service |
| 2 | Price opacity & surprise fees (no quote upfront, fragmented billing) | 22/72 | high | customer_service |
| 3 | Long waits despite booked appointment — and no apology / overbooking | 21/72 | high | customer_service |
| 4 | COVID-test bait-and-switch (sold slot → queue at partner lab) | 19/72 | medium (legacy 2020–21) | customer_service |
| 5 | Broken booking/payment tech (EN site, double-charge, dropped Amex) | 15/72 | high | customer_service |
| 6 | Appointments cancelled / lost with no notification | 10/72 | high | customer_service |
| 7 | Dead comms — WhatsApp/email/phone unanswered (messages read, ignored) | 9/72 | critical | customer_service |
| 8 | Rude / dismissive reception (clinical staff exempted) | 9/72 | medium | customer_service |
| 9 | Weak clinical follow-up / results handling | 6/72 | high | customer_service |
| – | Clinical rework — "young/inexperienced" dentists, redone work | 14/72 | high | clinical_quality (secondary) |

## Representative evidence

**1. Billing & refunds**
- "It's been 2 weeks since cancellation… they keep giving me payment dates but… still need my details!!! I am left without 170 eur."
- "Charged twice for ONE test… they start to ignore my emails. Finally refunded only after I opened a PayPal dispute."
- "Waited months for a refund… In the end I received 65% of the amount without explanation."

**2. Price opacity**
- "They refuse to give you insight in their prices (which they are by law obligated to provide)."
- "€125 emergency + €75 X-ray = €200 for a 15-minute consult" then forced rebooking for the filling.
- €140 booked → €310 billed; €70 paid → extra €30 "for treatment options to which I never gave consent."

**3. Waits / overbooking**
- "Every time… I have to wait at least 30 mins!!! and I never heard an apology."
- "They booked the same time with 3 people… and they didn't tell me anything." (Booked for 10:00.)

**5. Booking/payment tech**
- "They suddenly stopped accepting Amex… an 'international' private clinic."
- "Charged twice… their website wasn't working well."

**6. Cancellations, no notice**
- "They lost our appointment, and even though we brought printed proof of their confirmation emails, they did not help us." (Patient ate hotel + travel costs.)

**7. Dead comms**
- "Terrible customer service through WhatsApp… they would see the messages each time and not reply."
- "They don't reply to your emails even though they read them."

**8. Reception**
- "Very rude receptionist. Spoke to me and other customers like we were dogs."
- "They were initially dismissive, and it was only when I burst into tears on the phone that they took me seriously."

**9. Follow-up**
- IUD patient: "I was told they'd call if anything was important. They never called… It turns out I was pregnant."

## Opportunity framing (consultancy angle)
Every top gap is the automatable front-office layer:
- **Refund/billing SLA workflow** (auto-reconcile double charges, status-tracked refunds) → kills gaps #1, #5.
- **Transparent upfront quoting** at booking → gaps #2.
- **Booking that doesn't overbook + proactive cancellation notifications** → gaps #3, #6.
- **Responsive WhatsApp/email triage tier** (the clinic already posts review replies but doesn't close loops) → gaps #7, #9.

Strong clinical brand + broken ops = a near-ideal AI-ops engagement profile.

## Caveats
- The COVID-test cluster (#4) is 4–5 years old (pandemic era), likely not current, but still drags the public rating and shaped the "money-making machine" reputation.
- Yelp and the live Google listing were behind bot-walls; data is from Google Maps via authenticated-browser scrape (signed-out, public reviews).
