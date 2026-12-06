# Implementation plan: Navigate the Update User screen (USPM-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 129 of 152, money, security and audit. Money, security or audit, so last: it touches security, record updates; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] 1. USPM-C08-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-069, USPM-REQ-F-070, USPM-REQ-F-071, USPM-REQ-F-072_
- [ ] 2. USPM-C08-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-069_
  - _Rules: USPM-BR-080, USPM-BR-081_
  - _After: USPM-C08-T1_
- [ ] 3. USPM-C08-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-071_
  - _Rules: USPM-BR-083_
  - _After: USPM-C08-T1_
- [ ] 4. USPM-C08-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: USPM-REQ-F-069, USPM-REQ-F-071_
  - _Rules: USPM-BR-080, USPM-BR-081, USPM-BR-083_
  - _After: USPM-C08-T1, USPM-C08-T2, USPM-C08-T3_
- [ ] 5. USPM-C08-T5 [ui-modernization] Build the screen Edit user (S-USER-EDIT)
  - To the prototype: ui-reference/index.html#/S-USER-EDIT.
  - button "Save": Nothing changed: 'Please modify to update ...'
  - button "Save and close"
  - link "Cancel"
  - _Requirements: USPM-REQ-F-069, USPM-REQ-F-070, USPM-REQ-F-071, USPM-REQ-F-072_
  - _Rules: USPM-BR-080, USPM-BR-081, USPM-BR-082, USPM-BR-083, USPM-BR-084_
  - _After: USPM-C08-T2, USPM-C08-T3, USPM-C08-T4_
- [ ] 6. USPM-C08-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C08.json: 10 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-069, USPM-REQ-F-070, USPM-REQ-F-071, USPM-REQ-F-072_
  - _Criteria: USPM-C08-AC-01, USPM-C08-AC-02, USPM-C08-AC-03, USPM-C08-AC-04, USPM-C08-AC-05, USPM-C08-AC-06_
  - _Golden cases: USPM-C08-GD-01, USPM-C08-GD-02, USPM-C08-GD-03, USPM-C08-GD-04, USPM-C08-GD-05, USPM-C08-GD-06, USPM-C08-GD-07, USPM-C08-GD-08, USPM-C08-GD-09, USPM-C08-GD-10_
  - _After: USPM-C08-T1, USPM-C08-T2, USPM-C08-T3, USPM-C08-T4, USPM-C08-T5_
- [ ] 7. USPM-C08-T7 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-069, USPM-REQ-F-070, USPM-REQ-F-071, USPM-REQ-F-072_
  - _After: USPM-C08-T1, USPM-C08-T2, USPM-C08-T3, USPM-C08-T4, USPM-C08-T5_
