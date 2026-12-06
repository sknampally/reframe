# Implementation plan: Enter and add a new transaction (OTEI-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 119 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. OTEI-C06-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVACT01Y.
  - _Requirements: OTEI-REQ-F-051, OTEI-REQ-F-052, OTEI-REQ-F-053, OTEI-REQ-F-054, OTEI-REQ-F-055, OTEI-REQ-F-056, OTEI-REQ-F-057, OTEI-REQ-F-058, OTEI-REQ-F-059, OTEI-REQ-F-060_
- [ ] 2. OTEI-C06-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: OTEI-REQ-F-052, OTEI-REQ-F-053, OTEI-REQ-F-054, OTEI-REQ-F-055, OTEI-REQ-F-056, OTEI-REQ-F-057, OTEI-REQ-F-059_
  - _Rules: OTEI-BR-052, OTEI-BR-053, OTEI-BR-054, OTEI-BR-055, OTEI-BR-056, OTEI-BR-057, OTEI-BR-059_
  - _After: OTEI-C06-T1_
- [ ] 3. OTEI-C06-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: OTEI-REQ-F-058, OTEI-REQ-F-060_
  - _Rules: OTEI-BR-058, OTEI-BR-060_
  - _After: OTEI-C06-T1_
- [ ] 4. OTEI-C06-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: OTEI-REQ-F-052, OTEI-REQ-F-053, OTEI-REQ-F-054, OTEI-REQ-F-055, OTEI-REQ-F-056, OTEI-REQ-F-057, OTEI-REQ-F-058, OTEI-REQ-F-059, OTEI-REQ-F-060_
  - _Rules: OTEI-BR-052, OTEI-BR-053, OTEI-BR-054, OTEI-BR-055, OTEI-BR-056, OTEI-BR-057, OTEI-BR-058, OTEI-BR-059, OTEI-BR-060_
  - _After: OTEI-C06-T1, OTEI-C06-T2, OTEI-C06-T3_
- [ ] 5. OTEI-C06-T5 [ui-modernization] Build the screen Add transaction (S-TRANSACTION-ADD)
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-ADD.
  - page "Add transaction"
  - form "New transaction": All detail fields are required and checked in tab order; the first error gets focus and all errors are listed above the form.
  - button "Add transaction"
  - dialog "Confirm new transaction": Nothing is written until Add is chosen (legacy 'Confirm to add this transaction...', 'Invalid value. Valid values are (Y/N)...').
  - button "Copy last transaction"
  - button "Clear form"
  - message "Result"
  - _Requirements: OTEI-REQ-F-051, OTEI-REQ-F-052, OTEI-REQ-F-053, OTEI-REQ-F-054, OTEI-REQ-F-055, OTEI-REQ-F-056, OTEI-REQ-F-057, OTEI-REQ-F-058, OTEI-REQ-F-059, OTEI-REQ-F-060_
  - _Rules: OTEI-BR-051, OTEI-BR-052, OTEI-BR-053, OTEI-BR-054, OTEI-BR-055, OTEI-BR-056, OTEI-BR-057, OTEI-BR-058, OTEI-BR-059, OTEI-BR-060_
  - _After: OTEI-C06-T2, OTEI-C06-T3, OTEI-C06-T4_
- [ ] 6. OTEI-C06-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 12 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/OTEI-C06.json: 13 cases, 9 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: OTEI-REQ-F-051, OTEI-REQ-F-052, OTEI-REQ-F-053, OTEI-REQ-F-054, OTEI-REQ-F-055, OTEI-REQ-F-056, OTEI-REQ-F-057, OTEI-REQ-F-058, OTEI-REQ-F-059, OTEI-REQ-F-060_
  - _Criteria: OTEI-C06-AC-01, OTEI-C06-AC-02, OTEI-C06-AC-03, OTEI-C06-AC-04, OTEI-C06-AC-05, OTEI-C06-AC-06, OTEI-C06-AC-07, OTEI-C06-AC-08, OTEI-C06-AC-09, OTEI-C06-AC-10, OTEI-C06-AC-11, OTEI-C06-AC-12_
  - _Golden cases: OTEI-C06-GD-01, OTEI-C06-GD-02, OTEI-C06-GD-03, OTEI-C06-GD-04, OTEI-C06-GD-05, OTEI-C06-GD-06, OTEI-C06-GD-07, OTEI-C06-GD-08, OTEI-C06-GD-09, OTEI-C06-GD-10, OTEI-C06-GD-11, OTEI-C06-GD-12, OTEI-C06-GD-13_
  - _After: OTEI-C06-T1, OTEI-C06-T2, OTEI-C06-T3, OTEI-C06-T4, OTEI-C06-T5_
- [ ] 7. OTEI-C06-T7 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: OTEI-REQ-F-051, OTEI-REQ-F-052, OTEI-REQ-F-053, OTEI-REQ-F-054, OTEI-REQ-F-055, OTEI-REQ-F-056, OTEI-REQ-F-057, OTEI-REQ-F-058, OTEI-REQ-F-059, OTEI-REQ-F-060_
  - _After: OTEI-C06-T1, OTEI-C06-T2, OTEI-C06-T3, OTEI-C06-T4, OTEI-C06-T5_
