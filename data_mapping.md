# Data Mapping Table

| Source field | Target field | Transformation needed | Validation rule |
| :--- | :--- | :--- | :--- |
| Product name / Product / Fund name | `product_name` | Trim whitespace and normalize casing/punctuation | Must be a non-empty string |
| Share class | `share_class_name` | Trim whitespace and standardize label text | Must be a non-empty string |
| ISIN | `isin` | Trim whitespace and convert to uppercase | Must be a 12-character alphanumeric string matching ISO 6166 format (2-letter country code + 9-character NSIN + 1 check digit) |
| Umbrella fund / Legal structure / Vehicle type | `umbrella_vehicle_name` | Extract umbrella fund name and normalize structure classification | Must be a non-empty string; legal/vehicle type must be a valid fund structure category |
| Management company (Manufacturer) | `manufacturer_name` | Trim whitespace and strip parenthetical short names if stored separately | Must be a non-empty string |
| Manufacturer website | `manufacturer_website_url` | Ensure consistent URL scheme (`https://`) and strip trailing slashes | Must be a valid HTTP/HTTPS URL string |
| Manufacturer phone | `manufacturer_phone` | Strip formatting spaces/dashes or standardize international phone string | Must be a non-empty phone string containing digits |
| Competent authority (KID supervision) | `competent_authority_name` | Normalize entity name and strip parenthetical aliases | Must be a non-empty string |
| Authorisation jurisdiction | `authorisation_jurisdiction` | Standardize country/EEA jurisdiction labels | Must be a non-empty jurisdiction value |
| Date of production / KID date | `kid_production_date` | Keep as `DD/MM/YYYY` string | Must be a valid calendar date in `DD/MM/YYYY` format |
| Complexity warning | `complexity_warning_text` | Map absent banner to `NULL` / `"NOT_FOUND"` | Must be a boolean/flag or text string; flag as missing if absent in equity KID |
| Maturity date / Term | `maturity_status` | Normalize free-text term statements into category (`NO_FIXED_MATURITY` vs. dated) | Must be one of a fixed list of term status values (`NO_FIXED_MATURITY`, `FIXED_MATURITY`, `OTHER`) |
| NAV termination threshold | `nav_termination_threshold_amount` | Strip currency prefix (`US$`), word `"million"`, and convert to numeric scale | Must be a non-negative number when present; flag if missing in equity KID |
| Investment objective | `investment_objective_text` | Clean line breaks and extra spaces | Must be a non-empty string |
| Investment policy / Credit quality / Strategy | `investment_policy_summary` | Concatenate or normalize policy, strategy, and asset-class descriptions | Must be a non-empty string |
| Management approach | `management_approach` | Map active/passive wording to controlled category | Must be one of a fixed list of management approach values (`ACTIVE`, `PASSIVE`, `UNSPECIFIED`) |
| SFDR category | `sfdr_classification` | Standardize SFDR article label (`Article 6`, `Article 8`, `Article 9`) or mark missing | Must be a fixed list of SFDR values (`Article 6`, `Article 8`, `Article 9`) or flagged as missing (missing in bond KID) |
| Base currency | `base_currency_code` | Extract 3-letter ISO currency code (e.g., `USD`) | Must be a 3-letter uppercase ISO 4217 currency code (flag if missing/implicit as in bond KID) |
| Benchmark | `benchmark_name` | Clean text and strip parenthetical aliases | Must be a non-empty string or explicitly `NONE` |
| Share class policy / Income treatment | `income_distribution_policy` | Map accumulation/distribution text to controlled category | Must be a fixed list (`ACCUMULATION`, `DISTRIBUTION`, `OTHER`) |
| Dealing / Trading terms | `dealing_frequency_summary` | Clean narrative dealing and holiday/restriction text | Must be a non-empty string |
| Target retail investor profile | `target_retail_investor_profile` | Clean narrative target investor description | Must be a non-empty string |
| Depositary | `depositary_name` | Normalize depositary legal name and branch details | Must be a non-empty string |
| Summary Risk Indicator (SRI) | `sri_score` | Parse integer risk rating from text (`"4 out of 7"` -> `4`) | Must be an integer between `1` and `7` inclusive |
| SRI assumed holding period / Recommended holding period (RHP) | `recommended_holding_period_years` | Parse integer number of years (`"5 year(s)"` -> `5`, `"3 years"` -> `3`) | Must be a positive integer (`> 0`) |
| Capital protection | `capital_protection_flag` | Map protection statements to boolean or controlled category (`NONE`, `PARTIAL`, `FULL`) | Must be one of a fixed list of capital protection categories |
| Other materially relevant risks | `additional_material_risks` | Split or normalize listed risk factors into structured text/list | Must be a non-empty string or list when additional risks are disclosed |
| Example investment amount | `example_investment_amount` | Strip currency symbol/code and spaces (`"10 000 USD"` / `"USD 10,000"` -> `10000`) | Must be a positive number (`> 0`) |
| Stress / Unfavourable / Moderate / Favourable scenario — 1Y & RHP return amount | `scenario_return_amount` | Strip currency labels/spaces and parse numeric value | Must be a non-negative number (`>= 0`) |
| Stress / Unfavourable / Moderate / Favourable scenario — 1Y & RHP average annual return | `scenario_annual_return_pct` | Strip `%` sign and parse decimal percentage (e.g., `"-45.70%"` -> `-45.70`) | Must be a valid numeric percentage within expected bounds (e.g., `-100` to `500`) |
| Unfavourable / Moderate / Favourable scenario period | `scenario_historical_period` | Standardize date range strings (`Month YYYY – Month YYYY` vs. `YYYY – YYYY`) | Must be a valid date or period range; flag inconsistent granularity (`Month-Year` vs. `Year-Year`) between KIDs |
| Compensation / guarantee scheme | `compensation_scheme_status` | Normalize guarantee/compensation disclosures into controlled category | Must be one of a fixed list (`NONE`, `COVERED`, `PARTIAL`, `UNKNOWN`) |
| Total costs — exit after 1Y & RHP | `total_costs_amount` | Strip currency prefix/suffix and spaces to parse numeric amount | Must be a non-negative number (`>= 0`) |
| Annual cost impact (RIY) — exit after 1Y & RHP | `reduction_in_yield_pct` | Strip `%` and trailing text (`" each year"`) to parse numeric percentage | Must be a percentage between `0` and `100` |
| Entry costs / Exit costs / Performance fees — 1Y amount | `cost_component_amount` | Strip currency prefix/suffix and parse numeric amount | Must be a non-negative number (`>= 0`) |
| Management fees & other admin/operating costs — percentage | `ongoing_management_cost_pct` | Strip `%` and parse numeric percentage | Must be a percentage between `0` and `100` |
| Transaction costs — percentage | `transaction_cost_pct` | Strip `%` and parse numeric percentage | Must be a percentage between `0` and `100` |
| Minimum required holding period | `minimum_holding_period_years` | Parse numeric years or map `"None"` / absent value to `NULL` / flag | Must be a non-negative integer or explicitly flagged as missing/not stated |
| Complaints contact details | `complaints_contact_info` | Clean whitespace and separate email/phone/address/URL where possible | Must be a non-empty string |
| Past performance annex URL / Previous performance scenarios annex URL | `regulatory_annex_url` | Trim whitespace and validate URL format | Must be a valid HTTP/HTTPS URL string |
| Specific fixed-income numerical metrics (duration, YTM, credit rating score) | `fixed_income_metrics` | Mark as not applicable for equity KIDs; flag as missing for bond KIDs when not stated | Must be numeric when present; not applicable for equity funds; flag as missing for bond funds |
