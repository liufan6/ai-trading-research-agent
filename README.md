# AI Trading Research Agent

**A research discipline framework for systematic trading — built to stop fooling yourself.**

Most backtests lie. Not because the code is wrong, but because the process lets you
peek, tweak, and re-test until noise looks like edge. This project is the opposite:
an agent-orchestrated research pipeline where every hypothesis is registered before
it is tested, judged only on data it has never seen, and promoted only after it
survives forward shadow trading.

Built by [Brooks Liu](https://brooksliu.pages.dev) — BTC/ETH perpetuals trader (5 years),
founder of a 13,000+ member Mandarin trading community.

---

## Why this exists

Three failure modes kill systematic traders:

1. **Look-ahead by iteration** — you "discover" a rule on the same data you test it on.
2. **Multiple-testing inflation** — test 200 variants, report the best one, call it alpha.
3. **Backtest-to-live gap** — fills, fees, funding, and latency quietly erase the edge.

This framework attacks all three at the process level, not the strategy level.
The strategies themselves are private. The discipline is the product.

## The adjudication pipeline

```mermaid
flowchart LR
    A[Hypothesis] --> B[Preregistration<br/>frozen spec + gates]
    B --> C[In-sample<br/>development]
    C --> D{Unseen-data<br/>adjudication}
    D -- fail --> E[Kill ledger<br/>recorded, not hidden]
    D -- pass --> F[Forward shadow<br/>ledger, live data]
    F --> G{Promotion<br/>gates}
    G -- fail --> E
    G -- pass --> H[Supervised pilot]
    H --> I[Live, risk-capped]
```

Every stage has a frozen pass/fail gate written **before** the stage runs.
Gates do not move after results are seen. A failed hypothesis is recorded in the
kill ledger with the same care as a promoted one — the kill rate is a feature.

## Core principles

### 1. Preregistration
Before any test: hypothesis, universe, timeframe, cost model, sample split, and
acceptance gates are written down and timestamped. If it wasn't registered,
it doesn't count.

### 2. Unseen-data adjudication
Development data and adjudication data are disjoint. A strategy is judged on
out-of-sample and forward data only. In-sample performance is treated as a
sanity check, never as evidence.

### 3. Multiple-testing control
Every variant tested is counted. Significance is assessed against the number of
trials actually run — including the ones that failed — not the one that survived.
Effective sample size accounts for trade overlap and regime clustering.

### 4. Forward shadow ledger
Candidates that pass adjudication trade on live data with simulated fills in a
shadow ledger: real prices, real funding, realistic fees and slippage, zero capital
at risk. Promotion requires shadow performance, not backtest performance.

### 5. Cost-first accounting
Fees, funding, spread, and slippage are modeled before any edge claim.
A strategy that only works at zero cost is recorded as what it is: no edge.

### 6. Failure-first repair
When a registered problem is found — a data leak, a fill-model error, a regime
blind spot — advancement stops until it is fixed and re-adjudicated.
Activity is not progress; accepted fixes are.

## Architecture

```mermaid
flowchart TB
    subgraph Research["Research layer (agent-orchestrated)"]
        R1[Hypothesis registry]
        R2[Experiment ledger]
        R3[Adjudication reports]
    end
    subgraph Engine["Evaluation engine"]
        E1[Event-aligned backtester]
        E2[Cost & fill model]
        E3[Walk-forward splitter]
    end
    subgraph Forward["Forward layer"]
        F1[Shadow ledger]
        F2[Risk monitor]
        F3[Kill switch]
    end
    R1 --> E1 --> E2 --> E3 --> R3
    R3 --> F1 --> F2 --> F3
    R2 -.records every trial.-> R1
    R2 -.records every outcome.-> R3
```

- **Event-aligned backtesting** — decisions use only information available at
  decision time; bar-close and intrabar logic are never mixed.
- **Agent orchestration** — AI agents draft hypotheses, run registered
  experiments, and write adjudication reports; a human owns gates, risk, and
  promotion decisions. Models propose, evidence disposes.
- **Reproducibility** — every experiment is re-runnable from its registration:
  data snapshot, code version, and parameters are pinned.

## What is *not* in this repo

Strategy logic, signal parameters, thresholds, position sizing, and live
configuration are private by design. This repository documents the research
methodology and evaluation discipline — the part that transfers across markets
and survives regime change.

No returns are claimed here. Any performance figure that cannot be traced to a
preregistered, unseen-data adjudication does not belong in a README.

## Sample output

- [AI finance evaluation sample (PDF)](https://brooksliu.pages.dev/samples/ai-finance-eval-sample.pdf)
- [China market research sample (PDF)](https://brooksliu.pages.dev/samples/china-market-research-sample.pdf)

## About the author

Brooks Liu — Hong Kong based. 5 years trading BTC/ETH perpetuals, founder of a
13,000+ member Mandarin trading community, BA Marketing (Qingdao), master's
coursework completed (Shanghai). Research focus: price action, market structure,
and the statistics of not fooling yourself.

- Website: https://brooksliu.pages.dev
- X: [@Breeze9812](https://x.com/Breeze9812)
- Email: bfab9812@gmail.com

*Remote work, in compliance with applicable local laws.*
