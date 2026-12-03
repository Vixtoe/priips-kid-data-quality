# PRIIPs KID Field Mapping and Data Quality Check

## Project overview
This project compares two public PRIIPs Key Information Documents (KIDs)—an equity ETF (`IE00BF2B0K52`, Franklin EM Multi-Factor Equity UCITS ETF) and a credit bond fund (`IE00BF7MPY22`, Vanguard Global Credit Bond Fund)—through a field inventory, generic target schema mapping, `pandas` data-quality script, and product backlog.

## Business context
Created for a Regulatory Reporting Intern application in a Luxembourg fund services Data Products team, this project demonstrates structured data profiling, schema standardization, and issue reporting for retail investment disclosures under PRIIPs rules (Regulation (EU) No 1286/2014 and Delegated Regulation (EU) 2017/653).

## Approach
1. **Field Inventory:** Extracted section, field name, raw value, data type, and completeness notes strictly from both source KIDs without inventing values.
2. **Data Mapping:** Mapped source fields to normalized target schema fields with cleaning transformations and validation rules.
3. **Data-Quality Check:** Built a `pandas` script (`dq_check.py`) to detect missing fields, out-of-range or invalid values, and cross-document format inconsistencies, printing a summary count table and detailed issue list.
4. **Backlog:** Tracked completed validation work (`Done`) and planned improvements (`To Do`) as user stories with acceptance criteria.

## Data mapping summary
Mapped fields cover product identification (`product_name`, `share_class_name`, `isin`), dates and governance (`kid_production_date`, `complexity_warning_text`, `nav_termination_threshold_amount`), fund attributes (`sfdr_classification`, `base_currency_code`), risk and holding horizon (`sri_score`, `recommended_holding_period_years`, `example_investment_amount`), performance scenarios (`scenario_annual_return_pct`, `scenario_historical_period`), and costs (`total_costs_amount`, `reduction_in_yield_pct`, `ongoing_management_cost_pct`, `transaction_cost_pct`).

## How to run the script
1. Install `pandas`: `pip3 install pandas`
2. Navigate to the project folder (`cd ~/Desktop/priips-kid-data-quality`) and run: `python3 dq_check.py`

## Key findings
Running `dq_check.py` identified **7 total issues** (**6 missing fields**, **0 out-of-range values**, **1 inconsistent format**):
* **Missing fields (6):** `complexity_warning_text`, `nav_termination_threshold_amount`, and `fixed_income_metrics` in `IE00BF2B0K52`; `sfdr_classification`, `base_currency_code`, and `fixed_income_metrics` in `IE00BF7MPY22`.
* **Inconsistent format (1):** `scenario_historical_period` uses `October 2017 - October 2022` (`Month YYYY - Month YYYY`) in `IE00BF2B0K52` versus `2020 - 2023` (`YYYY - YYYY`) in `IE00BF7MPY22`.

## Limitations
* Field records are currently stored inside `dq_check.py` from two single-language KIDs rather than parsed dynamically from PDFs or external CSV/JSON files.
* Regulatory interpretations should be verified directly against PRIIPs legislation and each issuer's official KID and prospectus.

## Next steps
* Load KID records from an external CSV/JSON file and export validation outputs to CSV/JSON.
* Add automated unit tests for boundary values, date parsing, and cross-fund checks.
