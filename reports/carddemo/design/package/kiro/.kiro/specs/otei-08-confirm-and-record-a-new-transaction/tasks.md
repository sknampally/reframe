# Implementation plan: Confirm and record a new transaction (OTEI-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 121 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. OTEI-C08-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVACT01Y.
  - _Requirements: OTEI-REQ-F-083, OTEI-REQ-F-084, OTEI-REQ-F-085, OTEI-REQ-F-086, OTEI-REQ-F-087, OTEI-REQ-F-088_
- [ ] 2. OTEI-C08-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: OTEI-REQ-F-083, OTEI-REQ-F-084, OTEI-REQ-F-086_
  - _Rules: OTEI-BR-083, OTEI-BR-084, OTEI-BR-086_
  - _After: OTEI-C08-T1_
- [ ] 3. OTEI-C08-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: OTEI-REQ-F-088_
  - _Rules: OTEI-BR-088_
  - _After: OTEI-C08-T1_
- [ ] 4. OTEI-C08-T4 [api] Build the services behind the screens
  - OTEI-BR-085: Hold the amount as a signed decimal with exactly 2 decimal places (a decimal type, never floating point), parsed from the checked text and shown back in the +99999999.99 form.
  - OTEI-BR-087: Build the new transaction from the checked entry fields, card number included. The entered YYYY-MM-DD dates become the origination and processing timestamps, so the data model needs a rule for the time-of-day part, which the entry does not give.
  - _Requirements: OTEI-REQ-F-085, OTEI-REQ-F-087_
  - _Rules: OTEI-BR-085, OTEI-BR-087_
  - _After: OTEI-C08-T1, OTEI-C08-T2, OTEI-C08-T3_
- [ ] 5. OTEI-C08-T5 [ui-modernization] Build the screen Add transaction (S-TRANSACTION-ADD)
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-ADD.
  - button "Add transaction"
  - dialog "Confirm new transaction": Nothing is written until Add is chosen (legacy 'Confirm to add this transaction...', 'Invalid value. Valid values are (Y/N)...').
  - message "Result"
  - _Requirements: OTEI-REQ-F-088_
  - _Rules: OTEI-BR-088_
  - _After: OTEI-C08-T2, OTEI-C08-T3, OTEI-C08-T4_
- [ ] 6. OTEI-C08-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/OTEI-C08.json: 6 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: OTEI-REQ-F-083, OTEI-REQ-F-084, OTEI-REQ-F-085, OTEI-REQ-F-086, OTEI-REQ-F-087, OTEI-REQ-F-088_
  - _Criteria: OTEI-C08-AC-01, OTEI-C08-AC-02, OTEI-C08-AC-03, OTEI-C08-AC-04, OTEI-C08-AC-05, OTEI-C08-AC-06, OTEI-C08-AC-07_
  - _Golden cases: OTEI-C08-GD-01, OTEI-C08-GD-02, OTEI-C08-GD-03, OTEI-C08-GD-04, OTEI-C08-GD-05, OTEI-C08-GD-06_
  - _After: OTEI-C08-T1, OTEI-C08-T2, OTEI-C08-T3, OTEI-C08-T4, OTEI-C08-T5_
- [ ] 7. OTEI-C08-T7 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: OTEI-REQ-F-083, OTEI-REQ-F-084, OTEI-REQ-F-085, OTEI-REQ-F-086, OTEI-REQ-F-087, OTEI-REQ-F-088_
  - _After: OTEI-C08-T1, OTEI-C08-T2, OTEI-C08-T3, OTEI-C08-T4, OTEI-C08-T5_
