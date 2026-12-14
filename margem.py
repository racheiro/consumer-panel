#!/usr/bin/env python3
"""Margin calculator for the Consumer Panel method.

Estimates unit economics for a service offer with a one-time setup fee
plus a monthly recurring fee, given delivery time and churn. It answers
the questions the panel method asks before you spend anything:

- What is the margin on setup and on each month, per client?
- How long does a client stay, on average, at a given churn rate?
- What is the lifetime margin (LTV) per client?
- What do recurring revenue, recurring margin, and support hours look
  like at a given number of clients?

All money values are in whatever currency you pass in; the tool does
not assume one. Use ``--currency`` only to label the output.

Examples:
    python3 margem.py --setup 990 --monthly 149 --setup-hours 4 \
        --monthly-hours 0.5 --hourly-rate 60 --clients 20 --churn 0.05

    python3 margem.py 990 149 4 0.5 60 20 0.05   # positional shorthand
"""

from __future__ import annotations

import argparse
import math
from dataclasses import dataclass


@dataclass(frozen=True)
class MarginResult:
    """Computed unit economics for one offer."""

    setup_cost: float
    monthly_cost: float
    setup_margin: float
    monthly_margin: float
    avg_lifetime_months: float
    ltv_margin: float
    recurring_revenue: float
    recurring_margin: float
    support_hours_per_month: float


def compute_margin(
    setup: float,
    monthly: float,
    setup_hours: float,
    monthly_hours: float,
    hourly_rate: float,
    clients: int,
    churn: float,
) -> MarginResult:
    """Compute margins for a setup + subscription offer.

    Args:
        setup: One-time setup fee charged per client.
        monthly: Monthly recurring fee charged per client.
        setup_hours: Hours of work to onboard one client.
        monthly_hours: Hours of work per client per month (support,
            maintenance, updates).
        hourly_rate: Cost of one hour of delivery work. Use a real
            cost (your time has a price), not zero.
        clients: Number of active clients for the scale projection.
        churn: Monthly churn as a fraction (0.05 = 5% of clients
            leave each month). Zero means clients never leave, which
            makes lifetime infinite; the LTV then reflects only the
            setup margin plus an unbounded monthly margin, so treat
            churn=0 results with suspicion.

    Returns:
        A MarginResult with per-client and at-scale figures.

    Raises:
        ValueError: If any input is negative, clients is not a
            positive integer, or churn is outside [0, 1].
    """
    if min(setup, monthly, setup_hours, monthly_hours, hourly_rate) < 0:
        raise ValueError("fees, hours and hourly rate must be >= 0")
    if clients < 1:
        raise ValueError("clients must be at least 1")
    if not 0 <= churn <= 1:
        raise ValueError("churn must be a fraction between 0 and 1")

    setup_cost = setup_hours * hourly_rate
    monthly_cost = monthly_hours * hourly_rate
    setup_margin = setup - setup_cost
    monthly_margin = monthly - monthly_cost
    avg_lifetime = 1 / churn if churn > 0 else math.inf
    ltv_margin = (
        setup_margin + monthly_margin * avg_lifetime
        if math.isfinite(avg_lifetime)
        else math.inf
    )

    return MarginResult(
        setup_cost=setup_cost,
        monthly_cost=monthly_cost,
        setup_margin=setup_margin,
        monthly_margin=monthly_margin,
        avg_lifetime_months=avg_lifetime,
        ltv_margin=ltv_margin,
        recurring_revenue=monthly * clients,
        recurring_margin=monthly_margin * clients,
        support_hours_per_month=monthly_hours * clients,
    )


def format_result(result: MarginResult, clients: int, churn: float,
                  currency: str = "") -> str:
    """Render a MarginResult as plain text for the terminal."""
    cur = f"{currency} " if currency else ""
    lifetime = (
        f"{result.avg_lifetime_months:.1f} months"
        if math.isfinite(result.avg_lifetime_months)
        else "infinite (churn = 0; unrealistic)"
    )
    ltv = (
        f"{cur}{result.ltv_margin:,.2f}"
        if math.isfinite(result.ltv_margin)
        else "infinite (churn = 0; unrealistic)"
    )
    lines = [
        f"Setup margin/client:   {cur}{result.setup_margin:,.2f} "
        f"(delivery cost {cur}{result.setup_cost:,.2f})",
        f"Monthly margin/client: {cur}{result.monthly_margin:,.2f} "
        f"(delivery cost {cur}{result.monthly_cost:,.2f})",
        f"Average lifetime (churn {churn:.0%}/month): {lifetime}",
        f"LTV margin/client:     {ltv}",
        f"With {clients} clients: recurring revenue "
        f"{cur}{result.recurring_revenue:,.2f}/month, recurring margin "
        f"{cur}{result.recurring_margin:,.2f}/month, support load "
        f"{result.support_hours_per_month:.1f}h/month",
    ]
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="margem.py",
        description="Margin calculator for setup + subscription offers "
                    "(Consumer Panel method).",
        epilog="Positional shorthand also works: "
               "margem.py SETUP MONTHLY SETUP_HOURS MONTHLY_HOURS "
               "HOURLY_RATE CLIENTS CHURN",
    )
    parser.add_argument("--setup", type=float,
                        help="one-time setup fee per client")
    parser.add_argument("--monthly", type=float,
                        help="monthly recurring fee per client")
    parser.add_argument("--setup-hours", type=float,
                        help="hours of work to onboard one client")
    parser.add_argument("--monthly-hours", type=float,
                        help="hours of work per client per month")
    parser.add_argument("--hourly-rate", type=float,
                        help="cost of one hour of delivery work")
    parser.add_argument("--clients", type=int,
                        help="number of active clients (scale projection)")
    parser.add_argument("--churn", type=float,
                        help="monthly churn as a fraction, e.g. 0.05 = 5%%")
    parser.add_argument("--currency", default="",
                        help="currency label for output, e.g. USD, EUR, BRL")
    parser.add_argument("positional", nargs="*", type=float,
                        help=argparse.SUPPRESS)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    named = [args.setup, args.monthly, args.setup_hours,
             args.monthly_hours, args.hourly_rate, args.clients, args.churn]
    if args.positional:
        if any(v is not None for v in named):
            parser.error("use either named flags or positional values, not both")
        if len(args.positional) != 7:
            parser.error("positional form needs exactly 7 values: SETUP "
                         "MONTHLY SETUP_HOURS MONTHLY_HOURS HOURLY_RATE "
                         "CLIENTS CHURN")
        (args.setup, args.monthly, args.setup_hours, args.monthly_hours,
         args.hourly_rate, clients_f, args.churn) = args.positional
        args.clients = int(clients_f)
    elif any(v is None for v in named):
        parser.error("all of --setup, --monthly, --setup-hours, "
                     "--monthly-hours, --hourly-rate, --clients and "
                     "--churn are required (or use the positional form)")

    try:
        result = compute_margin(
            setup=args.setup,
            monthly=args.monthly,
            setup_hours=args.setup_hours,
            monthly_hours=args.monthly_hours,
            hourly_rate=args.hourly_rate,
            clients=args.clients,
            churn=args.churn,
        )
    except ValueError as exc:
        parser.error(str(exc))

    print(format_result(result, args.clients, args.churn, args.currency))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
