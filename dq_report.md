# PRIIPs KID Data Quality Governance Report

- **Funds evaluated:** IE00BF2B0K52, IE00BF7MPY22
- **Schema coverage:** 18 implemented / 23 unmapped (41 total fields)
- **Totals:** 91 pass | 6 fail | 2 warning | 46 unmapped | 8 total issues (fail + warning)

## Counts by Governance Dimension

| Dimension | Pass | Fail | Warning | Unmapped |
| :--- | :---: | :---: | :---: | :---: |
| `completeness` | 30 | 6 | 0 | 0 |
| `validity_format` | 25 | 0 | 2 | 0 |
| `mapping_coverage` | 36 | 0 | 0 | 46 |

## Counts by Fund

| Fund | Pass | Fail | Warning | Unmapped |
| :--- | :---: | :---: | :---: | :---: |
| `IE00BF2B0K52` | 46 | 3 | 1 | 23 |
| `IE00BF7MPY22` | 45 | 3 | 1 | 23 |

## Flagged Items (Fail, Warning, Unmapped)

| Fund | Field | Dimension | Status | Issue Type | Detail |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `IE00BF2B0K52` | `complexity_warning_text` | `completeness` | `fail` | `missing_field` | Field 'complexity_warning_text' is missing or null for IE00BF2B0K52. |
| `IE00BF2B0K52` | `nav_termination_threshold_amount` | `completeness` | `fail` | `missing_field` | Field 'nav_termination_threshold_amount' is missing or null for IE00BF2B0K52. |
| `IE00BF2B0K52` | `fixed_income_metrics` | `completeness` | `fail` | `missing_field` | Field 'fixed_income_metrics' is missing or null for IE00BF2B0K52. |
| `IE00BF2B0K52` | `umbrella_fund_name` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'umbrella_fund_name' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF2B0K52` | `umbrella_registration_number` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'umbrella_registration_number' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF2B0K52` | `legal_structure_type` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'legal_structure_type' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF2B0K52` | `maturity_status` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'maturity_status' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF2B0K52` | `management_company_name` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'management_company_name' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF2B0K52` | `manufacturer_website_url` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'manufacturer_website_url' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF2B0K52` | `manufacturer_phone` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'manufacturer_phone' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF2B0K52` | `competent_authority_name` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'competent_authority_name' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF2B0K52` | `authorisation_jurisdiction` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'authorisation_jurisdiction' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF2B0K52` | `investment_objective_text` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'investment_objective_text' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF2B0K52` | `investment_policy_summary` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'investment_policy_summary' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF2B0K52` | `management_approach` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'management_approach' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF2B0K52` | `benchmark_name` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'benchmark_name' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF2B0K52` | `income_distribution_policy` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'income_distribution_policy' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF2B0K52` | `dealing_frequency_summary` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'dealing_frequency_summary' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF2B0K52` | `target_retail_investor_profile` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'target_retail_investor_profile' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF2B0K52` | `product_availability_summary` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'product_availability_summary' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF2B0K52` | `depositary_name` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'depositary_name' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF2B0K52` | `capital_protection_status` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'capital_protection_status' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF2B0K52` | `additional_material_risks` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'additional_material_risks' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF2B0K52` | `compensation_scheme_status` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'compensation_scheme_status' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF2B0K52` | `minimum_holding_period_years` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'minimum_holding_period_years' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF2B0K52` | `complaints_contact_info` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'complaints_contact_info' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF7MPY22` | `sfdr_classification` | `completeness` | `fail` | `missing_field` | Field 'sfdr_classification' is missing or null for IE00BF7MPY22. |
| `IE00BF7MPY22` | `base_currency_code` | `completeness` | `fail` | `missing_field` | Field 'base_currency_code' is missing or null for IE00BF7MPY22. |
| `IE00BF7MPY22` | `fixed_income_metrics` | `completeness` | `fail` | `missing_field` | Field 'fixed_income_metrics' is missing or null for IE00BF7MPY22. |
| `IE00BF7MPY22` | `umbrella_fund_name` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'umbrella_fund_name' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF7MPY22` | `umbrella_registration_number` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'umbrella_registration_number' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF7MPY22` | `legal_structure_type` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'legal_structure_type' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF7MPY22` | `maturity_status` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'maturity_status' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF7MPY22` | `management_company_name` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'management_company_name' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF7MPY22` | `manufacturer_website_url` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'manufacturer_website_url' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF7MPY22` | `manufacturer_phone` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'manufacturer_phone' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF7MPY22` | `competent_authority_name` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'competent_authority_name' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF7MPY22` | `authorisation_jurisdiction` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'authorisation_jurisdiction' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF7MPY22` | `investment_objective_text` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'investment_objective_text' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF7MPY22` | `investment_policy_summary` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'investment_policy_summary' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF7MPY22` | `management_approach` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'management_approach' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF7MPY22` | `benchmark_name` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'benchmark_name' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF7MPY22` | `income_distribution_policy` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'income_distribution_policy' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF7MPY22` | `dealing_frequency_summary` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'dealing_frequency_summary' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF7MPY22` | `target_retail_investor_profile` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'target_retail_investor_profile' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF7MPY22` | `product_availability_summary` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'product_availability_summary' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF7MPY22` | `depositary_name` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'depositary_name' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF7MPY22` | `capital_protection_status` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'capital_protection_status' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF7MPY22` | `additional_material_risks` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'additional_material_risks' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF7MPY22` | `compensation_scheme_status` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'compensation_scheme_status' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF7MPY22` | `minimum_holding_period_years` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'minimum_holding_period_years' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF7MPY22` | `complaints_contact_info` | `mapping_coverage` | `unmapped` | `unmapped_field` | Field 'complaints_contact_info' is in target schema dictionary but not yet mapped/checked. |
| `IE00BF2B0K52` | `scenario_historical_period` | `validity_format` | `warning` | `inconsistent_format` | Cross-KID format mismatch on scenario_historical_period: patterns observed across funds = {'IE00BF2B0K52': 'MONTH_YEAR_RANGE', 'IE00BF7MPY22': 'YEAR_RANGE'} (this fund = MONTH_YEAR_RANGE). |
| `IE00BF7MPY22` | `scenario_historical_period` | `validity_format` | `warning` | `inconsistent_format` | Cross-KID format mismatch on scenario_historical_period: patterns observed across funds = {'IE00BF2B0K52': 'MONTH_YEAR_RANGE', 'IE00BF7MPY22': 'YEAR_RANGE'} (this fund = YEAR_RANGE). |
