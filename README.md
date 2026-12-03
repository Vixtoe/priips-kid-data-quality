# PRIIPs KID Field Mapping & Data Quality Check

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-Data%20Validation-150458?logo=pandas&logoColor=white)
![Regulation](https://img.shields.io/badge/EU%20PRIIPs-1286%2F2014%20%7C%202017%2F653-003399)
![Status](https://img.shields.io/badge/Status-Portfolio%20Prototype-2ea44f)

## Project overview
This project compares two public PRIIPs Key Information Documents (KIDs)—an equity ETF (`IE00BF2B0K52`, Franklin EM Multi-Factor Equity UCITS ETF) and a credit bond fund (`IE00BF7MPY22`, Vanguard Global Credit Bond Fund)—through a field inventory, generic target schema mapping, `pandas` data-quality script, and product backlog.

## Business context
Built for a Regulatory Reporting Intern application in a Luxembourg fund services Data Products team, this project demonstrates structured data profiling, schema standardization, and issue reporting across pre-contractual retail fund disclosures under PRIIPs rules (Regulation (EU) No 1286/2014 and Delegated Regulation (EU) 2017/653).

## Repository structure
- `README.md` — Project summary, run instructions, validation findings, limitations, and roadmap.
- `requirements.md` — PRIIPs KID purpose, target audience, core sections, and sample product user stories.
- `field_inventory.md` — Extracted section, field name, raw value, data type, and completeness notes for both KIDs.
- `data_mapping.md` — Target schema mappings, cleaning transformations, and validation rules.
- `dq_check.py` — `pandas` script that runs completeness, range/format, and cross-document consistency checks.
- `backlog.md` — Jira-style user stories with acceptance criteria and completion status (`Done` vs. `To Do`)[cite: 9, 10].

## Approach
1. **Field Inventory:** Extracted section, field name, raw value, data type, and completeness notes strictly from both source KIDs without inventing data[cite: 9, 10].
2. **Data Mapping:** Mapped source fields to normalized target schema fields with cleaning transformations and validation rules[cite: 9, 10].
3. **Data-Quality Check:** Built a `pandas` script (`dq_check.py`) to detect missing fields, out-of-range or invalid values, and cross-document format inconsistencies, outputting a summary count table and detailed issue list[cite: 9, 10].
4. **Backlog:** Tracked completed validation features (`Done`) and planned enhancements (`To Do`) as user stories with acceptance criteria[cite: 9, 10].

## Data mapping summary
Mapped fields cover product identification (`product_name`, `share_class_name`, `isin`), dates and governance (`kid_production_date`, `complexity_warning_text`, `nav_termination_threshold_amount`), fund attributes (`sfdr_classification`, `base_currency_code`), risk and holding horizon (`sri_score`, `recommended_holding_period_years`, `example_investment_amount`), performance scenarios (`scenario_annual_return_pct`, `scenario_historical_period`), and costs (`total_costs_amount`, `reduction_in_yield_pct`, `ongoing_management_cost_pct`, `transaction_cost_pct`)[cite: 9, 10].

## How to run the script
1. Install `pandas`:
   ```bash
   pip3 install pandas
