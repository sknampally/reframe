# Implementation plan: Browse and search the transaction list (OTEI-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 140 of 152, money, security and audit. Money, security or audit, so last: it touches money, reporting only; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.

- [ ] 1. OTEI-C02-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: OTEI-REQ-F-004, OTEI-REQ-F-005, OTEI-REQ-F-006, OTEI-REQ-F-007, OTEI-REQ-F-008, OTEI-REQ-F-009, OTEI-REQ-F-010, OTEI-REQ-F-011, OTEI-REQ-F-012, OTEI-REQ-F-013, OTEI-REQ-F-014, OTEI-REQ-F-015, OTEI-REQ-F-016, OTEI-REQ-F-017, OTEI-REQ-F-018, OTEI-REQ-F-019, OTEI-REQ-F-020, OTEI-REQ-F-021, OTEI-REQ-F-022, OTEI-REQ-F-023, OTEI-REQ-F-024_
- [ ] 2. OTEI-C02-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: OTEI-REQ-F-009, OTEI-REQ-F-010, OTEI-REQ-F-011, OTEI-REQ-F-019, OTEI-REQ-F-020, OTEI-REQ-F-021, OTEI-REQ-F-022_
  - _Rules: OTEI-BR-009, OTEI-BR-010, OTEI-BR-011, OTEI-BR-019, OTEI-BR-020, OTEI-BR-021, OTEI-BR-022_
  - _After: OTEI-C02-T1_
- [ ] 3. OTEI-C02-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: OTEI-REQ-F-012, OTEI-REQ-F-017, OTEI-REQ-F-018, OTEI-REQ-F-024_
  - _Rules: OTEI-BR-012, OTEI-BR-017, OTEI-BR-018, OTEI-BR-024_
  - _After: OTEI-C02-T1_
- [ ] 4. OTEI-C02-T4 [api] Build the services behind the screens
  - OTEI-BR-008: The list keeps each user's browsing state (current page number and the first and last transaction IDs shown) between requests, in the client or in a session, so that every Next or Previous carries on from the page the user sees.
  - OTEI-BR-023: Paging is keyset paging on the transaction ID: keep the first and last IDs of the page shown, query IDs greater than the last ID for Next and less than the first ID for Previous (descending, then reversed), and read one extra row to tell whether another page exists. Do not page by row offset.
  - _Requirements: OTEI-REQ-F-008, OTEI-REQ-F-023_
  - _Rules: OTEI-BR-008, OTEI-BR-023_
  - _After: OTEI-C02-T1, OTEI-C02-T2, OTEI-C02-T3_
- [ ] 5. OTEI-C02-T5 [ui-modernization] Build the screen Transactions (S-TRANSACTION-LIST)
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-LIST.
  - page "Transactions"
  - search "Start from transaction ID": Digits only: 'Tran ID must be Numeric ...'; the field keeps focus.
  - button "Go"
  - table "Transactions": Previous is disabled on the first page ('You are already at the top of the page...'); Next is disabled on the last ('You are already at the bottom of the page...').
  - link "Back to main navigation"
  - message "Page message": Only the shortcuts shown act; any other key changes nothing and the page says 'Invalid key pressed. Please see below...' with focus on the transaction ID.
  - _Requirements: OTEI-REQ-F-004, OTEI-REQ-F-006, OTEI-REQ-F-007, OTEI-REQ-F-009, OTEI-REQ-F-010, OTEI-REQ-F-011, OTEI-REQ-F-012, OTEI-REQ-F-013, OTEI-REQ-F-014, OTEI-REQ-F-015, OTEI-REQ-F-016, OTEI-REQ-F-005_
  - _Rules: OTEI-BR-004, OTEI-BR-005, OTEI-BR-006, OTEI-BR-007, OTEI-BR-009, OTEI-BR-010, OTEI-BR-011, OTEI-BR-012, OTEI-BR-013, OTEI-BR-014, OTEI-BR-015, OTEI-BR-016_
  - _After: OTEI-C02-T2, OTEI-C02-T3, OTEI-C02-T4_
- [ ] 6. OTEI-C02-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 26 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/OTEI-C02.json: 30 cases, 7 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: OTEI-REQ-F-004, OTEI-REQ-F-005, OTEI-REQ-F-006, OTEI-REQ-F-007, OTEI-REQ-F-008, OTEI-REQ-F-009, OTEI-REQ-F-010, OTEI-REQ-F-011, OTEI-REQ-F-012, OTEI-REQ-F-013, OTEI-REQ-F-014, OTEI-REQ-F-015, OTEI-REQ-F-016, OTEI-REQ-F-017, OTEI-REQ-F-018, OTEI-REQ-F-019, OTEI-REQ-F-020, OTEI-REQ-F-021, OTEI-REQ-F-022, OTEI-REQ-F-023, OTEI-REQ-F-024_
  - _Criteria: OTEI-C02-AC-01, OTEI-C02-AC-02, OTEI-C02-AC-03, OTEI-C02-AC-04, OTEI-C02-AC-05, OTEI-C02-AC-06, OTEI-C02-AC-07, OTEI-C02-AC-08, OTEI-C02-AC-09, OTEI-C02-AC-10, OTEI-C02-AC-11, OTEI-C02-AC-12, OTEI-C02-AC-13, OTEI-C02-AC-14, OTEI-C02-AC-15, OTEI-C02-AC-16, OTEI-C02-AC-17, OTEI-C02-AC-18, OTEI-C02-AC-19, OTEI-C02-AC-20, OTEI-C02-AC-21, OTEI-C02-AC-22, OTEI-C02-AC-23, OTEI-C02-AC-24, OTEI-C02-AC-25, OTEI-C02-AC-26_
  - _Golden cases: OTEI-C02-GD-01, OTEI-C02-GD-02, OTEI-C02-GD-03, OTEI-C02-GD-04, OTEI-C02-GD-05, OTEI-C02-GD-06, OTEI-C02-GD-07, OTEI-C02-GD-08, OTEI-C02-GD-09, OTEI-C02-GD-10, OTEI-C02-GD-11, OTEI-C02-GD-12, OTEI-C02-GD-13, OTEI-C02-GD-14, OTEI-C02-GD-15, OTEI-C02-GD-16, OTEI-C02-GD-17, OTEI-C02-GD-18, OTEI-C02-GD-19, OTEI-C02-GD-20, OTEI-C02-GD-21, OTEI-C02-GD-22, OTEI-C02-GD-23, OTEI-C02-GD-24, OTEI-C02-GD-25, OTEI-C02-GD-26, OTEI-C02-GD-27, OTEI-C02-GD-28, OTEI-C02-GD-29, OTEI-C02-GD-30_
  - _After: OTEI-C02-T1, OTEI-C02-T2, OTEI-C02-T3, OTEI-C02-T4, OTEI-C02-T5_
- [ ] 7. OTEI-C02-T7 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: OTEI-REQ-F-004, OTEI-REQ-F-005, OTEI-REQ-F-006, OTEI-REQ-F-007, OTEI-REQ-F-008, OTEI-REQ-F-009, OTEI-REQ-F-010, OTEI-REQ-F-011, OTEI-REQ-F-012, OTEI-REQ-F-013, OTEI-REQ-F-014, OTEI-REQ-F-015, OTEI-REQ-F-016, OTEI-REQ-F-017, OTEI-REQ-F-018, OTEI-REQ-F-019, OTEI-REQ-F-020, OTEI-REQ-F-021, OTEI-REQ-F-022, OTEI-REQ-F-023, OTEI-REQ-F-024_
  - _After: OTEI-C02-T1, OTEI-C02-T2, OTEI-C02-T3, OTEI-C02-T4, OTEI-C02-T5_
