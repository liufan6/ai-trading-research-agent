# Preregistration template

Every experiment in this system fills this in **before** any test runs.
The point is to make the kill criteria cheaper than the temptation to
move them later.

## 1. Hypothesis

- What should happen, in one sentence, stated so it can be wrong:
- Market context it should hold in (trend / range / volatility regime):
- What result would kill it:

## 2. Data

- Instruments and timeframe:
- Development segment (may be inspected):
- Unseen segment (reserved before development; never inspected during it):
- Known data gaps and how they are handled (excluded, never interpolated):

## 3. Rules (frozen at registration)

- Entry condition, in as-of terms (only information available at decision time):
- Exit / stop condition:
- Cost model (fees, slippage assumption):
- Every parameter, with its source. No parameter may be tuned on the unseen segment.

## 4. Adjudication

- Primary metric and the threshold that promotes / kills:
- Minimum sample size before any verdict:
- Walk-forward or sequential stop-line rule, if any:
- What counts as contamination (any look at the unseen segment during development):

## 5. Registration

- Variant number (every variant counts, including abandoned ones):
- Date frozen:
- Changes after freezing require a new registration, with the change named.
