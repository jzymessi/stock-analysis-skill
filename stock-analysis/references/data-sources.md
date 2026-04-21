# Data Sources

## Minimum Dataset

For a full analysis, try to collect:

- Company identity: ticker, exchange, currency, sector, industry, market cap.
- Market data: latest price, shares outstanding, enterprise value, 52-week range, volume.
- Financial statements: income statement, balance sheet, cash flow statement for at least 5 years and latest quarters.
- Segments: revenue, operating income, growth, and margin by business line if available.
- Valuation: historical multiples, peer multiples, growth expectations, margin assumptions.
- Governance: insider ownership, insider transactions, dilution, buybacks, executive compensation.
- News and filings: latest annual report, latest quarterly report, earnings call, major announcements, regulatory risks.

## Source Priority

1. Official company filings and annual reports.
2. Regulator data such as SEC EDGAR for US-listed companies.
3. Exchange or official issuer pages.
4. Paid market data APIs for price, estimates, and standardized fundamentals.
5. Free APIs and finance websites for screening and convenience.
6. User-provided data, if source and date are clear.

## Practical Options

- US filings and XBRL facts: SEC EDGAR APIs.
- Prices, bars, quotes, and market news: market data vendors such as Polygon.io, Alpha Vantage, Finnhub, Tiingo, Twelve Data, or broker APIs.
- Fundamentals and statements: SEC EDGAR for US issuers; paid vendors for standardized cross-market data.
- Company-specific research: investor relations pages, annual reports, earnings transcripts, and presentations.
- User workflow: ask the user to upload annual reports, CSV exports, screenshots, or broker/watchlist data when API access is unavailable.

## Bundled Fetch Script

Use `scripts/fetch_data.py` to create a JSON data packet before analysis.

Examples:

```bash
export SEC_USER_AGENT="Your Name your.email@example.com"
python3 scripts/fetch_data.py AAPL --source sec --output aapl-sec.json
python3 scripts/fetch_data.py AAPL --source sec --include-sec-facts --output aapl-sec-facts.json
```

With Alpha Vantage:

```bash
export ALPHAVANTAGE_API_KEY="your_key"
python3 scripts/fetch_data.py AAPL --source alpha-vantage --include-news --output aapl-alpha.json
python3 scripts/fetch_data.py AAPL --source both --include-news --output aapl-data.json
```

Notes:

- SEC requests require a descriptive `SEC_USER_AGENT` with contact information.
- Alpha Vantage requests require `ALPHAVANTAGE_API_KEY`.
- The script writes no secrets to disk; it reads keys from environment variables or command-line arguments.
- Prefer environment variables over command-line keys because shell history may retain command arguments.

## Agent Data Policy

- Always label whether data is real-time, delayed, latest filing, stale, or user-provided.
- Do not mix market data from different dates without warning.
- Do not calculate ratios from mismatched currencies or fiscal periods.
- If using API keys, keep them in environment variables and never write secrets into the skill files.
- If data cannot be fetched, continue with a qualitative memo and mark quantitative sections as incomplete.
