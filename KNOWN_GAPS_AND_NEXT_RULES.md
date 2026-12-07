# Known Gaps and Next Quality Rules

## Current Findings Across `IE00BF2B0K52` and `IE00BF7MPY22`

### 1. What Passed (`pass`)
* **Completeness (Implemented Fields):** 15 of 18 implemented fields per fund (`30` total passes across both KIDs) are non-null and populated:
  * `IE00BF2B0K52` (Franklin EM Multi-Factor Equity UCITS ETF): `product_name`, `share_class_name`, `isin`, `kid_production_date`, `sfdr_classification`, `base_currency_code`, `sri_score`, `recommended_holding_period_years`, `example_investment_amount`, `scenario_annual_return_pct`, `scenario_historical_period`, `total_costs_amount`, `reduction_in_yield_pct`, `ongoing_management_cost_pct`, and `transaction_cost_pct`.
  * `IE00BF7MPY22` (Vanguard Global Credit Bond Fund): `product_name`, `share_class_name`, `isin`, `kid_production_date`, `complexity_warning_text`, `nav_termination_threshold_amount`, `sri_score`, `recommended_holding_period_years`, `example_investment_amount`, `scenario_annual_return_pct`, `scenario_historical_period`, `total_costs_amount`, `reduction_in_yield_pct`, `ongoing_management_cost_pct`, and `transaction_cost_pct`.
* **Validity & Format (`pass`):** `25` field-level checks passed range, allowed-value, calendar date, currency code, and ISIN format checks with `0` `validity_format` failures.
* **Mapping Coverage (`pass`):** All `18` implemented target schema fields per fund (`36` total) are mapped and actively checked in `dq_check.py`.

### 2. What Failed or Triggered Warnings (`fail` / `warning`)
* **Missing Fields (`completeness` = `fail`, `issue_type` = `missing_field` — 6 total):**
  * `IE00BF2B0K52` (`3` missing): `complexity_warning_text`, `nav_termination_threshold_amount`, and `fixed_income_metrics`.
  * `IE00BF7MPY22` (`3` missing): `sfdr_classification`, `base_currency_code`, and `fixed_income_metrics`.
  * **Asset-class & disclosure context:** `IE00BF7MPY22` is a bond fund that explicitly states a complexity warning and a `US$100 million` NAV termination threshold, whereas `IE00BF2B0K52` is an equity ETF that explicitly states `Article 6` under SFDR and `US dollar (USD)` as base currency. Neither KID prints standalone numerical fixed-income metrics (`fixed_income_metrics`), and `IE00BF7MPY22` does not state an SFDR article or a standalone base currency label in its KID text.
* **Cross-KID Format Inconsistency (`validity_format` = `warning`, `issue_type` = `inconsistent_format` — 2 warning records across the 2 funds):**
  * `scenario_historical_period` uses `October 2017 - October 2022` (`MONTH_YEAR_RANGE`) in `IE00BF2B0K52` versus `2020 - 2023` (`YEAR_RANGE`) in `IE00BF7MPY22`.
  * **Warning granularity note:** Because `dq_check.py` records one `warning` finding per evaluated fund when a cross-fund rule triggers, this single cross-KID rule produces `1` warning for `IE00BF2B0K52` and `1` warning for `IE00BF7MPY22` (`2` warning rows total in `reports/dq_issues.csv`).

### 3. What Remains Unmapped (`unmapped`)
* **23 Target Schema Fields per Fund (`46` unmapped checks across both KIDs):** `umbrella_fund_name`, `umbrella_registration_number`, `legal_structure_type`, `maturity_status`, `management_company_name`, `manufacturer_website_url`, `manufacturer_phone`, `competent_authority_name`, `authorisation_jurisdiction`, `investment_objective_text`, `investment_policy_summary`, `management_approach`, `benchmark_name`, `income_distribution_policy`, `dealing_frequency_summary`, `target_retail_investor_profile`, `product_availability_summary`, `depositary_name`, `capital_protection_status`, `additional_material_risks`, `compensation_scheme_status`, `minimum_holding_period_years`, and `complaints_contact_info` are documented in `data_dictionary.md` and pending rule implementation in `dq_check.py`.

---

## Prioritized Next Steps

### Practical Next Quality Rules
1. **Scenario Period Granularity & Chronology Rule:** Parse start/end dates or years in `scenario_historical_period` to verify chronological ordering (`start <= end`) and distinguish date-granularity differences across KIDs.
2. **Cost Reconciliation Rule:** Check that `ongoing_management_cost_pct + transaction_cost_pct` aligns with `reduction_in_yield_pct` within rounding tolerance and matches the 1-year monetary cost on the `10,000` benchmark investment.
3. **Asset-Class Applicability Rule:** Separate structurally non-applicable fields (such as `fixed_income_metrics` on an equity ETF) from true missing disclosures using explicit applicability metadata.
4. **Onboard High-Priority Unmapped Fields:** Add validation checks first for `management_company_name`, `competent_authority_name`, `authorisation_jurisdiction`, `management_approach`, `benchmark_name`, and `depositary_name`.

### Metadata & Lineage Additions
* **Source Provenance Metadata:** Add `source_document_id`, `kid_language`, `source_section`, `page_or_table_ref`, and `extracted_at_utc` to input records so every issue in `reports/dq_issues.csv` traces back to its exact KID source.
* **Applicability Tagging:** Add an `applicability` attribute (`mandatory`, `conditional_asset_class`, `conditional_disclosure`) to each record.

### Data Steward & Product Owner Check-Ins
* **Regulatory & Data Steward (`sfdr_classification` & `base_currency_code` on `IE00BF7MPY22`):** Confirm whether missing KID fields should be enriched from fund reference/master data or reported strictly as KID disclosure gaps.
* **Product Owner (`complexity_warning_text` & `nav_termination_threshold_amount`):** Confirm how conditional/absent disclosures should be labeled in governance dashboards (`fail` vs. `not_applicable`).
* **Data Engineering Lead (`scenario_historical_period` standardization):** Decide whether downstream consumers expect raw period text alongside parsed `period_start` and `period_end` fields.