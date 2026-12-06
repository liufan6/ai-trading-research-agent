"""Public market snapshot for BTC/ETH perpetuals (OKX public endpoints).

No API keys, no account access: funding rate, open interest and the
long/short account ratio from OKX's public REST API, with bounded
retries. This is the shape of the collector that feeds the research
system's daily market read: one script, fixed endpoints, measured
values only — a value that cannot be fetched is reported as missing,
never filled from memory.

Run: python3 market_snapshot.py
"""

import json
import time
import urllib.request

BASE = "https://www.okx.com"
INSTRUMENTS = ["BTC-USDT-SWAP", "ETH-USDT-SWAP"]


def get_json(path: str, retries: int = 3) -> dict | None:
    url = BASE + path
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "research-snapshot/1.0"})
            with urllib.request.urlopen(req, timeout=10) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception:
            if attempt == retries - 1:
                return None
            time.sleep(1.5 * (attempt + 1))
    return None


def first_row(payload: dict | None) -> dict | None:
    if not payload or payload.get("code") != "0":
        return None
    data = payload.get("data") or []
    return data[0] if data else None


def snapshot(inst: str) -> dict:
    funding = first_row(get_json(f"/api/v5/public/funding-rate?instId={inst}"))
    oi = first_row(get_json(f"/api/v5/public/open-interest?instId={inst}"))
    ccy = inst.split("-")[0]
    ratio = first_row(get_json(
        f"/api/v5/rubik/stat/contracts/long-short-account-ratio?ccy={ccy}&period=1H"))
    return {
        "instrument": inst,
        "funding_rate": funding.get("fundingRate") if funding else None,
        "open_interest": oi.get("oi") if oi else None,
        "long_short_ratio_1h": ratio.get("longShortRatio") if ratio else None,
    }


def main() -> None:
    for inst in INSTRUMENTS:
        row = snapshot(inst)
        print(json.dumps(row, indent=2))
        missing = [k for k, v in row.items() if v is None and k != "instrument"]
        if missing:
            print(f"  note: not fetched (reported, not guessed): {missing}")


if __name__ == "__main__":
    main()
