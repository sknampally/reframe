# Implementation plan: Browse the user list (USPM-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 123 of 152, money, security and audit. Money, security or audit, so last: it touches personal data, security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] 1. USPM-C02-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-015, USPM-REQ-N-001, USPM-REQ-F-016, USPM-REQ-F-017, USPM-REQ-F-018, USPM-REQ-F-019, USPM-REQ-F-020, USPM-REQ-F-021, USPM-REQ-F-022, USPM-REQ-F-023, USPM-REQ-F-024, USPM-REQ-F-025, USPM-REQ-F-026, USPM-REQ-F-027, USPM-REQ-F-028, USPM-REQ-F-029, USPM-REQ-F-030, USPM-REQ-F-031, USPM-REQ-F-032, USPM-REQ-F-033_
- [ ] 2. USPM-C02-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-015, USPM-REQ-N-001, USPM-REQ-F-016, USPM-REQ-F-018, USPM-REQ-F-022, USPM-REQ-F-023, USPM-REQ-F-028_
  - _Rules: USPM-BR-016, USPM-BR-017, USPM-BR-018, USPM-BR-020, USPM-BR-021, USPM-BR-025, USPM-BR-026, USPM-BR-032_
  - _After: USPM-C02-T1_
- [ ] 3. USPM-C02-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-030, USPM-REQ-F-019, USPM-REQ-F-029_
  - _Rules: USPM-BR-022, USPM-BR-033, USPM-BR-034, USPM-BR-035_
  - _After: USPM-C02-T1_
- [ ] 4. USPM-C02-T4 [api] Build the services behind the screens
  - USPM-BR-023: Keep the first User ID on the page as the cursor for Back (keyset pagination: the 10 IDs below it in descending order, shown ascending).
  - USPM-BR-024: Keep the last User ID on the page as the cursor for Next (keyset pagination: IDs greater than it, ascending, limit 10, plus one look-ahead row to decide whether a next page exists).
  - USPM-BR-038: When leaving the list, pass navigation context to the target screen (origin = user list, first entry) so that its Back returns here. Fall back to sign-on when there is no target or no session.
  - _Requirements: USPM-REQ-F-020, USPM-REQ-F-021, USPM-REQ-F-033_
  - _Rules: USPM-BR-023, USPM-BR-024, USPM-BR-038_
  - _After: USPM-C02-T1, USPM-C02-T2, USPM-C02-T3_
- [ ] 5. USPM-C02-T5 [ui-modernization] Build the screen Users (S-USER-LIST)
  - To the prototype: ui-reference/index.html#/S-USER-LIST.
  - search "Find user by ID": Looking up one user: blank: 'User ID can NOT be empty...'; unknown: 'User ID NOT found...'
  - table "Users"
  - button "Edit"
  - table "Pages"
  - message "List message"
  - _Requirements: USPM-REQ-F-016, USPM-REQ-F-017, USPM-REQ-F-018, USPM-REQ-F-019, USPM-REQ-F-020, USPM-REQ-F-021, USPM-REQ-F-022, USPM-REQ-F-023, USPM-REQ-F-024, USPM-REQ-F-025, USPM-REQ-F-026, USPM-REQ-F-027, USPM-REQ-F-028, USPM-REQ-F-029, USPM-REQ-F-030, USPM-REQ-F-032, USPM-REQ-F-033, USPM-REQ-F-031_
  - _Rules: USPM-BR-018, USPM-BR-019, USPM-BR-020, USPM-BR-021, USPM-BR-022, USPM-BR-023, USPM-BR-024, USPM-BR-025, USPM-BR-026, USPM-BR-027, USPM-BR-028, USPM-BR-029, USPM-BR-030, USPM-BR-031, USPM-BR-032, USPM-BR-033, USPM-BR-034, USPM-BR-035, USPM-BR-036, USPM-BR-037, USPM-BR-038_
  - _After: USPM-C02-T2, USPM-C02-T3, USPM-C02-T4_
- [ ] 6. USPM-C02-T6 [ui-modernization] Build the screen CardDemo header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - nav "Main navigation"
  - link "Users"
  - message "Session required"
  - _Requirements: USPM-REQ-F-015, USPM-REQ-N-001, USPM-REQ-F-031_
  - _Rules: USPM-BR-016, USPM-BR-017, USPM-BR-036_
  - _After: USPM-C02-T2, USPM-C02-T3, USPM-C02-T4_
- [ ] 7. USPM-C02-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 25 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C02.json: 22 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-015, USPM-REQ-N-001, USPM-REQ-F-016, USPM-REQ-F-017, USPM-REQ-F-018, USPM-REQ-F-019, USPM-REQ-F-020, USPM-REQ-F-021, USPM-REQ-F-022, USPM-REQ-F-023, USPM-REQ-F-024, USPM-REQ-F-025, USPM-REQ-F-026, USPM-REQ-F-027, USPM-REQ-F-028, USPM-REQ-F-029, USPM-REQ-F-030, USPM-REQ-F-031, USPM-REQ-F-032, USPM-REQ-F-033_
  - _Criteria: USPM-C02-AC-01, USPM-C02-AC-02, USPM-C02-AC-03, USPM-C02-AC-04, USPM-C02-AC-05, USPM-C02-AC-06, USPM-C02-AC-07, USPM-C02-AC-08, USPM-C02-AC-09, USPM-C02-AC-10, USPM-C02-AC-11, USPM-C02-AC-12, USPM-C02-AC-13, USPM-C02-AC-14, USPM-C02-AC-15, USPM-C02-AC-16, USPM-C02-AC-17, USPM-C02-AC-18, USPM-C02-AC-19, USPM-C02-AC-20, USPM-C02-AC-21, USPM-C02-AC-22, USPM-C02-AC-23, USPM-C02-AC-24, USPM-C02-AC-25_
  - _Golden cases: USPM-C02-GD-01, USPM-C02-GD-02, USPM-C02-GD-03, USPM-C02-GD-04, USPM-C02-GD-05, USPM-C02-GD-06, USPM-C02-GD-07, USPM-C02-GD-08, USPM-C02-GD-09, USPM-C02-GD-10, USPM-C02-GD-11, USPM-C02-GD-12, USPM-C02-GD-13, USPM-C02-GD-14, USPM-C02-GD-15, USPM-C02-GD-16, USPM-C02-GD-17, USPM-C02-GD-18, USPM-C02-GD-19, USPM-C02-GD-20, USPM-C02-GD-21, USPM-C02-GD-22_
  - _After: USPM-C02-T1, USPM-C02-T2, USPM-C02-T3, USPM-C02-T4, USPM-C02-T5, USPM-C02-T6_
- [ ] 8. USPM-C02-T8 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-015, USPM-REQ-N-001, USPM-REQ-F-016, USPM-REQ-F-017, USPM-REQ-F-018, USPM-REQ-F-019, USPM-REQ-F-020, USPM-REQ-F-021, USPM-REQ-F-022, USPM-REQ-F-023, USPM-REQ-F-024, USPM-REQ-F-025, USPM-REQ-F-026, USPM-REQ-F-027, USPM-REQ-F-028, USPM-REQ-F-029, USPM-REQ-F-030, USPM-REQ-F-031, USPM-REQ-F-032, USPM-REQ-F-033_
  - _After: USPM-C02-T1, USPM-C02-T2, USPM-C02-T3, USPM-C02-T4, USPM-C02-T5, USPM-C02-T6_
