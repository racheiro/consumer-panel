# The Consumer Panel Method

A cheap way to stress-test a business idea before spending real time or
money on it: find the objections, a plausible price range, and what to
change in the offer. It combines three lenses, real competitor research,
a simulated consumer panel, and a margin calculator.

**This is not market proof.** Simulated personas tend to agree with you.
The method forces skepticism (see the anti-agreement rules) and every
result is labeled a **best-case scenario**. Only talking to real people
confirms demand.

## Step 0 — State the offer in 3 lines

Who buys, what they get, what it costs (setup + recurring). Without a
price in the offer, a persona cannot decide — it just compliments you.

## Step 1 — The three-lens council

One hard question per lens:

- **Offer / margin (Hormozi-style):** Is the perceived value at least
  10x the price? What does delivery cost for client #1 and client #100?
  Does the margin survive churn and support? Run `margem.py` with real
  numbers, or label the numbers as guesses.
- **Monopoly / differentiation (Thiel-style):** Why is this not a
  commodity anyone can copy with one prompt? What is the insight or
  niche only you see? A generic answer loses points.
- **Product / experience (Jobs-style):** Does the customer get it in
  10 seconds? What was cut? Does the first experience (demo,
  onboarding) sell itself, or does it need explaining?

## Step 2 — Real competitors and real complaints (with sources)

Who already sells this, to whom, in what format, at what price (3–5
references with links). Real complaints from comments and reviews, in
the customer's own words. No source = write "not researched". Never
invent a complaint.

## Step 3 — The persona panel (20 by default)

- Build the grid before simulating: segments × sizes × profiles,
  mandatorily including: someone who already has a solution or agency,
  someone skeptical of technology, someone short on cash, someone who
  decides by referral, someone burned by a vendor before.
- For each persona: **would buy / maybe / no**, acceptable price (setup
  and monthly), the main objection **in their own words**, and what
  would change their mind.
- **Anti-agreement rules:**
  1. At most 1/3 "would buy" unless real evidence says otherwise.
  2. Every persona has an objection that hurts.
  3. Acceptable price is what they would pay from their own cash, not
     what they think is fair.
  4. At least 3 personas reject for the most likely real-world reason
     (already have someone / see no return / don't trust you).
- Aggregate in code or a spreadsheet, never in your head: acceptance
  rate, median price, objections by frequency.

## Step 4 — Verdict

One sentence: test / reformulate / kill — with the numeric criterion
for the real-world test that would confirm or kill the simulation
(e.g. "2 positive replies out of 10 approved outreaches").

## Step 5 — Limits (always in the report)

What the simulation does not know: real willingness to pay, trust in
the seller, the customer's timing and cash position, invisible
competitors (the nephew, the local agency, "my kid does that"). Only
contact with real people resolves these.

## Report template

```markdown
# Panel test — <idea> — <date>

## Offer (3 lines)
## Three-lens council
## Competitors and complaints (sources)
## Panel results
- Personas: N | would buy: X (x%) | maybe: Y | no: Z
- Median acceptable price: setup ___ / monthly ___
- Top objections: 1. ... 2. ... 3. ...
## Margin (margem.py output)
## Verdict + real-world test criterion
## Limits of this simulation
```
