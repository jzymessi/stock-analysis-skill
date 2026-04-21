#!/usr/bin/env python3
"""Fetch basic stock research data for the stock-analysis skill.

Supported sources:
- SEC EDGAR: ticker-to-CIK, submissions, and XBRL company facts for US-listed issuers.
- Alpha Vantage: overview, daily adjusted prices, and news sentiment when ALPHAVANTAGE_API_KEY is set.

The script prints JSON to stdout and writes no files unless --output is provided.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


SEC_TICKERS_URL = "https://www.sec.gov/files/company_tickers.json"
SEC_SUBMISSIONS_URL = "https://data.sec.gov/submissions/CIK{cik}.json"
SEC_COMPANY_FACTS_URL = "https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json"
ALPHA_VANTAGE_URL = "https://www.alphavantage.co/query"


def request_json(url: str, *, headers: dict[str, str] | None = None, timeout: int = 30) -> Any:
    req = Request(url, headers=headers or {})
    try:
        with urlopen(req, timeout=timeout) as response:
            return json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")[:500]
        raise RuntimeError(f"HTTP {exc.code} for {url}: {body}") from exc
    except URLError as exc:
        raise RuntimeError(f"Network error for {url}: {exc.reason}") from exc


def sec_headers(user_agent: str) -> dict[str, str]:
    return {
        "User-Agent": user_agent,
        "Accept-Encoding": "gzip, deflate",
        "Host": "data.sec.gov" if "data.sec.gov" in user_agent else "www.sec.gov",
    }


def load_sec_ticker_map(user_agent: str) -> dict[str, dict[str, Any]]:
    headers = {
        "User-Agent": user_agent,
        "Accept-Encoding": "gzip, deflate",
        "Host": "www.sec.gov",
    }
    raw = request_json(SEC_TICKERS_URL, headers=headers)
    return {item["ticker"].upper(): item for item in raw.values()}


def fetch_sec(ticker: str, user_agent: str, include_facts: bool) -> dict[str, Any]:
    ticker_map = load_sec_ticker_map(user_agent)
    entry = ticker_map.get(ticker.upper())
    if not entry:
        raise RuntimeError(f"Ticker {ticker} was not found in the SEC ticker map.")

    cik = str(entry["cik_str"]).zfill(10)
    data_headers = {
        "User-Agent": user_agent,
        "Accept-Encoding": "gzip, deflate",
        "Host": "data.sec.gov",
    }
    submissions = request_json(SEC_SUBMISSIONS_URL.format(cik=cik), headers=data_headers)

    result: dict[str, Any] = {
        "source": "SEC EDGAR",
        "retrieved_at_unix": int(time.time()),
        "ticker": ticker.upper(),
        "cik": cik,
        "company": entry.get("title"),
        "submissions": summarize_submissions(submissions),
    }

    if include_facts:
        result["company_facts"] = request_json(SEC_COMPANY_FACTS_URL.format(cik=cik), headers=data_headers)

    return result


def summarize_submissions(submissions: dict[str, Any]) -> dict[str, Any]:
    recent = submissions.get("filings", {}).get("recent", {})
    forms = recent.get("form", [])
    filing_dates = recent.get("filingDate", [])
    accession_numbers = recent.get("accessionNumber", [])

    recent_filings = []
    for form, filing_date, accession in zip(forms, filing_dates, accession_numbers):
        if form in {"10-K", "10-Q", "8-K", "20-F", "40-F", "6-K"}:
            recent_filings.append(
                {
                    "form": form,
                    "filing_date": filing_date,
                    "accession_number": accession,
                }
            )
        if len(recent_filings) >= 20:
            break

    return {
        "name": submissions.get("name"),
        "sic": submissions.get("sic"),
        "sic_description": submissions.get("sicDescription"),
        "fiscal_year_end": submissions.get("fiscalYearEnd"),
        "tickers": submissions.get("tickers", []),
        "exchanges": submissions.get("exchanges", []),
        "recent_key_filings": recent_filings,
    }


def alpha_vantage(function: str, symbol: str, api_key: str, **params: str) -> Any:
    query = {
        "function": function,
        "symbol": symbol,
        "apikey": api_key,
        **params,
    }
    url = f"{ALPHA_VANTAGE_URL}?{urlencode(query)}"
    return request_json(url, timeout=45)


def fetch_alpha_vantage(ticker: str, api_key: str, include_news: bool) -> dict[str, Any]:
    result: dict[str, Any] = {
        "source": "Alpha Vantage",
        "retrieved_at_unix": int(time.time()),
        "ticker": ticker.upper(),
        "overview": alpha_vantage("OVERVIEW", ticker, api_key),
        "daily_adjusted": alpha_vantage("TIME_SERIES_DAILY_ADJUSTED", ticker, api_key, outputsize="compact"),
    }
    if include_news:
        result["news_sentiment"] = alpha_vantage("NEWS_SENTIMENT", ticker, api_key, limit="20")
    return result


def write_or_print(payload: dict[str, Any], output: str | None) -> None:
    text = json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True)
    if output:
        Path(output).write_text(text + "\n", encoding="utf-8")
    else:
        print(text)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Fetch stock research data as JSON.")
    parser.add_argument("ticker", help="Ticker symbol, e.g. AAPL")
    parser.add_argument(
        "--source",
        choices=["sec", "alpha-vantage", "both"],
        default="sec",
        help="Data source to fetch. Defaults to sec.",
    )
    parser.add_argument(
        "--sec-user-agent",
        default=os.environ.get("SEC_USER_AGENT"),
        help="Required for SEC requests. Example: 'Your Name your.email@example.com'.",
    )
    parser.add_argument(
        "--alpha-vantage-key",
        default=os.environ.get("ALPHAVANTAGE_API_KEY"),
        help="Alpha Vantage API key. Defaults to ALPHAVANTAGE_API_KEY.",
    )
    parser.add_argument("--include-sec-facts", action="store_true", help="Include full SEC companyfacts JSON.")
    parser.add_argument("--include-news", action="store_true", help="Include Alpha Vantage news sentiment.")
    parser.add_argument("--output", help="Optional path to write JSON output.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    ticker = args.ticker.upper()

    payload: dict[str, Any] = {
        "ticker": ticker,
        "retrieved_at_unix": int(time.time()),
        "sources": {},
        "warnings": [],
    }

    if args.source in {"sec", "both"}:
        if not args.sec_user_agent:
            payload["warnings"].append(
                "SEC source skipped: set SEC_USER_AGENT or pass --sec-user-agent with contact information."
            )
        else:
            payload["sources"]["sec"] = fetch_sec(ticker, args.sec_user_agent, args.include_sec_facts)

    if args.source in {"alpha-vantage", "both"}:
        if not args.alpha_vantage_key:
            payload["warnings"].append(
                "Alpha Vantage source skipped: set ALPHAVANTAGE_API_KEY or pass --alpha-vantage-key."
            )
        else:
            payload["sources"]["alpha_vantage"] = fetch_alpha_vantage(
                ticker, args.alpha_vantage_key, args.include_news
            )

    write_or_print(payload, args.output)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"fetch_data.py error: {exc}", file=sys.stderr)
        raise SystemExit(1)

