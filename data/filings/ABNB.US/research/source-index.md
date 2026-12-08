# ABNB.US value-profile source index

Observation date: 2026-11-28
Latest report: 2026Q3 Form 10-Q, period ended 2026-09-30
Audited baseline: 2025 Form 10-K
Profile: `profiles/ABNB.US-2026-11-28.md`

## Annual and filing evidence

| ID | Source | Period and use | Local artifact | SHA-256 |
| --- | --- | --- | --- | --- |
| S1 | [2020 S-1](https://www.sec.gov/Archives/edgar/data/1559720/000119312520294801/d81668ds1.htm) | 2016–2019 historical financials and KPI; 2016 ASC 605 boundary | `sources/2020-s1.htm` | `a5db3b4cf45043cef2f3468e4dca014e4e8200466b2d26c0be9ba1c8f9460d80` |
| S2 | [2020 10-K](https://www.sec.gov/Archives/edgar/data/1559720/000155972021000010/airbnb-10k.htm) | 2016–2020 KPI and 2020 statements | `sources/2020-10k.htm` | `1e6551b7fa8380bbb7838db88ac9881e8fd70905fe5a95206f3d5ee815827d49` |
| S3 | [2021 10-K](https://www.sec.gov/Archives/edgar/data/1559720/000155972022000006/abnb-20211231.htm) | 2019–2021 statements | `sources/2021-10k.htm` | `4add339d7be7b25506e20f2479b77fcd5aef4e52252874bfe32275ea5142fd7f` |
| S4 | [2022 10-K](https://www.sec.gov/Archives/edgar/data/1559720/000155972023000003/abnb-20221231.htm) | Restated 2020–2021 CFO and 2022 statements | `sources/2022-10k.htm` | `4c9e4dc3bf0d474f264c9ab568ce8c8136f891c538044ac8d58eef9486e1e583` |
| S5 | [2023 10-K](https://www.sec.gov/Archives/edgar/data/1559720/000155972024000006/abnb-20231231.htm) | 2023 statements and deferred-tax benefit | `sources/2023-10k.htm` | `7542e4e9debc60c97a08339d7e6473e0db7aefec712b4bb92e674aea16574b73` |
| S6 | [2024 10-K](https://www.sec.gov/Archives/edgar/data/1559720/000155972025000010/abnb-20241231.htm) | 2024 statements and KPI | `sources/2024-10k.htm` | `62597bed3d3ad7ddf967b2bb69b2eb833935dd7863a7cadde537bc8f412fc3c7` |
| S7 | [2025 10-K](https://www.sec.gov/Archives/edgar/data/1559720/000155972026000004/abnb-20251231.htm) | Audited baseline, platform scale, tax dispute and structural risks | `sources/2025-10k.htm` | `ae519549c254a73d9b5f885ee4c75bdae46082ad21b381ab6a392f4d67c59b48` |
| S8 | [2026Q3 10-Q](https://www.sec.gov/Archives/edgar/data/1559720/000155972026000032/abnb-20260930.htm) | Latest GAAP statements, debt, buybacks and AI Lab transaction | `sources/2026-q3-10q.htm` | `68102b27f4dd6bfccef836015ecd90f50c183091f070c32d2de8e9b5fcde2dd6` |
| S9 | [2026Q3 Exhibit 99.1](https://www.sec.gov/Archives/edgar/data/1559720/000119312526449727/d437988dex991.htm) | KPI, strategy, guidance and non-GAAP reconciliations | `sources/2026-q3-ex99-1.htm` | `a113e5eb47d7f983667b0641623e704df90d56f56672a87bf08e93e1766121e1` |
| S10 | [2026 Proxy](https://www.sec.gov/Archives/edgar/data/1559720/000119312526175062/d936646ddef14a.htm) | Voting control, ownership and governance | `sources/2026-proxy.htm` | `b4a797b6d3761febc94d75c0b291720be84718f7419e26a5a0667673419a9452` |
| S11 | [SEC Company Facts](https://data.sec.gov/api/xbrl/companyfacts/CIK0001559720.json) | XBRL cross-check | `sources/sec-companyfacts-2026-11-28.json` | `84c3ff1f4d1c2a59b9ec83e7712f507ba202df8dab48dabd673a7856a5795b28` |
| S12 | [SEC submissions](https://data.sec.gov/submissions/CIK0001559720.json) | Filing identity and accession selection | `sources/sec-submissions-2026-11-28.json` | `a8d45877bfecf79d2c9594cef2b603baa294d0c091627a21385a86675b28698c` |
| S13 | SEC submissions history | Older filing identity history | `sources/sec-submissions-history-2026-11-28.json` | `63e0ba1984034273d1bbd2c0d10b376d99584b7fc0ce92af959b6806302faeb5` |

The annual profile has ten data points for 2016–2025. The 2016 point is public S-1 selected historical data, not an independent Form 10-K, and uses ASC 605. The comparable high-confidence annual series begins in 2017 under ASC 606. Q1, Q2 and Q3 2026 filing URLs are cited in the profile; the local immutable bundle retains the latest Q3 filing and same-cycle exhibit.

## Prior 2026-09-18 latest-report bundle

These immutable artifacts support the earlier `profiles/ABNB.US-2026-09-18.md` and remain part of the source lineage.

| ID | Source | Local artifact | SHA-256 |
| --- | --- | --- | --- |
| P1 | Airbnb Q2 2026 Form 10-Q mirror | `data/filings/ABNB.US/ABNB-2026-Q2-10Q.pdf` | `fde41d6d715e0f3ab09a86d751f31b053ae81433cd715512c8e174461520e941` |
| P2 | Airbnb 2025 Form 10-K PDF mirror | `data/filings/ABNB.US/ABNB-2025-10K.pdf` | `48a78febd054e9a1e8b58207a6f7bf38eb7a2691cfab4acf5b173941c49c3e92` |
| P3 | Airbnb Q2 2026 Shareholder Letter | `data/filings/ABNB.US/Airbnb-Q2-2026-Shareholder-Letter.pdf` | `913155a2c62ffcd038aa42fee57c8ca84d7ac5e26d4fe395240a64100d880961` |

The 2026-09-18 live SEC replay ended in Akamai `SEC 403` responses. That run recorded a `dependency_failure`, not evidence that a filing was absent. The current 2026-11-28 profile instead uses the locally retained SEC HTML and JSON evidence listed above.

## Market, competitor and cross-validation evidence

| ID | Source | Accepted use | Boundary |
| --- | --- | --- | --- |
| M1 | [Reuters 2026-11-05](https://www.reuters.com/business/airbnb-lifts-annual-revenue-growth-forecast-resilient-global-travel-demand-2026-11-05/) | Consensus, after-hours reaction, guidance and AI Lab reporting | Market attribution only; not proof of causality |
| M2 | [Reuters 2026-11-06](https://www.reuters.com/business/airbnb-rises-upbeat-outlook-bucking-broader-industry-caution-2026-11-06/) | Next-day reaction, analyst views and peer forward P/E | Independent attribution, not a controlled causal test |
| M3 | [CNBC ABNB](https://www.cnbc.com/quotes/ABNB) | November price and 52-week high cross-check | Aggregated market data |
| M4 | [StockAnalysis ABNB](https://stockanalysis.com/stocks/abnb/statistics/) | Observation-date market cap and EV cross-check | Aggregated market data |
| M5 | [Booking Holdings 2025 Factsheet](https://www.bookingholdings.com/about/factsheet/) | 2025 room nights, gross travel bookings and alternative-accommodation scale | Competitor first-party data; not directly comparable market share |
| D1 | [User-provided Google Doc](https://docs.google.com/document/d/1d0YUkGDhWzWIGlQ9i80flXQCtC2gjbNM_lvctGxW3bY/edit) | Final cross-validation after independent analysis | Not used as primary factual evidence |

## Material evidence boundaries

- High: SEC filing, same-cycle 8-K exhibit, competitor first-party disclosure, or transparent recomputation.
- Medium: reliable market data, issuer explanation of operating transmission, or a conclusion derived from High inputs.
- Low: stale TAM, market share without a consistent denominator, or option value without disclosed economics.
- Manual review: AI Lab transaction fairness, the outcome and timing of the IRS tax dispute, complete regulatory-history review, and small differences across market-data vendors.
- The 2026Q3 stock-price reaction is evidence that expectations changed, not proof that any single business action caused the move.
- The Google Doc was evaluated as `confirmed | updated | contradicted | unresolved | out of scope`; unsupported figures were not promoted into the main analysis.
