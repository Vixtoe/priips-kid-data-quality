# Requirements Summary

## Purpose of a PRIIPs KID
A Key Information Document (KID) gives standardized pre-contractual information about a Packaged Retail and Insurance-based Investment Product (PRIIP) so investors can understand its nature, risks, costs, potential gains and losses, and compare it against other products. Under Article 8(2) of Regulation (EU) No 1286/2014, it must carry a statement that it is not marketing material.

## Target Audience
The KID is designed for **retail investors** (as defined under EU PRIIPs rules). It presents core product disclosures in a standardized format to support informed pre-investment decisions. Annex I of Delegated Regulation (EU) 2017/653 limits the KID to an overall maximum of three sides of A4 when printed.

## Main Sections in a KID
Under Article 8(3) of Regulation (EU) No 1286/2014, KIDs follow a standardized section structure. Delegated Regulation (EU) 2017/653 sets out the detailed content and presentation rules for each section (Articles 1 to 8), with the template in Annex I.

* **Header / Title & Purpose:** The title "Key Information Document," the explanatory statement, the PRIIP name, manufacturer identity and contact details, competent authority, and the date of the document (Article 8(1)–(3)(a) of 1286/2014; Article 1 of 2017/653).
* **Comprehension alert:** Where applicable, the statement "You are about to purchase a product that is not simple and may be difficult to understand" (Article 8(3)(b) of 1286/2014; Article 1 of 2017/653).
* **What is this product?:** Type of PRIIP, objectives and how they are achieved, intended retail investor profile, insurance benefits where relevant, and term (Article 8(3)(c) of 1286/2014; Article 2 of 2017/653).
* **What are the risks and what could I get in return?:** Summary Risk Indicator (SRI on a 1–7 scale) with explanation, possible maximum loss and capital protection, performance scenarios, and tax-legislation statement (Article 8(3)(d) of 1286/2014; Article 3 of 2017/653, with Annexes II to V).
* **What happens if [manufacturer] is unable to pay out?:** Whether the loss is covered by an investor compensation or guarantee scheme, and which risks are and are not covered (Article 8(3)(e) of 1286/2014; Article 4 of 2017/653).
* **What are the costs?:** Direct and indirect costs, one-off and recurring costs, summary indicators, and total aggregate costs in monetary and percentage terms (Article 8(3)(f) of 1286/2014; Article 5 of 2017/653, with Annexes VI and VII).
* **How long should I hold it and can I take money out early?:** Cooling-off period where applicable, recommended and required minimum holding period, disinvestment conditions and fees, and consequences of early exit (Article 8(3)(g) of 1286/2014; Article 6 of 2017/653).
* **How can I complain?:** How and to whom a complaint can be made (Article 8(3)(h) of 1286/2014; Article 7 of 2017/653).
* **Other relevant information:** Additional information documents to be provided, excluding marketing material (Article 8(3)(i) of 1286/2014; Article 8 of 2017/653).

*Note: Article 8 of Regulation (EU) No 1286/2014 does not require an SFDR category. Where a KID includes one, as the equity ETF's does, the project checks it, but the field is not mandatory under the regulation.*

*Verify all article and annex references against the official text on EUR-Lex before relying on them.*

## Sample Product Team User Stories
* As a **data product analyst**, I want to compare extracted fields across an equity KID and a bond KID so that I can identify structural and asset-class differences.
* As a **regulatory reporting intern**, I want to flag missing or implicit fields (such as SFDR category or base currency) so that they are visible before downstream ingestion.
* As a **data quality engineer**, I want to validate date, currency, and percentage formats across different issuers so that inconsistencies are flagged before downstream tables are built.
