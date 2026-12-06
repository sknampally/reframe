# Implementation plan: View transaction details (OTEI-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 141 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, reporting only; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.

- [ ] 1. OTEI-C04-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: OTEI-REQ-F-030, OTEI-REQ-F-031, OTEI-REQ-F-032, OTEI-REQ-F-033, OTEI-REQ-F-034, OTEI-REQ-F-035, OTEI-REQ-F-036, OTEI-REQ-F-037, OTEI-REQ-F-038, OTEI-REQ-F-039, OTEI-REQ-F-040, OTEI-REQ-F-041_
- [ ] 2. OTEI-C04-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: OTEI-REQ-F-032, OTEI-REQ-F-033, OTEI-REQ-F-036_
  - _Rules: OTEI-BR-032, OTEI-BR-033, OTEI-BR-036_
  - _After: OTEI-C04-T1_
- [ ] 3. OTEI-C04-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: OTEI-REQ-F-037, OTEI-REQ-F-034, OTEI-REQ-F-035_
  - _Rules: OTEI-BR-034, OTEI-BR-035, OTEI-BR-037_
  - _After: OTEI-C04-T1_
- [ ] 4. OTEI-C04-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: OTEI-REQ-F-032, OTEI-REQ-F-033, OTEI-REQ-F-034, OTEI-REQ-F-035, OTEI-REQ-F-036, OTEI-REQ-F-037_
  - _Rules: OTEI-BR-032, OTEI-BR-033, OTEI-BR-034, OTEI-BR-035, OTEI-BR-036, OTEI-BR-037_
  - _After: OTEI-C04-T1, OTEI-C04-T2, OTEI-C04-T3_
- [ ] 5. OTEI-C04-T5 [ui-modernization] Build the screen Transaction details (S-TRANSACTION-VIEW)
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-VIEW.
  - page "Transaction details"
  - search "Transaction ID": Required: 'Tran ID can NOT be empty...'. Unknown: 'Transaction ID NOT found...'; the field keeps focus.
  - button "Look up"
  - button "Clear"
  - display "Transaction ID"
  - display "Amount"
  - link "Back to transactions"
  - message "Page message": Only the shortcuts shown act; any other key changes nothing and the page says 'Invalid key pressed. Please see below...'.
  - _Requirements: OTEI-REQ-F-030, OTEI-REQ-F-031, OTEI-REQ-F-032, OTEI-REQ-F-034, OTEI-REQ-F-035, OTEI-REQ-F-036, OTEI-REQ-F-037, OTEI-REQ-F-038, OTEI-REQ-F-039, OTEI-REQ-F-040, OTEI-REQ-F-041_
  - _Rules: OTEI-BR-030, OTEI-BR-031, OTEI-BR-032, OTEI-BR-034, OTEI-BR-035, OTEI-BR-036, OTEI-BR-037, OTEI-BR-038, OTEI-BR-039, OTEI-BR-040, OTEI-BR-041_
  - _After: OTEI-C04-T2, OTEI-C04-T3, OTEI-C04-T4_
- [ ] 6. OTEI-C04-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 12 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/OTEI-C04.json: 13 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: OTEI-REQ-F-030, OTEI-REQ-F-031, OTEI-REQ-F-032, OTEI-REQ-F-033, OTEI-REQ-F-034, OTEI-REQ-F-035, OTEI-REQ-F-036, OTEI-REQ-F-037, OTEI-REQ-F-038, OTEI-REQ-F-039, OTEI-REQ-F-040, OTEI-REQ-F-041_
  - _Criteria: OTEI-C04-AC-01, OTEI-C04-AC-02, OTEI-C04-AC-03, OTEI-C04-AC-04, OTEI-C04-AC-05, OTEI-C04-AC-06, OTEI-C04-AC-07, OTEI-C04-AC-08, OTEI-C04-AC-09, OTEI-C04-AC-10, OTEI-C04-AC-11, OTEI-C04-AC-12_
  - _Golden cases: OTEI-C04-GD-01, OTEI-C04-GD-02, OTEI-C04-GD-03, OTEI-C04-GD-04, OTEI-C04-GD-05, OTEI-C04-GD-06, OTEI-C04-GD-07, OTEI-C04-GD-08, OTEI-C04-GD-09, OTEI-C04-GD-10, OTEI-C04-GD-11, OTEI-C04-GD-12, OTEI-C04-GD-13_
  - _After: OTEI-C04-T1, OTEI-C04-T2, OTEI-C04-T3, OTEI-C04-T4, OTEI-C04-T5_
- [ ] 7. OTEI-C04-T7 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: OTEI-REQ-F-030, OTEI-REQ-F-031, OTEI-REQ-F-032, OTEI-REQ-F-033, OTEI-REQ-F-034, OTEI-REQ-F-035, OTEI-REQ-F-036, OTEI-REQ-F-037, OTEI-REQ-F-038, OTEI-REQ-F-039, OTEI-REQ-F-040, OTEI-REQ-F-041_
  - _After: OTEI-C04-T1, OTEI-C04-T2, OTEI-C04-T3, OTEI-C04-T4, OTEI-C04-T5_
