# Implementation plan: Enter Bill Payment from an active session (APPA-C24)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 88 of 152, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. APPA-C24-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: APPA-REQ-F-143, APPA-REQ-N-002_
- [ ] 2. APPA-C24-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-N-002_
  - _Rules: APPA-BR-182_
  - _After: APPA-C24-T1_
- [ ] 3. APPA-C24-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: APPA-REQ-F-143_
  - _Rules: APPA-BR-181_
  - _After: APPA-C24-T1_
- [ ] 4. APPA-C24-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: APPA-REQ-F-143, APPA-REQ-N-002_
  - _Rules: APPA-BR-181, APPA-BR-182_
  - _After: APPA-C24-T1, APPA-C24-T2, APPA-C24-T3_
- [ ] 5. APPA-C24-T5 [ui-modernization] Build the screen Pay balance (S-BILL-PAYMENT)
  - To the prototype: ui-reference/index.html#/S-BILL-PAYMENT.
  - form "Account to pay"
  - _Requirements: APPA-REQ-F-143_
  - _Rules: APPA-BR-181_
  - _After: APPA-C24-T2, APPA-C24-T3, APPA-C24-T4_
- [ ] 6. APPA-C24-T6 [ui-modernization] Build the screen CardDemo header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - message "Session required"
  - _Requirements: APPA-REQ-N-002_
  - _Rules: APPA-BR-182_
  - _After: APPA-C24-T2, APPA-C24-T3, APPA-C24-T4_
- [ ] 7. APPA-C24-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 2 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C24.json: 2 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-143, APPA-REQ-N-002_
  - _Criteria: APPA-C24-AC-01, APPA-C24-AC-02_
  - _Golden cases: APPA-C24-GD-01, APPA-C24-GD-02_
  - _After: APPA-C24-T1, APPA-C24-T2, APPA-C24-T3, APPA-C24-T4, APPA-C24-T5, APPA-C24-T6_
- [ ] 8. APPA-C24-T8 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-143, APPA-REQ-N-002_
  - _After: APPA-C24-T1, APPA-C24-T2, APPA-C24-T3, APPA-C24-T4, APPA-C24-T5, APPA-C24-T6_
