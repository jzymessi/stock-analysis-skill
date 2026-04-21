# Stock Analysis Skill

A Codex skill for structured public equity research and stock analysis.

## What It Does

This skill helps Codex analyze public companies using a disciplined investment memo framework, including:

- Industry structure and competitive dynamics
- Business model and segment quality
- Management and governance
- Financial quality and downside protection
- Relative and scenario valuation
- Bull case, bear case, and falsification checklist
- Key monitoring indicators and re-evaluation triggers

## Repository Structure

```text
stock-analysis/
├── SKILL.md
├── agents/
│   └── openai.yaml
├── references/
│   ├── data-sources.md
│   ├── financial-metrics.md
│   ├── management.md
│   ├── output-template.md
│   ├── risk-checklist.md
│   └── valuation.md
└── scripts/
    ├── fetch_data.py
    └── score_stock.py
```

## Installation

Copy the `stock-analysis` folder into your Codex skills directory:

```bash
cp -R stock-analysis ~/.codex/skills/
```

Then ask Codex to use the `stock-analysis` skill when researching a public company or stock.

Example:

```text
Use the stock-analysis skill to analyze NOK.
```

## Optional Data Sources

The bundled scripts can support public or API-based market data workflows. If you use API keys, keep them in environment variables or pass them at runtime. Do not commit secrets, credentials, downloaded private datasets, or paid research content into this repository.

## Disclaimer

This skill provides research support only. It is not personalized financial, investment, tax, or legal advice. Always verify data freshness and source quality before making investment decisions.

## License

MIT License. See [LICENSE](LICENSE).
