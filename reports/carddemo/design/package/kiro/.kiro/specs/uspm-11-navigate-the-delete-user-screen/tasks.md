# Implementation plan: Navigate the Delete User screen (USPM-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 132 of 152, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] 1. USPM-C11-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-084, USPM-REQ-F-085, USPM-REQ-F-086, USPM-REQ-F-087_
- [ ] 2. USPM-C11-T2 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: USPM-REQ-F-084, USPM-REQ-F-085, USPM-REQ-F-086, USPM-REQ-F-087_
  - _Rules: USPM-BR-098, USPM-BR-099, USPM-BR-100, USPM-BR-101_
  - _After: USPM-C11-T1_
- [ ] 3. USPM-C11-T3 [ui-modernization] Build the screen Users (S-USER-LIST)
  - To the prototype: ui-reference/index.html#/S-USER-LIST.
  - button "Delete user": User ID required: 'User ID can NOT be empty...'; already gone: 'User ID NOT found...'
  - button "Cancel"
  - _Requirements: USPM-REQ-F-084, USPM-REQ-F-085, USPM-REQ-F-086, USPM-REQ-F-087_
  - _Rules: USPM-BR-098, USPM-BR-099, USPM-BR-100, USPM-BR-101_
  - _After: USPM-C11-T2_
- [ ] 4. USPM-C11-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C11.json: 7 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-084, USPM-REQ-F-085, USPM-REQ-F-086, USPM-REQ-F-087_
  - _Criteria: USPM-C11-AC-01, USPM-C11-AC-02, USPM-C11-AC-03, USPM-C11-AC-04_
  - _Golden cases: USPM-C11-GD-01, USPM-C11-GD-02, USPM-C11-GD-03, USPM-C11-GD-04, USPM-C11-GD-05, USPM-C11-GD-06, USPM-C11-GD-07_
  - _After: USPM-C11-T1, USPM-C11-T2, USPM-C11-T3_
- [ ] 5. USPM-C11-T5 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-084, USPM-REQ-F-085, USPM-REQ-F-086, USPM-REQ-F-087_
  - _After: USPM-C11-T1, USPM-C11-T2, USPM-C11-T3_
