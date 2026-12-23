# Donation Transparency Project

[한국어](README.md) | [English](README.en.md) | [简体中文](README.zh.md)

> An open-source tool that lets you check, before donating, how transparent a charity is and where your donation goes.

## Why

Donors usually decide based on marketing copy. In reality, public records already exist — Korea's National Tax Service (NTS) public-interest corporation disclosures, donation-collection registrations, external audit reports, annual reports — but they are scattered and hard to read. This project gathers them **with sources** and scores transparency against a consistent rubric.

## Principles

1. **No score without a source** — every indicator links to the original disclosure and its retrieval date.
2. **Information, not judgment** — we organize published facts; unverified allegations are out of scope (defamation risk).
3. **Freshness labels** — disclosures are filed within 4 months of fiscal year-end; the reference year is always shown.
4. **Missing stays missing** — absent data is shown as "unverified", excluded from scoring, with coverage reported alongside.

## Data sources (Korea)

| Source | Contents | Notes |
|---|---|---|
| NTS Hometax public-interest disclosures | Financial statements, donation income/expenditure, program results, founders/directors | Filed within 4 months of year-end; simplified form for small entities |
| Donation Collection Act registration (MOIS / provinces) | Fundraising & use plans for collections ≥ KRW 10M; collection ≤1yr, use ≤2yr, costs ≤15% of target | Entities under separate statutes (e.g. Community Chest) excluded |
| Korea GuideStar (GSK index) | Financial efficiency + 8 transparency/accountability items | Based on NTS disclosures; requires 3 years of filings and external audit |
| Charities' own publications | Annual reports, audit reports, board minutes, allocation reports | e.g. Community Chest of Korea publishes management disclosures and donor reports |

See [docs/sources.md](docs/sources.md) for the full list with URLs.

## Transparency score (draft)

Six areas, 0–100 each, weighted average. Details in [docs/rubric.md](docs/rubric.md).

| Area | Weight | What it checks |
|---|---|---|
| Financial disclosure | 25% | Timeliness, standard form, completeness |
| Program expense ratio | 20% | Program costs / public-purpose costs (3-yr avg) |
| Audit | 15% | External audit, opinion, report publication |
| Governance | 15% | Board composition/minutes, related-party policy |
| Donation traceability | 15% | Specificity of donation expenditure records |
| Outcome reporting | 10% | Annual/outcome reports, measurable indicators |

Mathematical properties (monotonicity, bounds, weight normalization) are formalized in Lean 4: [lean/TransparencyScore.lean](lean/TransparencyScore.lean).

## Prototype

- CLI: `python3 src/score.py data/sample_orgs.json`
- Web demo: `web/index.html` (static, sample data)

⚠️ **Sample organizations are fictional.** Real data requires a disclosure-collection pipeline.

## Roadmap

1. Collect/normalize NTS disclosure data (match by name & business registration number)
2. Link donation-collection registrations
3. Per-charity pages: score + source links + reference year + change history
4. Donation-flow visualization (income → program expenditure)
5. Correction/appeal process for charities

## License

Apache-2.0
