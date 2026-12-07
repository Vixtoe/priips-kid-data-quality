# PRIIPs KID Field Mapping & Data Quality Check

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-Data%20Validation-150458?logo=pandas&logoColor=white)
![Jira](https://img.shields.io/badge/Jira-Kanban%20Backlog-0052CC?logo=jira&logoColor=white)
![Confluence](https://img.shields.io/badge/Confluence-Documentation-172B4D?logo=confluence&logoColor=white)
![Regulation](https://img.shields.io/badge/EU%20PRIIPs-1286%2F2014%20%7C%202017%2F653-003399)
![Status](https://img.shields.io/badge/Status-Portfolio%20Prototype-2ea44f)

## Project overview

This project compares two public PRIIPs Key Information Documents (KIDs): an equity ETF (ISIN `IE00BF2B0K52`, Franklin EM Multi-Factor Equity UCITS ETF) and a credit bond fund (ISIN `IE00BF7MPY22`, Vanguard Global Credit Bond Fund). It covers a field inventory, a target schema mapping, a full 41-field data dictionary, a `pandas` data-quality and governance script (`dq_check.py`), exported JSON/CSV/Markdown reports, known-gaps and next-rules documentation, and a product backlog.

## Business context

This project explores how pre-contractual retail fund disclosure data is structured and validated under PRIIPs rules: Article 8 of Regulation (EU) No 1286/2014 (the KID requirements) and Delegated Regulation (EU) 2017/653 (the detailed content and presentation rules, including the Annex I template). It is a portfolio prototype, not a production system.

## Repository structure

* `README.md`: project summary, run instructions, findings, limitations, and next steps
* `requirements.md`: KID purpose, target audience, core sections, and sample user stories
* `field_inventory.md`: section, field name, raw value, data type, and completeness notes for both KIDs
* `data_mapping.md`: target schema, transformations, and validation rules (41 fields)
* `data_dictionary.md`: full 41-field target schema reference (41 implemented, 0 unmapped) with governance domains, formats, lineage notes, and mandatory/optional status
* `dq_check.py`: `pandas` script for 41-field governance checks across `completeness`, `validity_format`, and `mapping_coverage`, cost reconciliation, scenario chronology, external CSV/JSON loading (`--input-file`), and report export (`--output-dir`)
* `KNOWN_GAPS_AND_NEXT_RULES.md`: summary of passes, failures, warnings, conditional/not-applicable items, completed upgrades, and stakeholder check-ins
* `backlog.md`: user stories with acceptance criteria and status
* `dq_summary.json`: exported JSON summary of schema coverage, dimension counts, fund counts, and findings
* `dq_issues.csv`: exported CSV of flagged `fail` and `warning` items with `source_document_id`
* `dq_report.md`: exported Markdown governance report
* `confluence_requirements.png`: screenshot of the published Requirements page in Confluence
* `jira_board.png`: screenshot of the PRIIPs KID Validation Kanban board in Jira

## Approach

1. **Field inventory:** Extracted section, field name, raw value, data type, and completeness notes from both source KIDs. Fields the documents do not state are flagged, not filled in.
2. **Data mapping & dictionary:** Defined a target schema of 41 fields across identity, governance, dates, SFDR/currency, risk/horizon, performance scenarios, costs, strategy/benchmark, depositary, and complaints contact.
3. **Data-quality & governance check:** `dq_check.py` evaluates all 41 fields across `completeness`, `validity_format`, and `mapping_coverage`, checks scenario chronology and cost reconciliation (`ongoing_management_cost_pct + transaction_cost_pct` vs. `reduction_in_yield_pct`), separates conditional/non-applicable fields (`not_applicable`), and exports JSON, CSV, and Markdown reports.
4. **Backlog & gap triage:** Findings, lineage limitations, and stakeholder questions are documented in `KNOWN_GAPS_AND_NEXT_RULES.md` and `backlog.md`.

## Data mapping summary

All **41 target schema fields** are mapped and checked in `dq_check.py` across both funds:

* **Core 18 fields:** `product_name`, `share_class_name`, `isin`, `kid_production_date`, `complexity_warning_text`, `nav_termination_threshold_amount`, `sfdr_classification`, `base_currency_code`, `sri_score`, `recommended_holding_period_years`, `example_investment_amount`, `scenario_annual_return_pct`, `scenario_historical_period`, `total_costs_amount`, `reduction_in_yield_pct`, `ongoing_management_cost_pct`, `transaction_cost_pct`, `fixed_income_metrics`
* **Expanded 23 fields:** `umbrella_fund_name`, `umbrella_registration_number`, `legal_structure_type`, `maturity_status`, `management_company_name`, `manufacturer_website_url`, `manufacturer_phone`, `competent_authority_name`, `authorisation_jurisdiction`, `investment_objective_text`, `investment_policy_summary`, `management_approach`, `benchmark_name`, `income_distribution_policy`, `dealing_frequency_summary`, `target_retail_investor_profile`, `product_availability_summary`, `depositary_name`, `capital_protection_status`, `additional_material_risks`, `compensation_scheme_status`, `minimum_holding_period_years`, `complaints_contact_info`

## Data flow

Each field moves through the same steps, from the source KID to a validation result and report export:

```mermaid
flowchart LR
    A["Source KID (raw text)"] --> B["Field inventory & lineage metadata"]
    B --> C["Normalized record (default or --input-file)"]
    C --> D["41-field target schema & dictionary"]
    D --> E["Governance checks (dq_check.py)"]
    E --> F["Console summary + JSON, CSV, MD reports"]
```

| KID section | Source field (raw) | Transformation | Target field | Governance dimension & check |
| :--- | :--- | :--- | :--- | :--- |
| Risk and holding period | "5 year(s)" | Text converted to integer | `recommended_holding_period_years` | `completeness` + `validity_format` (range check) |
| Performance scenarios | Issuer-reported period text | Parsed pattern & start/end years | `scenario_historical_period` | `completeness` + `validity_format` (chronology & cross-KID check) |
| Costs | Ongoing %, transaction %, RIY % | Sum vs. RIY within `0.10%` | `reduction_in_yield_pct` | `validity_format` (cost reconciliation check) |
| Fund attributes | Currency not stated as a field | Kept as `None` (missing) | `base_currency_code` | `completeness` + `validity_format` (ISO code check) |

**Where lineage is limited:** normalized values are still entered into structured records rather than parsed automatically from PDF/text files. Automated PDF/text extraction and unit tests are listed under Next steps.

## How to run the script

Requires Python 3.9 or later.

1. Install pandas: `pip3 install pandas`
2. Run with built-in records: `python3 dq_check.py`
3. Optional flags: `--input-file <path/to/records.json_or_csv>` and `--output-dir <path>`

## Key findings

Running `dq_check.py` across `IE00BF2B0K52` and `IE00BF7MPY22` across all 41 fields produced **195 pass**, **3 fail**, **2 warning**, **6 not_applicable**, and **0 unmapped** results (**5 total issues** = 3 fails + 2 warnings):

* **Missing fields (`completeness` = `fail`, 3 total — all on `IE00BF7MPY22`):** `sfdr_classification`, `base_currency_code`, and `fixed_income_metrics` (not stated as standalone disclosures/metrics in the Vanguard KID text).
* **Not applicable (`6` total):** `complexity_warning_text`, `nav_termination_threshold_amount`, and `fixed_income_metrics` for `IE00BF2B0K52` (equity ETF); `umbrella_registration_number`, `product_availability_summary`, and `minimum_holding_period_years` for `IE00BF7MPY22`.
* **Inconsistent format (`validity_format` = `warning`, 2 warning rows across the 2 funds):** `scenario_historical_period` uses `Month YYYY - Month YYYY` (`October 2017 - October 2022`) for `IE00BF2B0K52` and `YYYY - YYYY` (`2020 - 2023`) for `IE00BF7MPY22`. Chronology (`start <= end`) and cost reconciliation pass for both funds.
* **Mapping coverage (`mapping_coverage`):** 82 `pass` (41 fields × 2 funds) and 0 `unmapped`.

## Limitations

* The built-in dataset validates these two funds by default (`IE00BF2B0K52` and `IE00BF7MPY22`), though external JSON/CSV files can be passed via `--input-file`.
* Normalized values are structured manually rather than extracted automatically from raw KID PDFs.
* The bond fund's base currency is flagged as missing because the KID does not state it as a standalone field, even though amounts are shown in USD.
* Article 8 of Regulation (EU) No 1286/2014 does not require an SFDR category. The equity KID includes one, so the script checks it, but it is not a mandatory KID field under PRIIPs legislation.
* Regulatory rules should be verified against PRIIPs legislation and each issuer's official KID and prospectus.

## Project tracking

Documentation and backlog items for this prototype are organized in Confluence (**PRIIPs KID Field Mapping**) and Jira (**PRIIPs KID Validation** Kanban board):

![Confluence Requirements Page](confluence_requirements.png)
![Jira Kanban Board](jira_board.png)

## Next steps

* Add automated raw KID text/PDF parsing to replace manual record entry.
* Add automated unit tests (`unittest` / `pytest`) for boundary values, date/chronology parsing, cost reconciliation, and `--input-file` loading.