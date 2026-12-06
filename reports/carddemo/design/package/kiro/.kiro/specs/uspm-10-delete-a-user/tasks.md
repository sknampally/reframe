# Implementation plan: Delete a user (USPM-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 131 of 152, money, security and audit. Money, security or audit, so last: it touches security, record updates; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] 1. USPM-C10-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-079, USPM-REQ-F-080, USPM-REQ-F-081, USPM-REQ-F-082, USPM-REQ-F-083_
- [ ] 2. USPM-C10-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-079, USPM-REQ-F-080_
  - _Rules: USPM-BR-092, USPM-BR-093, USPM-BR-094_
  - _After: USPM-C10-T1_
- [ ] 3. USPM-C10-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-082, USPM-REQ-F-083, USPM-REQ-F-081_
  - _Rules: USPM-BR-095, USPM-BR-096, USPM-BR-097_
  - _After: USPM-C10-T1_
- [ ] 4. USPM-C10-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: USPM-REQ-F-079, USPM-REQ-F-080, USPM-REQ-F-081, USPM-REQ-F-082, USPM-REQ-F-083_
  - _Rules: USPM-BR-092, USPM-BR-093, USPM-BR-094, USPM-BR-095, USPM-BR-096, USPM-BR-097_
  - _After: USPM-C10-T1, USPM-C10-T2, USPM-C10-T3_
- [ ] 5. USPM-C10-T5 [ui-modernization] Build the screen Users (S-USER-LIST)
  - To the prototype: ui-reference/index.html#/S-USER-LIST.
  - message "List message"
  - button "Delete user": User ID required: 'User ID can NOT be empty...'; already gone: 'User ID NOT found...'
  - _Requirements: USPM-REQ-F-079, USPM-REQ-F-080, USPM-REQ-F-081, USPM-REQ-F-082, USPM-REQ-F-083_
  - _Rules: USPM-BR-092, USPM-BR-093, USPM-BR-094, USPM-BR-095, USPM-BR-096, USPM-BR-097_
  - _After: USPM-C10-T2, USPM-C10-T3, USPM-C10-T4_
- [ ] 6. USPM-C10-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C10.json: 13 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-079, USPM-REQ-F-080, USPM-REQ-F-081, USPM-REQ-F-082, USPM-REQ-F-083_
  - _Criteria: USPM-C10-AC-01, USPM-C10-AC-02, USPM-C10-AC-03, USPM-C10-AC-04, USPM-C10-AC-05, USPM-C10-AC-06_
  - _Golden cases: USPM-C10-GD-01, USPM-C10-GD-02, USPM-C10-GD-03, USPM-C10-GD-04, USPM-C10-GD-05, USPM-C10-GD-06, USPM-C10-GD-07, USPM-C10-GD-08, USPM-C10-GD-09, USPM-C10-GD-10, USPM-C10-GD-11, USPM-C10-GD-12, USPM-C10-GD-13_
  - _After: USPM-C10-T1, USPM-C10-T2, USPM-C10-T3, USPM-C10-T4, USPM-C10-T5_
- [ ] 7. USPM-C10-T7 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-079, USPM-REQ-F-080, USPM-REQ-F-081, USPM-REQ-F-082, USPM-REQ-F-083_
  - _After: USPM-C10-T1, USPM-C10-T2, USPM-C10-T3, USPM-C10-T4, USPM-C10-T5_
