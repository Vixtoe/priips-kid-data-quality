# PRIIPs KID Target Schema Data Dictionary

## Coverage Summary

| Metric | Count | Notes |
| :--- | :---: | :--- |
| **Total Target Schema Fields** | **41** | Standardized PRIIPs KID data product target schema |
| **Implemented / Actively Checked Fields** | **18** | Included in `dq_check.py` record builder and validation checks |
| **Unmapped / Pending Fields** | **23** | Defined in schema & inventory; pending ingestion/validation rules |
| **Mandatory Fields (Core Regulatory / Schema)** | **32** | Required for complete PRIIPs KID profiling & reporting |
| **Optional / Conditional Fields** | **9** | Conditional on fund features (e.g., complexity warning, NAV termination, fixed-income metrics, minimum holding period) |

---

## Implemented / Checked Target Schema Fields (18 Fields)

| # | Field Name | Governance Domain / Category | Business Meaning | Expected Data Type & Format | Source / Lineage Notes | Mandatory vs. Optional |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `product_name` | Product & Fund Identity | Official name of the PRIIP / sub-fund | `string` (non-empty) | Equity KID: *Product name*; Bond KID: *Product / Fund name* | Mandatory |
| 2 | `share_class_name` | Product & Fund Identity | Specific share class designation or label | `string` (non-empty) | Equity KID: *Share class* (`Class SINGLCLASS`); Bond KID: *Share class* (`Institutional Plus USD Hedged Accumulation Shares`) | Mandatory |
| 3 | `isin` | Product & Fund Identity | 12-character international securities identifier | `string` (`^[A-Z]{2}[A-Z0-9]{9}[0-9]$`) | Both KIDs: *ISIN* (`IE00BF2B0K52`, `IE00BF7MPY22`) | Mandatory |
| 4 | `kid_production_date` | Regulatory Governance & Dates | Date the KID was produced or last revised | `date` (`DD/MM/YYYY`, valid calendar date) | Equity KID: *Date of Production of the KID* (`06/10/2025`); Bond KID: *Date of KID* (`29/09/2026`) | Mandatory |
| 5 | `complexity_warning_text` | Regulatory Governance & Warnings | Mandatory PRIIPs complexity warning text when product is not simple | `string` (nullable / conditional) | Bond KID: *Complexity warning* (present); Equity KID: not displayed (`None` / missing) | Optional (Conditional) |
| 6 | `nav_termination_threshold_amount` | Fund Terms & Liquidity | Net Asset Value threshold below which fund may be terminated | `number` (`>= 0`, numeric USD scale) | Bond KID: *Term / NAV termination threshold* (`US$100 million` -> `100000000.0`); Equity KID: not stated (`None` / missing) | Optional (Conditional) |
| 7 | `sfdr_classification` | Sustainability & ESG Disclosure | EU SFDR product classification (`Article 6`, `Article 8`, `Article 9`) | `string` (`Article 6` \| `Article 8` \| `Article 9`) | Equity KID: *SFDR category* (`Article 6`); Bond KID: not stated (`None` / missing) | Mandatory |
| 8 | `base_currency_code` | Fund Attributes & Currency | Fund base currency as 3-letter ISO 4217 code | `string` (`^[A-Z]{3}$`) | Equity KID: *Base currency* (`US dollar (USD)` -> `USD`); Bond KID: not explicitly stated (`None` / missing) | Mandatory |
| 9 | `sri_score` | Risk & Return Profile | PRIIPs Summary Risk Indicator on a 1 to 7 scale | `integer` (`1..7` inclusive) | Both KIDs: *Summary Risk Indicator (SRI)* (`4` for equity ETF; `3` for bond fund) | Mandatory |
| 10 | `recommended_holding_period_years` | Risk, Horizon & Holding Period | Recommended holding period (RHP) in years | `integer` (`> 0`) | Equity KID: *5 year(s)* -> `5`; Bond KID: *3 years* -> `3` | Mandatory |
| 11 | `example_investment_amount` | Risk, Horizon & Performance | Standardized benchmark investment amount used in KID tables | `number` (`> 0`, numeric USD) | Equity KID: *10 000 USD* -> `10000.0`; Bond KID: *USD 10,000* -> `10000.0` | Mandatory |
| 12 | `scenario_annual_return_pct` | Performance Scenarios | Annualized percentage return under performance scenarios | `number` (`-100.0` to `500.0` pct) | Equity KID: *Stress 1Y* (`-45.70%`); Bond KID: *Stress 1Y* (`-19.70%`) | Mandatory |
| 13 | `scenario_historical_period` | Performance Scenarios | Historical period over which scenario performance occurred | `string` (period range; flag format mismatch across funds) | Equity KID: *October 2017 - October 2022* (`Month YYYY - Month YYYY`); Bond KID: *2020 - 2023* (`YYYY - YYYY`) | Mandatory |
| 14 | `total_costs_amount` | Costs & Charges (PRIIPs) | Total estimated costs in currency units over holding/exit horizon | `number` (`>= 0`, numeric USD) | Equity KID: *53 USD* (1Y) -> `53.0`; Bond KID: *USD 41* (1Y) -> `41.0` | Mandatory |
| 15 | `reduction_in_yield_pct` | Costs & Charges (PRIIPs) | Annual cost impact / Reduction in Yield (RIY) percentage | `number` (`0.0` to `100.0` pct) | Equity KID: *0.5%* -> `0.5`; Bond KID: *0.4%* -> `0.4` | Mandatory |
| 16 | `ongoing_management_cost_pct` | Costs & Charges (PRIIPs) | Annual management fees and other administrative/operating costs (%) | `number` (`0.0` to `100.0` pct) | Equity KID: *0.30%* -> `0.3`; Bond KID: *0.20%* -> `0.2` | Mandatory |
| 17 | `transaction_cost_pct` | Costs & Charges (PRIIPs) | Estimated annual portfolio transaction costs (%) | `number` (`0.0` to `100.0` pct) | Equity KID: *0.23%* -> `0.23`; Bond KID: *0.21%* -> `0.21` | Mandatory |
| 18 | `fixed_income_metrics` | Asset-Class Specific Metrics | Numerical fixed-income metrics (duration, YTM, credit score) | `number` (nullable / asset-class conditional) | Both KIDs: no explicit numerical duration/YTM/credit score in KID text (`None` / missing) | Optional (Conditional) |

---

## Unmapped / Pending Target Schema Fields (23 Fields)

| # | Field Name | Governance Domain / Category | Business Meaning | Expected Data Type & Format | Source / Lineage Notes | Mandatory vs. Optional |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| 19 | `umbrella_fund_name` | Product & Fund Identity | Name of the legal umbrella fund or ICAV/PLC | `string` (non-empty) | Equity KID: *Franklin Templeton ICAV*; Bond KID: *Vanguard Investment Series plc ("VIS")* | Mandatory |
| 20 | `umbrella_registration_number` | Product & Fund Identity | Statutory registration number of umbrella entity | `string` (alphanumeric) | Equity KID: *C167746*; Bond KID: not separately stated in KID | Optional (Conditional) |
| 21 | `legal_structure_type` | Product & Fund Identity | Legal structure / UCITS sub-fund classification | `string` (controlled category) | Equity KID: *UCITS sub-fund with segregated liability*; Bond KID: *Irish UCITS sub-fund* | Mandatory |
| 22 | `maturity_status` | Fund Terms & Liquidity | Indicates whether product has a fixed maturity date | `string` (`NO_FIXED_MATURITY` \| `FIXED_MATURITY` \| `OTHER`) | Equity KID: *No maturity date*; Bond KID: *No fixed maturity date* | Mandatory |
| 23 | `management_company_name` | Regulatory Governance & Entities | PRIIP manufacturer / management company legal name | `string` (non-empty) | Equity KID: *Franklin Templeton International Services S.à r.l. ("FTIS")*; Bond KID: *Vanguard Group (Ireland) Limited ("VGIL")* | Mandatory |
| 24 | `manufacturer_website_url` | Regulatory Governance & Entities | Official website of the PRIIP manufacturer | `string` (valid URL) | Equity KID: *www.franklintempleton.lu*; Bond KID: *https://global.vanguard.com* | Mandatory |
| 25 | `manufacturer_phone` | Regulatory Governance & Entities | Contact telephone number for manufacturer/information | `string` (phone string) | Equity KID: *(+352) 46 66 67-1*; Bond KID: *+44 207 489 4305* | Mandatory |
| 26 | `competent_authority_name` | Regulatory Governance & Supervision | Supervisory authority overseeing KID compliance | `string` (non-empty) | Equity KID: *CSSF*; Bond KID: *Central Bank of Ireland* | Mandatory |
| 27 | `authorisation_jurisdiction` | Regulatory Governance & Supervision | Jurisdiction where PRIIP / fund is authorised | `string` (non-empty) | Equity KID: *Ireland*; Bond KID: *Ireland (EEA registered)* | Mandatory |
| 28 | `investment_objective_text` | Investment Strategy & Policy | Narrative summary of the fund's investment objective | `string` (non-empty) | Both KIDs: *Objectives / Investment objective* section | Mandatory |
| 29 | `investment_policy_summary` | Investment Strategy & Policy | Summary of investment policy, asset selection, and derivatives use | `string` (non-empty) | Both KIDs: *Investment policy / Credit quality / Strategy / Derivatives* | Mandatory |
| 30 | `management_approach` | Investment Strategy & Policy | Passive index replication vs. active management | `string` (`ACTIVE` \| `PASSIVE` \| `UNSPECIFIED`) | Equity KID: *Passively managed*; Bond KID: *Active management* | Mandatory |
| 31 | `benchmark_name` | Investment Strategy & Policy | Reference index or benchmark name | `string` (non-empty or `NONE`) | Equity KID: *LibertyQ Emerging Markets Index (Net Return)*; Bond KID: *Bloomberg Global Aggregate Credit Index* | Mandatory |
| 32 | `income_distribution_policy` | Fund Attributes & Share Class | Accumulation vs. distribution treatment of income | `string` (`ACCUMULATION` \| `DISTRIBUTION` \| `OTHER`) | Both KIDs: *Accumulation shares* | Mandatory |
| 33 | `dealing_frequency_summary` | Fund Terms & Liquidity | Dealing/subscription/redemption frequency and terms | `string` (non-empty) | Both KIDs: *Buying and selling shares / Dealing* section | Mandatory |
| 34 | `target_retail_investor_profile` | Investor Suitability & Target Market | Intended retail investor profile and risk tolerance | `string` (non-empty) | Both KIDs: *Intended retail investor* section | Mandatory |
| 35 | `product_availability_summary` | Investor Suitability & Target Market | Distribution channels and investor knowledge requirements | `string` (non-empty) | Equity KID: *Product availability*; Bond KID: implied within target investor / dealing text | Optional (Conditional) |
| 36 | `depositary_name` | Regulatory Governance & Entities | Appointed depositary / custodian institution name | `string` (non-empty) | Equity KID: *The Bank Of New York Mellon SA/NV*; Bond KID: *Brown Brothers Harriman Trustee Services (Ireland) Limited* | Mandatory |
| 37 | `capital_protection_status` | Risk & Return Profile | Capital protection / guarantee indicator | `string` (`NONE` \| `PARTIAL` \| `FULL`) | Both KIDs: *None* (no protection from future market performance) | Mandatory |
| 38 | `additional_material_risks` | Risk & Return Profile | Material risks outside the SRI score | `string` (non-empty when present) | Equity KID: *Currency, Index, Secondary market trading*; Bond KID: *Currency, Counterparty, Credit, Investment* | Optional (Conditional) |
| 39 | `compensation_scheme_status` | Investor Protection & Remedies | Compensation or guarantee scheme availability upon default | `string` (`NONE` \| `COVERED` \| `PARTIAL` \| `UNKNOWN`) | Both KIDs: *None* | Mandatory |
| 40 | `minimum_holding_period_years` | Risk, Horizon & Holding Period | Minimum required holding period in years (if any) | `integer` (`>= 0` or `null`) | Equity KID: *None*; Bond KID: *Not explicitly stated as standalone number* | Optional (Conditional) |
| 41 | `complaints_contact_info` | Investor Protection & Remedies | Complaints handling contact details (address, email, phone, web) | `string` (non-empty) | Both KIDs: *How can I complain?* section | Mandatory |
```[cite: 16, 17]

Once you have `data_dictionary.md` saved, let me know when you're ready to move on to **Step 2 (upgrading `dq_check.py`)**!