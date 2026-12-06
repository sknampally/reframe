# Implementation plan: Main menu routing (SOAA-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 134 of 152, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] 1. SOAA-C02-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: COCOM01Y, COMEN02Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
  - _Requirements: SOAA-REQ-F-009, SOAA-REQ-F-010, SOAA-REQ-F-011, SOAA-REQ-F-012, SOAA-REQ-F-013, SOAA-REQ-F-014, SOAA-REQ-F-015, SOAA-REQ-F-016, SOAA-REQ-F-017, SOAA-REQ-F-018, SOAA-REQ-F-019, SOAA-REQ-F-020_
- [ ] 2. SOAA-C02-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: SOAA-BR-018.
  - _Requirements: SOAA-REQ-F-016, SOAA-REQ-F-018, SOAA-REQ-F-019, SOAA-REQ-F-017_
  - _Rules: SOAA-BR-017, SOAA-BR-018, SOAA-BR-019, SOAA-BR-020_
  - _After: SOAA-C02-T1_
- [ ] 3. SOAA-C02-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: SOAA-REQ-F-020, SOAA-REQ-F-010, SOAA-REQ-F-011_
  - _Rules: SOAA-BR-011, SOAA-BR-012, SOAA-BR-021_
  - _After: SOAA-C02-T1_
- [ ] 4. SOAA-C02-T4 [api] Build the services behind the screens
  - SOAA-BR-014: Trim the entered option, read it as an integer and show it back as two digits (for example '7' becomes '07'). Do this before the 1–11 range check and the admin-only check; a numeric input or a list of options can replace this padding in the new screen.
  - _Requirements: SOAA-REQ-F-013_
  - _Rules: SOAA-BR-014_
  - _After: SOAA-C02-T1, SOAA-C02-T2, SOAA-C02-T3_
- [ ] 5. SOAA-C02-T5 [ui-modernization] Build the screen Home (S-HOME)
  - To the prototype: ui-reference/index.html#/S-HOME.
  - section "What would you like to do?"
  - link "View account"
  - link "Update account"
  - link "Pay balance"
  - link "Cards"
  - link "Card details"
  - link "Edit card"
  - link "Transactions"
  - link "Transaction details"
  - link "Add transaction"
  - link "Transaction reports"
  - link "Pending authorizations"
  - message "Menu message": Only functions the user may open are offered as links; if another is requested (for example from a bookmark) show 'Please enter a valid option number...' as 'That function is not available - choose one of the functions listed.'; an admin-only function shows 'No access - Admin Only option...'; a key with no action shows 'Invalid key pressed. Please see below...' as 'That key has no action here - use a link or the shortcuts shown.'; Pending Authorization View not installed shows 'This option Pending Authorization View is not installed...'.
  - display "Signed-in session required"
  - _Requirements: SOAA-REQ-F-009, SOAA-REQ-F-010, SOAA-REQ-F-011, SOAA-REQ-F-012, SOAA-REQ-F-013, SOAA-REQ-F-014, SOAA-REQ-F-015, SOAA-REQ-F-016, SOAA-REQ-F-017, SOAA-REQ-F-018, SOAA-REQ-F-019, SOAA-REQ-F-020_
  - _Rules: SOAA-BR-010, SOAA-BR-011, SOAA-BR-012, SOAA-BR-013, SOAA-BR-014, SOAA-BR-015, SOAA-BR-016, SOAA-BR-017, SOAA-BR-018, SOAA-BR-019, SOAA-BR-020, SOAA-BR-021_
  - _After: SOAA-C02-T2, SOAA-C02-T3, SOAA-C02-T4_
- [ ] 6. SOAA-C02-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 14 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/SOAA-C02.json: 16 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: SOAA-REQ-F-009, SOAA-REQ-F-010, SOAA-REQ-F-011, SOAA-REQ-F-012, SOAA-REQ-F-013, SOAA-REQ-F-014, SOAA-REQ-F-015, SOAA-REQ-F-016, SOAA-REQ-F-017, SOAA-REQ-F-018, SOAA-REQ-F-019, SOAA-REQ-F-020_
  - _Criteria: SOAA-C02-AC-01, SOAA-C02-AC-02, SOAA-C02-AC-03, SOAA-C02-AC-04, SOAA-C02-AC-05, SOAA-C02-AC-06, SOAA-C02-AC-07, SOAA-C02-AC-08, SOAA-C02-AC-09, SOAA-C02-AC-10, SOAA-C02-AC-11, SOAA-C02-AC-12, SOAA-C02-AC-13, SOAA-C02-AC-14_
  - _Golden cases: SOAA-C02-GD-01, SOAA-C02-GD-02, SOAA-C02-GD-03, SOAA-C02-GD-04, SOAA-C02-GD-05, SOAA-C02-GD-06, SOAA-C02-GD-07, SOAA-C02-GD-08, SOAA-C02-GD-09, SOAA-C02-GD-10, SOAA-C02-GD-11, SOAA-C02-GD-12, SOAA-C02-GD-13, SOAA-C02-GD-14, SOAA-C02-GD-15, SOAA-C02-GD-16_
  - _After: SOAA-C02-T1, SOAA-C02-T2, SOAA-C02-T3, SOAA-C02-T4, SOAA-C02-T5_
- [ ] 7. SOAA-C02-T7 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: SOAA-REQ-F-009, SOAA-REQ-F-010, SOAA-REQ-F-011, SOAA-REQ-F-012, SOAA-REQ-F-013, SOAA-REQ-F-014, SOAA-REQ-F-015, SOAA-REQ-F-016, SOAA-REQ-F-017, SOAA-REQ-F-018, SOAA-REQ-F-019, SOAA-REQ-F-020_
  - _After: SOAA-C02-T1, SOAA-C02-T2, SOAA-C02-T3, SOAA-C02-T4, SOAA-C02-T5_
