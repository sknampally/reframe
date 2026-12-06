# Implementation plan: Browse and filter the credit card list (CCRM-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 138 of 152, money, security and audit. Money, security or audit, so last: it touches card data, security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

- [ ] 1. CCRM-C01-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
  - _Requirements: CCRM-REQ-F-001, CCRM-REQ-F-002, CCRM-REQ-F-003, CCRM-REQ-F-004, CCRM-REQ-F-005, CCRM-REQ-F-006, CCRM-REQ-F-007, CCRM-REQ-F-008, CCRM-REQ-F-009, CCRM-REQ-F-010, CCRM-REQ-F-011, CCRM-REQ-F-012, CCRM-REQ-F-013, CCRM-REQ-F-014, CCRM-REQ-F-015, CCRM-REQ-F-016, CCRM-REQ-F-017_
- [ ] 2. CCRM-C01-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-001, CCRM-REQ-F-003, CCRM-REQ-F-004, CCRM-REQ-F-005, CCRM-REQ-F-006, CCRM-REQ-F-007, CCRM-REQ-F-008, CCRM-REQ-F-009, CCRM-REQ-F-010_
  - _Rules: CCRM-BR-001, CCRM-BR-003, CCRM-BR-004, CCRM-BR-005, CCRM-BR-006, CCRM-BR-007, CCRM-BR-008, CCRM-BR-009, CCRM-BR-010_
  - _After: CCRM-C01-T1_
- [ ] 3. CCRM-C01-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CCRM-REQ-F-002, CCRM-REQ-F-012, CCRM-REQ-F-015, CCRM-REQ-F-016, CCRM-REQ-F-017_
  - _Rules: CCRM-BR-002, CCRM-BR-012, CCRM-BR-016, CCRM-BR-017, CCRM-BR-018_
  - _After: CCRM-C01-T1_
- [ ] 4. CCRM-C01-T4 [api] Build the services behind the screens
  - CCRM-BR-014: The list's paging state needs a page number that starts at 1 when the first matching card of a new search is placed; keep it in the screen's view state (or query parameters) rather than a server conversation area.
  - CCRM-BR-015: Use keyset pagination: keep the first card number of the page shown as the anchor for redisplaying the page or going back, and query by card number with the filters applied (an indexed range read ordered by card number, limit 7).
  - _Requirements: CCRM-REQ-F-014_
  - _Rules: CCRM-BR-014, CCRM-BR-015_
  - _After: CCRM-C01-T1, CCRM-C01-T2, CCRM-C01-T3_
- [ ] 5. CCRM-C01-T5 [ui-modernization] Build the screen Cards (S-CARD-LIST)
  - To the prototype: ui-reference/index.html#/S-CARD-LIST.
  - page "Cards"
  - form "Filter cards"
  - text "Account number": If supplied, 11 digits: 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'.
  - text "Card number": If supplied, 16 digits: 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'.
  - button "Apply filter"
  - table "Cards": Previous is disabled on the first page ('NO PREVIOUS PAGES TO DISPLAY'); Next is disabled on the last ('NO MORE PAGES TO DISPLAY').
  - message "Page message"
  - _Requirements: CCRM-REQ-F-002, CCRM-REQ-F-003, CCRM-REQ-F-005, CCRM-REQ-F-006, CCRM-REQ-F-007, CCRM-REQ-F-008, CCRM-REQ-F-009, CCRM-REQ-F-010, CCRM-REQ-F-011, CCRM-REQ-F-012, CCRM-REQ-F-015, CCRM-REQ-F-016, CCRM-REQ-F-017, CCRM-REQ-F-013_
  - _Rules: CCRM-BR-002, CCRM-BR-003, CCRM-BR-005, CCRM-BR-006, CCRM-BR-007, CCRM-BR-008, CCRM-BR-009, CCRM-BR-010, CCRM-BR-011, CCRM-BR-012, CCRM-BR-013, CCRM-BR-016, CCRM-BR-017, CCRM-BR-018_
  - _After: CCRM-C01-T2, CCRM-C01-T3, CCRM-C01-T4_
- [ ] 6. CCRM-C01-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 29 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C01.json: 30 cases, 14 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-001, CCRM-REQ-F-002, CCRM-REQ-F-003, CCRM-REQ-F-004, CCRM-REQ-F-005, CCRM-REQ-F-006, CCRM-REQ-F-007, CCRM-REQ-F-008, CCRM-REQ-F-009, CCRM-REQ-F-010, CCRM-REQ-F-011, CCRM-REQ-F-012, CCRM-REQ-F-013, CCRM-REQ-F-014, CCRM-REQ-F-015, CCRM-REQ-F-016, CCRM-REQ-F-017_
  - _Criteria: CCRM-C01-AC-01, CCRM-C01-AC-02, CCRM-C01-AC-03, CCRM-C01-AC-04, CCRM-C01-AC-05, CCRM-C01-AC-06, CCRM-C01-AC-07, CCRM-C01-AC-08, CCRM-C01-AC-09, CCRM-C01-AC-10, CCRM-C01-AC-11, CCRM-C01-AC-12, CCRM-C01-AC-13, CCRM-C01-AC-14, CCRM-C01-AC-15, CCRM-C01-AC-16, CCRM-C01-AC-17, CCRM-C01-AC-18, CCRM-C01-AC-19, CCRM-C01-AC-20, CCRM-C01-AC-21, CCRM-C01-AC-22, CCRM-C01-AC-23, CCRM-C01-AC-24, CCRM-C01-AC-25, CCRM-C01-AC-26, CCRM-C01-AC-27, CCRM-C01-AC-28, CCRM-C01-AC-29_
  - _Golden cases: CCRM-C01-GD-01, CCRM-C01-GD-02, CCRM-C01-GD-03, CCRM-C01-GD-04, CCRM-C01-GD-05, CCRM-C01-GD-06, CCRM-C01-GD-07, CCRM-C01-GD-08, CCRM-C01-GD-09, CCRM-C01-GD-10, CCRM-C01-GD-11, CCRM-C01-GD-12, CCRM-C01-GD-13, CCRM-C01-GD-14, CCRM-C01-GD-15, CCRM-C01-GD-16, CCRM-C01-GD-17, CCRM-C01-GD-18, CCRM-C01-GD-19, CCRM-C01-GD-20, CCRM-C01-GD-21, CCRM-C01-GD-22, CCRM-C01-GD-23, CCRM-C01-GD-24, CCRM-C01-GD-25, CCRM-C01-GD-26, CCRM-C01-GD-27, CCRM-C01-GD-28, CCRM-C01-GD-29, CCRM-C01-GD-30_
  - _After: CCRM-C01-T1, CCRM-C01-T2, CCRM-C01-T3, CCRM-C01-T4, CCRM-C01-T5_
- [ ] 7. CCRM-C01-T7 [compliance] Review the handling of card data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-001, CCRM-REQ-F-002, CCRM-REQ-F-003, CCRM-REQ-F-004, CCRM-REQ-F-005, CCRM-REQ-F-006, CCRM-REQ-F-007, CCRM-REQ-F-008, CCRM-REQ-F-009, CCRM-REQ-F-010, CCRM-REQ-F-011, CCRM-REQ-F-012, CCRM-REQ-F-013, CCRM-REQ-F-014, CCRM-REQ-F-015, CCRM-REQ-F-016, CCRM-REQ-F-017_
  - _After: CCRM-C01-T1, CCRM-C01-T2, CCRM-C01-T3, CCRM-C01-T4, CCRM-C01-T5_
