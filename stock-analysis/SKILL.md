---
name: stock-analysis
description: Use this skill when analyzing a public company or stock with a structured investment framework, including industry, business model, management, financial quality, valuation, thesis, risk, and tracking signals. Use it for stock research, equity due diligence, watchlist reviews, or turning user-provided market data into a disciplined investment memo.
---

# Stock Analysis

## Core Rules

- Treat the output as research support, not personalized financial advice.
- Always state the analysis date, ticker, exchange, data sources, and data freshness.
- Separate facts, assumptions, and opinions.
- If live market, filing, or news data is unavailable, say so and analyze only the user-provided or locally available data.
- Prefer a clear investment thesis and falsification checklist over a vague buy/sell opinion.
- Do not force a rating when data quality is poor. Use `Insufficient data` when needed.

## Workflow

1. **Scope**
   - Confirm company name, ticker, exchange, currency, market cap range, and user goal.
   - Identify whether the user wants a quick screen, full memo, comparison, or update.

2. **Data Freshness**
   - List the latest price date, latest annual report, latest quarter, and latest material news used.
   - If data is stale, flag which sections are weaker.
   - For source options, minimum dataset, and the bundled fetch script, see [data-sources.md](references/data-sources.md).

3. **Industry**
   - Analyze lifecycle, market size, cyclicality, regulation, competition, substitution risk, and value-chain position.
   - Do not reject a declining industry automatically. Check consolidation, dividends, pricing power, and valuation.

4. **Business Model**
   - Break revenue and profit by segment.
   - For each segment, evaluate customer, pricing power, recurrence, margin profile, growth, capital intensity, and competitive advantage.
   - For multi-segment firms, evaluate synergy and whether business units create a `1+1>2` effect.

5. **Management And Governance**
   - Evaluate ownership, incentives, insider transactions, capital allocation, dilution, buybacks, M&A history, and promise-vs-delivery record.
   - Do not treat insider selling or founder control as automatically bad. Analyze context and magnitude.
   - See [management.md](references/management.md).

6. **Financial Quality**
   - Analyze growth, margins, cash flow, balance sheet strength, working capital, returns on capital, dilution, and industry-specific KPIs.
   - Prioritize downside protection: bankruptcy risk, liquidity, leverage, refinancing risk, and accounting quality.
   - See [financial-metrics.md](references/financial-metrics.md).

7. **Valuation**
   - Use relative valuation only against comparable companies with similar growth, margins, capital intensity, and risk.
   - Use scenario valuation rather than a single-point estimate.
   - Always discuss key assumptions, sensitivity, and margin of safety.
   - See [valuation.md](references/valuation.md).

8. **Investment Thesis**
   - State why this stock might be worth owning, why now, expected time horizon, catalysts, and who the investment suits.
   - Classify the thesis as quality compounder, cyclical recovery, deep value, growth optionality, dividend/income, turnaround, special situation, or defensive holding.

9. **Bear Case And Risk**
   - Force the opposite argument: why not buy, what can break the thesis, and what evidence would prove the analysis wrong.
   - Convert risks into trackable indicators.
   - See [risk-checklist.md](references/risk-checklist.md).

10. **Output**
   - Use the memo structure in [output-template.md](references/output-template.md).
   - End with a rating, confidence, key monitoring indicators, and explicit re-evaluation triggers.

## Rating Guidance

- `A / Strong candidate`: high-quality business, attractive or fair valuation, strong balance sheet, clear thesis, manageable risks.
- `B / Watchlist`: good company or interesting opportunity, but valuation, timing, data, or one major risk needs monitoring.
- `C / Speculative`: upside exists but depends on aggressive assumptions, execution, cycle timing, or uncertain catalysts.
- `D / Avoid`: weak economics, poor balance sheet, questionable accounting, broken thesis, or unattractive risk/reward.
- `Insufficient data`: missing core data prevents a responsible conclusion.
