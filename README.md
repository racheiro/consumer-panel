# Consumer Panel

Stress-test a business idea before you spend real time or money on it.

Consumer Panel is a small, honest method — plus a margin calculator —
for finding out whether an offer deserves a real-world test. It
combines:

1. **A three-lens council** — offer/margin, differentiation, and
   product experience each ask one hard question.
2. **Real competitor research** — who already sells this, at what
   price, and what real customers complain about, with sources.
3. **A simulated consumer panel** — ~20 personas who must say
   *would buy / maybe / no*, name an acceptable price, and state their
   main objection in their own words, under anti-agreement rules that
   force skepticism.
4. **A margin calculator** (`margem.py`) — setup + subscription unit
   economics, lifetime value, and support load at scale.

The output is a one-sentence verdict — test, reformulate, or kill —
with a numeric criterion for the real-world test that would confirm
or kill the simulation.

## Honest limitations

- **Simulated personas tend to agree with you.** That is why the
  method caps "would buy" at 1/3 of the panel, requires a painful
  objection from every persona, and labels every result a
  **best-case scenario**, never a forecast.
- **This is not market proof.** It cannot know real willingness to
  pay, trust in the seller, customer timing, or invisible competitors.
  Only talking to real people confirms demand. The panel's job is to
  kill weak ideas cheaply and sharpen the offer before that
  conversation — not to replace it.
- The calculator is only as honest as its inputs. Price your own hour;
  a zero hourly rate makes any offer look profitable.

## How to use

Read the full method in [docs/method.md](docs/method.md), then run the
calculator with your offer's numbers:

```bash
python3 margem.py --setup 700 --monthly 99 --setup-hours 4 \
    --monthly-hours 0.5 --hourly-rate 60 --clients 30 --churn 0.05
```

```
Setup margin/client:   460.00 (delivery cost 240.00)
Monthly margin/client: 69.00 (delivery cost 30.00)
Average lifetime (churn 5%/month): 20.0 months
LTV margin/client:     1,840.00
With 30 clients: recurring revenue 2,970.00/month, recurring margin 2,070.00/month, support load 15.0h/month
```

A positional shorthand works too, and `--currency` just labels the
output (the math is currency-agnostic):

```bash
python3 margem.py 700 99 4 0.5 60 30 0.05
python3 margem.py --help
```

A complete fictional run — offer, council, panel, margin, verdict —
is in [examples/example-panel.md](examples/example-panel.md).

## Tests

```bash
python3 -m unittest discover tests
```

No dependencies beyond the Python 3 standard library.

## License

MIT — see [LICENSE](LICENSE).

---

## Em português (resumo)

O Consumer Panel é um método barato para estressar uma ideia de
negócio antes de gastar tempo e dinheiro: conselho de 3 lentes
(oferta/margem, diferenciação, experiência), pesquisa de concorrentes
reais com fontes, um painel de ~20 consumidores simulados com regras
anti-concordância (no máximo 1/3 "compraria", toda persona tem uma
objeção que dói) e a calculadora de margem `margem.py`.

Limite honesto: persona simulada tende a concordar, então o resultado
é sempre **melhor cenário**, nunca prova de mercado. Só conversa com
gente de verdade confirma demanda. O método completo está em
[docs/method.md](docs/method.md) e um exemplo fictício completo em
[examples/example-panel.md](examples/example-panel.md).
