# Requirements Summary

## Purpose of a PRIIPs KID
A Key Information Document (KID) gives standardized pre-contractual information about a Packaged Retail and Insurance-based Investment Product (PRIIP) so investors can understand its nature, risks, costs, potential gains and losses, and compare it against other products. It is not marketing material.

## Target Audience
The KID is designed for **retail investors** (as defined under EU PRIIPs rules). It presents core product disclosures in a concise, standardized format to support informed pre-investment decisions. *(Verify the page limit on EUR-Lex before publishing.)*

## Main Sections in a KID
Under the PRIIPs framework (Regulation (EU) No 1286/2014 and Delegated Regulation (EU) 2017/653), KIDs follow a standardized section structure:
* **Header / Title & Purpose:** Document title, standardized purpose statement, product/manufacturer details, supervisory authority, and production/revision date.
* **What is this product?:** Type/legal structure, term/maturity/termination conditions, objectives and investment policy/strategy, intended retail investor profile, and depositary/practical details.
* **What are the risks and what could I get in return?:** Summary Risk Indicator (SRI on a 1–7 scale), risk explanations/limitations, capital loss/protection disclosures, and performance scenarios.
* **What happens if [manufacturer] is unable to pay out?:** Insolvency/safekeeping and guarantee/compensation scheme information.
* **What are the costs?:** Costs over time and composition of costs (one-off entry/exit, ongoing management/other administrative and transaction costs, and incidental/performance fees).
* **How long should I hold it and can I take money out early?:** Recommended/minimum holding period rationale, disinvestment options, and early-exit consequences.
* **How can I complain?:** Complaints procedure and contact details.
* **Other relevant information:** Additional regulatory/practical disclosures and referenced documents/annexes. *(For exact legal wording and calculation rules, verify directly against Regulation (EU) No 1286/2014, Delegated Regulation (EU) 2017/653, and each fund's KID.)*

## Sample Product Team User Stories
* As a **data product analyst**, I want to compare extracted fields across an equity KID and a bond KID so that I can identify structural and asset-class differences.
* As a **regulatory reporting intern**, I want to flag missing or implicit fields (such as SFDR category or base currency) so that they are visible before downstream ingestion.
* As a **data quality engineer**, I want to validate date, currency, and percentage formats across different issuers so that inconsistencies are flagged before downstream tables are built.
