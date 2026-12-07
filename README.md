# PRIIPs KID Field Mapping & Data Quality Check

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-Data%20Validation-150458?logo=pandas&logoColor=white)
![Jira](https://img.shields.io/badge/Jira-Kanban%20Backlog-0052CC?logo=jira&logoColor=white)
![Confluence](https://img.shields.io/badge/Confluence-Documentation-172B4D?logo=confluence&logoColor=white)
![Regulation](https://img.shields.io/badge/EU%20PRIIPs-1286%2F2014%20%7C%202017%2F653-003399)
![Status](https://img.shields.io/badge/Status-Portfolio%20Prototype-2ea44f)

## Project overview

This project compares two public PRIIPs Key Information Documents (KIDs): an equity ETF (ISIN `IE00BF2B0K52`, Franklin EM Multi-Factor Equity UCITS ETF) and a credit bond fund (ISIN `IE00BF7MPY22`, Vanguard Global Credit Bond Fund). It covers a field inventory, a target schema mapping, a 41-field data dictionary, a `pandas` data-quality and governance script, exported reports, known-gaps triage notes, and a product backlog.

## Business context

This project explores how pre-contractual retail fund disclosure data is structured and validated under PRIIPs rules: Article 8 of Regulation (EU) No 1286/2014 (the KID requirements) and Delegated Regulation (EU) 2017/653 (the detailed content and presentation rules, including the Annex I template). It is a portfolio prototype, not a production system.

## Repository structure

- `README.md`: project summary, run instructions, findings, limitations, and next steps
- `requirements.md`: KID purpose, target audience, core sections, and sample user stories
- `field_inventory.md`: section, field name, raw value, data type, and completeness notes for both KIDs
- `data_mapping.md`: target schema, transformations, and validation rules (41 fields)
- `data_dictionary.md`: full 41-field target schema reference (18 implemented, 23 unmapped) with governance domains, formats, lineage notes, and mandatory/optional status
- `dq_check.py`: `pandas` script for governance checks across `completeness`, `validity_format`, and `mapping_coverage`, plus report export
- `KNOWN_GAPS_AND_NEXT_RULES.md`: summary of passes, failures, warnings, unmapped fields, next rules, lineage metadata, and stakeholder check-ins
- `backlog.md`: user stories with acceptance criteria and status (`Done` or `To Do`)
- `dq_summary.json`: exported JSON summary of schema coverage, dimension counts, fund counts, and findings
- `dq_issues.csv`: exported CSV of flagged `fail`, `warning`, and `unmapped` items
- `dq_report.md`: exported Markdown governance report
- `confluence_requirements.png`: screenshot of the published Requirements page in Confluence
- `jira_board.png`: screenshot of the PRIIPs KID Validation Kanban board in Jira

## Approach

1. **Field inventory:** Extracted section, field name, raw value, data type, and completeness notes from both source KIDs. Fields the documents do not state are flagged, not filled in.
2. **Data mapping & dictionary:** Defined a target schema of 41 fields, with source fields, transformations, validation rules, and governance metadata.
3. **Data-quality & governance check:** `dq_check.py` evaluates `completeness`, `validity_format`, and `mapping_coverage` for both funds across the 41-field schema (18 implemented fields actively checked, 23 pending fields tracked as unmapped), prints a summary to the console, and writes JSON, CSV, and Markdown reports (`dq_summary.json`, `dq_issues.csv`, and `dq_report.md`) to the output directory (`reports/` by default).
4. **Backlog & gap triage:** Implemented checks are marked `Done`. Planned enhancements and governance follow-ups are tracked in `backlog.md` and `KNOWN_GAPS_AND_NEXT_RULES.md`.

## Data mapping summary

The validation script covers 18 implemented target schema fields across both funds:
- **Product identification:** `product_name`, `share_class_name`, `isin`
- **Dates and governance:** `kid_production_date`, `complexity_warning_text`, `nav_termination_threshold_amount`
- **Fund attributes:** `sfdr_classification`, `base_currency_code`
- **Risk and holding horizon:** `sri_score`, `recommended_holding_period_years`, `example_investment_amount`
- **Performance scenarios:** `scenario_annual_return_pct`, `scenario_historical_period`
- **Costs:** `total_costs_amount`, `reduction_in_yield_pct`, `ongoing_management_cost_pct`, `transaction_cost_pct`
- **Fixed-income metrics:** `fixed_income_metrics` (no explicit numerical fixed-income metric printed in either KID record)

The remaining 23 target schema fields—such as umbrella fund details, manufacturer contacts, competent authority/jurisdiction, investment strategy/benchmark, depositary, and complaints contact info—are documented in `data_dictionary.md` and `data_mapping.md` and tracked as `unmapped` in `mapping_coverage`.

## Data flow

Each field moves through the same steps, from the source KID to a validation result and report export:

```mermaid
flowchart LR
    A["Source KID (raw text)"] --> B["Field inventory (field_inventory.md)"]
    B --> C["Normalization (entered by hand)"]
    C --> D["Target schema & dictionary (41 fields)"]
    D --> E["Governance checks (dq_check.py)"]
    E --> F["Console summary + JSON, CSV, MD reports"]
```

| KID section | Source field (raw) | Transformation | Target field | Governance dimension & check |
|---|---|---|---|---|
| Risk and holding period | "5 year(s)" | Text converted to integer | `recommended_holding_period_years` | `completeness` + `validity_format` (range check) |
| Performance scenarios | Issuer-reported period text | None (kept as stated) | `scenario_historical_period` | `completeness` + `validity_format` (pattern & cross-KID check) |
| Fund attributes | Currency not stated as a field | None (value missing) | `base_currency_code` | `completeness` + `validity_format` (ISO code check) |
| Governance | Complexity warning (equity ETF) | None (value missing) | `complexity_warning_text` | `completeness` + `validity_format` |

**Where lineage is limited:** normalized values are entered by hand rather than parsed from the raw text, so the transformation step is not automated. Parsing raw KID strings and adding source-document provenance metadata are planned next steps.

## How to run the script

Requires Python 3.9 or later.

1. Install pandas: `pip3 install pandas`
2. From the project folder, run: `python3 dq_check.py` (optional: `--output-dir <path>`)

## Key findings

Running `dq_check.py` across `IE00BF2B0K52` and `IE00BF7MPY22` produced **91 pass**, **6 fail**, **2 warning**, and **46 unmapped** results (**8 total issues** = 6 fails + 2 warnings):

- **Missing fields (`completeness` = `fail`, 6 total):**
  - Equity ETF (`IE00BF2B0K52`): `complexity_warning_text`, `nav_termination_threshold_amount`, `fixed_income_metrics`
  - Bond fund (`IE00BF7MPY22`): `sfdr_classification`, `base_currency_code`, `fixed_income_metrics`
- **Asset-class & disclosure context:** The bond KID explicitly includes a complexity warning and a `US$100 million` NAV termination threshold, while the equity KID explicitly states `Article 6` under SFDR and `US dollar (USD)` as base currency. Neither KID states a standalone numerical fixed-income metric (`fixed_income_metrics`), and the bond KID does not state an SFDR classification or a standalone base currency label.
- **Inconsistent format (`validity_format` = `warning`, 2 warning records across the 2 funds):** `scenario_historical_period` uses `Month YYYY - Month YYYY` (`October 2017 - October 2022`) for `IE00BF2B0K52` and `YYYY - YYYY` (`2020 - 2023`) for `IE00BF7MPY22`.
- **Mapping coverage (`mapping_coverage`):** 36 `pass` (18 implemented fields × 2 funds) and 46 `unmapped` (23 pending fields × 2 funds).

## Limitations

- The checks validate these two documents by default, not any KID in general. Field definitions are typed into `dq_check.py`.
- Normalized values were entered by hand from the raw KID text (for example, `"5 year(s)"` becomes `5`). The script validates the normalized values rather than parsing raw strings automatically.
- The bond fund's base currency is flagged as missing because the KID does not state it as a standalone field, even though amounts are shown in USD.
- Article 8 of Regulation (EU) No 1286/2014 does not require an SFDR category. The equity KID includes one, so the script checks it, but it is not a mandatory KID field under PRIIPs legislation.
- Regulatory rules should be verified against PRIIPs legislation and each issuer's official KID and prospectus.

## Project tracking

Documentation and backlog items for this prototype are organized in Confluence (**PRIIPs KID Field Mapping**) and Jira (**PRIIPs KID Validation** Kanban board, with `US-01` to `US-05` in **Done** and `US-06` to `US-07` in **To Do**):

![Confluence Requirements Page](confluence_requirements.png)
![Jira Kanban Board](jira_board.png)

## Next steps

- Add cost-reconciliation and scenario-chronology validation rules, plus asset-class applicability flags.
- Add source lineage metadata (`source_document_id`, `kid_language`, `source_section`, `extracted_at_utc`) and support external CSV/JSON input files.
- Implement validation rules for high-priority unmapped schema fields and add unit tests.