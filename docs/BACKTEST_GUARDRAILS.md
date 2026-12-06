# Backtest guardrails

The checklist every replay in this system has to pass. It exists
because the failure modes are boring and repeatable: lookahead,
overfitting, and accounting that flatters the result.

## No lookahead

- [ ] Every decision uses only data available at that timestamp (as-of replay).
- [ ] Indicators are computed on closed bars only; the forming bar never decides.
- [ ] Fills require the price to actually trade through the level after the
      decision bar — a touch on the decision bar itself is not a fill.
- [ ] Data gaps are excluded from the sample, never interpolated over.

## No overfitting

- [ ] The unseen segment was reserved before development started.
- [ ] No parameter was tuned on the unseen segment. Any peek is registered
      as contamination and the segment is burned.
- [ ] Every variant ever tried is counted, including abandoned ones, so the
      multiple-testing cost of the final claim is visible.
- [ ] A screening pass on development data is a reason to test, never evidence.

## Honest accounting

- [ ] Costs are charged per trade (fees + a stated slippage assumption),
      in the same unit as the result (R, where 1R = the trade's initial risk).
- [ ] Unfilled conditional orders are counted in the funnel, not silently
      dropped and not counted as wins.
- [ ] Results are reported with sample size, win rate, average win and
      average loss separately — never as a single blended number.
- [ ] Forward shadow results outrank replay results. When they disagree,
      the forward ledger is the truth and the replay gets investigated.

## Promotion rule

An idea is promoted only by forward / unseen-data adjudication at the
preregistered threshold and sample size. Effort, elegance, and
development-segment performance promote nothing.
