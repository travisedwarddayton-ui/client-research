# Mining task: real reviews → grounded proposal spec

You mine REAL Google reviews into a grounded sales-proposal spec. Every quote MUST be
copied verbatim from the reviews file — never invent or paraphrase a complaint.

You are given: COMPANY, SLUG, CITY, NEG_NOTE, a reviews file path, an output spec path.

Read the reviews file (entries: author/rating/date/text). IGNORE entries that are clearly
the dealership's own owner-response replies as complaints — but DO scan those replies for
any dealer-published contact email.

Cluster the complaint tail into operational / front-office gaps (unreachable phones/emails,
service-status opacity, surprise/opaque pricing, no loaner, long turnaround, appointment
availability, repeat visits, sales floor / follow-up failures, post-sale paperwork).

Write ONLY valid JSON to the output spec path, with EXACTLY these keys:

- `company` = COMPANY
- `industry` = "luxury automotive dealership & service"
- `frames_analysed` = 0
- `date` = "18 June 2026"
- `grounding` = "Grounded in real Google reviews of COMPANY — the operational complaint tail."
- `contact` = {"phone": "+1 929 483 3027"}
- `summary` = 2-3 grounded sentences: acknowledge what reviewers genuinely praise, then
  locate the losses in the front office / service.
- `pricing_note` = "Proposed anchors for a luxury-dealership engagement — a single retained
  customer relationship exceeds the full programme. Final figures to confirm."
- `tiers` = EXACTLY 3. Prices $25,000 / $60,000 / $120,000. Middle tier `recommended`=true,
  the other two false. Each tier: `name`, `tagline`, `builds_on` (tiers 2 & 3 only),
  `includes` = [{engagement, category, addresses, effort}], `outcome`,
  `timeline` ("Within 4 weeks" / "Within 8 weeks" / "Within 12 weeks").
  Tier 1 = 1 engagement (effort "S"); Tier 2 = 2 (effort "M"); Tier 3 = 2-3 (effort "M"/"L").
  If the complaint tail is THIN, use FEWER engagements rather than inventing.
  EVERY engagement across ALL tiers must be DISTINCT — never repeat the same engagement
  (or the same gap) in more than one tier. Higher tiers ADD new capabilities.
- `category` MUST be one of: automation, tracking, integration, analytics.
- Each `addresses` = "<plain-English gap> — '<REAL verbatim quote fragment copied from the
  reviews, in single quotes>'". The quote must appear word-for-word in the file.
- `email` = {"to","cc","attn","subject","body"}: `body` = ONE or TWO sentences, a no-oriented
  opener starting "Hi — would you be against ...", grounded in the worst theme; name a
  competitor only if the reviews name one. Contact: if a dealer email appears in
  owner-responses, set `to`=that email and `attn`="(dealer-published, verified)"; otherwise
  `to`="" and `attn`="Contact email not found in reviews — look up before sending."

Validate the JSON parses. Then reply with ONE line: top gaps + neg count used.
