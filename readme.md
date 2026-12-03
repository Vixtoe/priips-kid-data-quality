# PRIIPs KID Data Mapping and Validation

## Project overview
This portfolio project compares two public PRIIPs Key Information Documents (KIDs)—an equity ETF (`IE00BF2B0K52`, Franklin EM Multi-Factor Equity UCITS ETF) and a credit bond fund (`IE00BF7MPY22`, Vanguard Global Credit Bond Fund)—and provides a field inventory, generic target schema mapping, `pandas` data-quality check, and product backlog.

## Business context
Created for a Regulatory Reporting Intern application in a Luxembourg fund services Data Products team, the project shows how structured profiling, schema mapping, and automated checks support pre-contractual retail fund disclosures under PRIIPs rules (Regulation (EU) No 1286/2014 and Delegated Regulation (EU) 2017/653).

## Approach
1. **Requirements (`requirements.md`):** Documented the KID purpose, retail investor audience, standard sections, and product analyst user stories.
2. **Field Inventory (`field_inventory.md`):** Extracted section, field name, raw value, data type, and completeness notes strictly from both KIDs without inventing data.
3. **Data Mapping (`data_mapping.md`):** Mapped source fields to normalized target schema fields with cleaning transformations and validation rules.
4. **Data-Quality Check (`dq_check.py`):** Built a Python `pandas` script to detect missing/unfound fields, out-of-range or invalid values, and cross-document format inconsistencies.
5. **Backlog (`backlog.md`):** Tracked completed validation stories (`Done`) and planned improvements (`To Do`).

## Data mapping summary
Mapped fields cover product identification (`product_name`, `share_class_name`, `isin`), dates and governance (`kid_production_date`, `complexity_warning_text`, `nav_termination_threshold_amount`), fund attributes (`sfdr_classification`, `base_currency_code`), risk and holding periods (`sri_score`, `recommended_holding_period_years`, `example_investment_amount`), performance scenarios (`scenario_annual_return_pct`, `scenario_historical_period`), and costs (`total_costs_amount`, `reduction_in_yield_pct`, `ongoing_management_cost_pct`, `transaction_cost_pct`).

## How to run the script
1. Install `pandas`: `pip install pandas`
2. Run the script from the project folder: `python dq_check.py`

## Key findings
* **Missing / unfound items:** Neither KID provides numeric duration, yield to maturity, or credit score metrics; `IE00BF2B0K52` lacks a complexity warning and NAV termination threshold, while `IE00BF7MPY22` lacks an explicit SFDR category and standalone base currency code.
* **Format differences:** Historical scenario periods appear as `Month YYYY - Month YYYY` in `IE00BF2B0K52` versus `YYYY - YYYY` in `IE00BF7MPY22`, and recommended holding periods differ (`5 year(s)` vs. `3 years`).

## Limitations
* Records are defined in code from two KIDs rather than parsed automatically from PDFs or external CSV/JSON files.
* Regulatory requirements should always be verified directly against PRIIPs legislation and each issuer's KID and prospectus.

## Next steps
* Load KID records from an external CSV/JSON file and export validation reports to CSV/JSON.
* Add automated unit tests for boundary values, date validation, and cross-fund format checks.