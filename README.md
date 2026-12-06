# AI Trading Research Agent

An AI-agent-assisted research system for BTC/ETH price-action trading, built by a retail trader ([@Breeze9812](https://x.com/Breeze9812)) together with a personal AI agent (Muse).

This is a **research** system, not a signal seller and not an auto-trading product. Its whole point is discipline: most retail strategy research fails on lookahead bias, overfitting, and silent rule drift. This project is an attempt to build the opposite — a research pipeline where every idea has to survive preregistration, unseen-data adjudication, and a forward shadow ledger before it is believed.

## What I'm building

A manager-agent research loop for short-term crypto markets:

1. **Market data layer** — public exchange data (OKX perpetuals: candles, funding, open interest, long/short ratios, order-flow aggregates) collected on a schedule, with gap detection and completeness checks. See [`examples/market_snapshot.py`](examples/market_snapshot.py).
2. **Hypothesis layer** — trading ideas from price-action study are written down as falsifiable hypotheses *before* any test: what should happen, in what market context, and what result would kill the idea. Template: [`docs/PREREGISTRATION_TEMPLATE.md`](docs/PREREGISTRATION_TEMPLATE.md).
3. **Backtest layer** — as-of replay only. No future information, no re-optimizing on the test segment, every variant registered and counted so the multiple-testing cost is visible. Guardrails: [`docs/BACKTEST_GUARDRAILS.md`](docs/BACKTEST_GUARDRAILS.md).
4. **Forward shadow layer** — ideas that pass replay run in a paper shadow ledger on live data, with sequential stop-lines that kill a leg early when the forward evidence turns against it.
5. **Fleet layer** — batch-shaped work (recomputations, audits, replays) is dispatched to a small fleet of cloud machines by a manager agent. The rule is *acceptance dispatches the next job*: a machine that finishes a verified job gets its next prepared job in the same round, and queue depth stays at least two. See [`examples/fleet_queue.py`](examples/fleet_queue.py).
6. **Publishing layer** — daily market reads and research notes are published on X as [@Breeze9812](https://x.com/Breeze9812), written heat-first (start from the day's live argument, then adjudicate with data) with explicit invalidation levels and no return promises.

## Why an agent, and why this shape

A single trader cannot run hundreds of registered experiments, keep a forward ledger honest for months, and still read the market every day. The agent is the manager: it prepares experiment briefs, dispatches batch work to machines, verifies deliveries against the brief (reading the actual output, not the summary), keeps the ledger, and reports harvest in trades / kills / promotions / fixes — including "no harvest" weeks.

The human keeps three things: taste (which ideas are worth registering), judgment (kill / promote / repair calls), and risk (no live order is placed by this system).

## What I want to build with Grok

- **Grok Build as a second coding agent** for the research tooling: data collectors, replay harnesses, ledger checks — with the same acceptance discipline (verified diffs, not vibes).
- **Grok API + real-time X search** for market-event reasoning: when a market-moving post or news event lands, pull the live X context, classify the event's likely transmission path (funding, open interest, liquidation risk), and attach it to the day's market read as a checkable note.
- **Early-model feedback**: this system is a good stress test for agent reliability — long-running ledgers, strict no-lookahead rules, and acceptance checks that catch silent drift. I can give concrete, reproducible feedback on where a coding agent breaks research discipline.

Plan in detail: [`docs/GROK_BUILD_PLAN.md`](docs/GROK_BUILD_PLAN.md).

## Guardrails (non-negotiable)

- No lookahead: a test may only use information available at the decision time.
- No silent re-optimization on unseen data; contamination is registered, not hidden.
- Every variant counts, including abandoned ones.
- Screening passes are not evidence; only forward / unseen-data adjudication promotes an idea.
- No performance claims in this repo. Numbers that matter live in the private forward ledger and are reported with their sample sizes.

## Repo map

| Path | What it is |
|---|---|
| `examples/market_snapshot.py` | Public-data market snapshot (OKX public endpoints, no keys) with retries |
| `examples/fleet_queue.py` | Minimal fleet queue manager: queue-depth rule + acceptance-dispatches-next-job |
| `docs/PREREGISTRATION_TEMPLATE.md` | The preregistration template every experiment fills in before testing |
| `docs/BACKTEST_GUARDRAILS.md` | The anti-lookahead / anti-overfitting checklist |
| `docs/GROK_BUILD_PLAN.md` | What I plan to build with Grok Build + the Grok API |

## Links

- X: [@Breeze9812](https://x.com/Breeze9812) — daily market reads, research notes
- GitHub: [liufan6](https://github.com/liufan6)

*Research only. Nothing here is financial advice.*
