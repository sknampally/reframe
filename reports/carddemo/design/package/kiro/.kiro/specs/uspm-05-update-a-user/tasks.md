# Implementation plan: Update a user (USPM-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 126 of 152, money, security and audit. Money, security or audit, so last: it touches personal data, security, record updates; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] 1. USPM-C05-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-050, USPM-REQ-F-051, USPM-REQ-F-052_
- [ ] 2. USPM-C05-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-051_
  - _Rules: USPM-BR-059_
  - _After: USPM-C05-T1_
- [ ] 3. USPM-C05-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-052_
  - _Rules: USPM-BR-060_
  - _After: USPM-C05-T1_
- [ ] 4. USPM-C05-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: USPM-REQ-F-051, USPM-REQ-F-052_
  - _Rules: USPM-BR-059, USPM-BR-060_
  - _After: USPM-C05-T1, USPM-C05-T2, USPM-C05-T3_
- [ ] 5. USPM-C05-T5 [ui-modernization] Build the screen Edit user (S-USER-EDIT)
  - To the prototype: ui-reference/index.html#/S-USER-EDIT.
  - display "User ID": Missing: 'User ID can NOT be empty...'; not on file: 'User ID NOT found...'
  - button "Save": Nothing changed: 'Please modify to update ...'
  - message "Save result"
  - _Requirements: USPM-REQ-F-050, USPM-REQ-F-051, USPM-REQ-F-052_
  - _Rules: USPM-BR-058, USPM-BR-059, USPM-BR-060_
  - _After: USPM-C05-T2, USPM-C05-T3, USPM-C05-T4_
- [ ] 6. USPM-C05-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 2 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C05.json: 2 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-050, USPM-REQ-F-051, USPM-REQ-F-052_
  - _Criteria: USPM-C05-AC-01, USPM-C05-AC-02_
  - _Golden cases: USPM-C05-GD-01, USPM-C05-GD-02_
  - _After: USPM-C05-T1, USPM-C05-T2, USPM-C05-T3, USPM-C05-T4, USPM-C05-T5_
- [ ] 7. USPM-C05-T7 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-050, USPM-REQ-F-051, USPM-REQ-F-052_
  - _After: USPM-C05-T1, USPM-C05-T2, USPM-C05-T3, USPM-C05-T4, USPM-C05-T5_
