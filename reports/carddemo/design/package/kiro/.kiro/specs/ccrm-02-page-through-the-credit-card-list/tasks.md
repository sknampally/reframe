# Implementation plan: Page through the credit card list (CCRM-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 34 of 152, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

- [ ] 1. CCRM-C02-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
  - _Requirements: CCRM-REQ-F-018, CCRM-REQ-F-019, CCRM-REQ-F-020, CCRM-REQ-F-021, CCRM-REQ-F-022, CCRM-REQ-F-023, CCRM-REQ-F-024, CCRM-REQ-F-025, CCRM-REQ-F-026, CCRM-REQ-F-027, CCRM-REQ-F-028, CCRM-REQ-F-029_
- [ ] 2. CCRM-C02-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-019_
  - _Rules: CCRM-BR-020_
  - _After: CCRM-C02-T1_
- [ ] 3. CCRM-C02-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CCRM-REQ-F-020_
  - _Rules: CCRM-BR-021_
  - _After: CCRM-C02-T1_
- [ ] 4. CCRM-C02-T4 [api] Build the services behind the screens
  - CCRM-BR-024: Going back is a reverse keyset query (card number less than the current page's first card, filters applied, descending, limit 7), shown in ascending order; the smallest card number returned becomes the new page's first-card anchor.
  - CCRM-BR-025: After going back, the paging state must record that a next page exists and set its start anchor to the first card of the page just left, so Next returns to it.
  - CCRM-BR-029: Keep a 'last page already shown' flag in the list's view state; clear it on any action other than Next, so the 'NO MORE PAGES TO DISPLAY' message appears only on a repeated Next at the end.
  - _Requirements: CCRM-REQ-F-023, CCRM-REQ-F-024, CCRM-REQ-F-027_
  - _Rules: CCRM-BR-024, CCRM-BR-025, CCRM-BR-029_
  - _After: CCRM-C02-T1, CCRM-C02-T2, CCRM-C02-T3_
- [ ] 5. CCRM-C02-T5 [ui-modernization] Build the screen Cards (S-CARD-LIST)
  - To the prototype: ui-reference/index.html#/S-CARD-LIST.
  - table "Cards": Previous is disabled on the first page ('NO PREVIOUS PAGES TO DISPLAY'); Next is disabled on the last ('NO MORE PAGES TO DISPLAY').
  - _Requirements: CCRM-REQ-F-018, CCRM-REQ-F-021, CCRM-REQ-F-026, CCRM-REQ-F-028, CCRM-REQ-F-022, CCRM-REQ-F-025, CCRM-REQ-F-029_
  - _Rules: CCRM-BR-019, CCRM-BR-022, CCRM-BR-023, CCRM-BR-026, CCRM-BR-027, CCRM-BR-028, CCRM-BR-030, CCRM-BR-031_
  - _After: CCRM-C02-T2, CCRM-C02-T3, CCRM-C02-T4_
- [ ] 6. CCRM-C02-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 13 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C02.json: 10 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-018, CCRM-REQ-F-019, CCRM-REQ-F-020, CCRM-REQ-F-021, CCRM-REQ-F-022, CCRM-REQ-F-023, CCRM-REQ-F-024, CCRM-REQ-F-025, CCRM-REQ-F-026, CCRM-REQ-F-027, CCRM-REQ-F-028, CCRM-REQ-F-029_
  - _Criteria: CCRM-C02-AC-01, CCRM-C02-AC-02, CCRM-C02-AC-03, CCRM-C02-AC-04, CCRM-C02-AC-05, CCRM-C02-AC-06, CCRM-C02-AC-07, CCRM-C02-AC-08, CCRM-C02-AC-09, CCRM-C02-AC-10, CCRM-C02-AC-11, CCRM-C02-AC-12, CCRM-C02-AC-13_
  - _Golden cases: CCRM-C02-GD-01, CCRM-C02-GD-02, CCRM-C02-GD-03, CCRM-C02-GD-04, CCRM-C02-GD-05, CCRM-C02-GD-06, CCRM-C02-GD-07, CCRM-C02-GD-08, CCRM-C02-GD-09, CCRM-C02-GD-10_
  - _After: CCRM-C02-T1, CCRM-C02-T2, CCRM-C02-T3, CCRM-C02-T4, CCRM-C02-T5_
- [ ] 7. CCRM-C02-T7 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-018, CCRM-REQ-F-019, CCRM-REQ-F-020, CCRM-REQ-F-021, CCRM-REQ-F-022, CCRM-REQ-F-023, CCRM-REQ-F-024, CCRM-REQ-F-025, CCRM-REQ-F-026, CCRM-REQ-F-027, CCRM-REQ-F-028, CCRM-REQ-F-029_
  - _After: CCRM-C02-T1, CCRM-C02-T2, CCRM-C02-T3, CCRM-C02-T4, CCRM-C02-T5_
