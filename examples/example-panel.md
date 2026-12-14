# Example (fictional): WhatsApp booking page for pet groomers

A small, fully fictional run of the method, to show the shape of a
report. Every business, persona, and number below is invented.

## Offer (3 lines)

Small pet-grooming shops get a one-page booking site with a WhatsApp
button and a click report, so owners see how many bookings came from
the page. Setup 700, then 99/month, cancel anytime, domain stays with
the shop.

## Three-lens council

- **Offer/margin:** A groomer charging 60 per appointment needs ~2 extra
  bookings a month to cover the fee. Delivery is a template: ~4h setup,
  ~0.5h/month upkeep. Margin survives (see calculator below).
- **Differentiation:** Weak. Anyone can build a landing page. The wedge
  is the click report tied to bookings, not the page itself.
- **Experience:** Demo in 10 seconds: "tap, message, booked." The report
  is what the owner actually looks at each month.

## Competitors and complaints

Not researched in this fictional example. In a real run, list 3–5
sellers with links and real complaints in customers' words, or write
"not researched" — never invent them.

## Panel results (20 fictional personas)

- Would buy: 4 (20%) | Maybe: 5 (25%) | No: 11 (55%)
- Median acceptable price among interested: setup 650, monthly 99
- Top objections: "my Instagram already fills my agenda" (6),
  "another monthly fee" (5), "who are you, will you disappear?" (4)

Anti-agreement rules applied: under 1/3 would buy; every persona had a
painful objection; at least 3 rejected because they already have a
channel that works.

## Margin

```
$ python3 margem.py --setup 700 --monthly 99 --setup-hours 4 \
    --monthly-hours 0.5 --hourly-rate 60 --clients 30 --churn 0.05
Setup margin/client:   460.00 (delivery cost 240.00)
Monthly margin/client: 69.00 (delivery cost 30.00)
Average lifetime (churn 5%/month): 20.0 months
LTV margin/client:     1,840.00
With 30 clients: recurring revenue 2,970.00/month, recurring margin 2,070.00/month, support load 15.0h/month
```

## Verdict

Test small. Real-world criterion: at least 2 positive replies out of
10 approved, personalized outreaches to shops with good reviews and no
booking page. Below that, reformulate or kill.

## Limits of this simulation

Personas are invented and tend to agree; 20% "would buy" is a
best-case ceiling, not a forecast. Real willingness to pay, trust, and
timing only show up in real conversations.
