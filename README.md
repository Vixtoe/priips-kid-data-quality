# PRIIPs KID Field Mapping & Data Quality Check

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-Data%20Validation-150458?logo=pandas&logoColor=white)
![Regulation](https://img.shields.io/badge/EU%20PRIIPs-1286%2F2014%20%7C%202017%2F653-003399)
![Status](https://img.shields.io/badge/Status-Portfolio%20Prototype-2ea44f)

## Project overview

This project compares two public PRIIPs Key Information Documents (KIDs): an equity ETF (ISIN `[verify]`, Franklin EM Multi-Factor Equity UCITS ETF) and a credit bond fund (ISIN `[verify]`, Vanguard Global Credit Bond Fund). It covers a field inventory, a generic target schema mapping, a `pandas` data-quality script, and a product backlog.

## Business context

This project explores how pre-contractual retail fund disclosure data is structured and validated under PRIIPs rules (Regulation (EU) No 1286/2014 and Delegated Regulation (EU) 2017/653). It is a portfolio prototype, not a production system.

## Repository structure

- `README.md`: project summary, run instructions, findings, limitations, and roadmap
- `requirements.md`: KID purpose, target audience, core sections, and sample user stories
- `field_inventory.md`: section, field name, raw value, data type, and completeness notes for both KIDs
- `data_mapping.md`: target schema mappings, cleaning transformations, and validation rules
- `dq_check.py`: `pandas` script for completeness, range and format, and cross-document consistency checks
- `backlog.md`: user stories with acceptance criteria and status (`Done` or `To Do`)

## Approach

1. **Field inventory:** Extracted section, field name, raw value, data type, and completeness notes directly from both source KIDs. No values were inferred.
2. **Data mapping:** Mapped source fields to a normalized target schema, with cleaning transformations and validation rules.
3. **Data-quality check:** `dq_check.py` detects missing fields, out-of-range or invalid values, and cross-document format inconsistencies. It prints a summary count table and a detailed issue list.
4. **Backlog:** Completed checks are marked `Done`. Planned enhancements are marked `To Do`, each with acceptance criteria.

## Data mapping summary

Mapped fields cover:
- **Product identification:** `product_name`, `share_class_name`, `isin`
- **Dates and governance:** `kid_production_date`, `complexity_warning_text`, `nav_termination_threshold_amount`
- **Fund attributes:** `base_currency_code`
- **Risk and holding horizon:** `sri_score`, `recommended_holding_period_years`, `example_investment_amount`
- **Performance scenarios:** `scenario_annual_return_pct`, `scenario_historical_period`
- **Costs:** `total_costs_amount`, `reduction_in_yield_pct`, `ongoing_management_cost_pct`, `transaction_cost_pct`
- **Fixed-income metrics:** applicable to the bond fund only, and marked not applicable for the equity ETF

## How to run the script

1. Install pandas: `pip3 install pandas`
2. From the project folder, run: `python3 dq_check.py`

## Key findings

Running `dq_check.py` produced **6 total issues**: **5 missing fields**, **0 out-of-range values**, and **1 inconsistent format**.

- **Missing fields (5):**
  - Equity ETF (`IE00BF2B0K52`): `complexity_warning_text`, `nav_termination_threshold_amount`
  - Bond fund (`IE00BF7MPY22`): `sfdr_classification`, `base_currency_code`, `fixed_income_metrics`
- **Not applicable (not counted):** `fixed_income_metrics` for the equity ETF, since fixed-income metrics do not apply to equity funds.
- **Inconsistent format (1):** `scenario_historical_period` uses `Month YYYY - Month YYYY` for the equity ETF (`October 2017 - October 2022`) and `YYYY - YYYY` for the bond fund (`2020 - 2023`). This reflects how each issuer reports its scenario periods. The fix could be a normalization step in the pipeline, or a report to the issuer.

## Limitations

- Field definitions are typed into `dq_check.py` from two single-language KIDs. The checks validate these two documents, not any KID in general.
- Fields are not parsed dynamically from PDFs or external files.
- Regulatory rules should be verified against PRIIPs legislation and each issuer's official KID and prospectus.

## Next steps

- Load KID records from an external CSV or JSON file, and export validation reports to disk.
- Add unit tests for boundary values, date parsing, and cross-fund checks.
