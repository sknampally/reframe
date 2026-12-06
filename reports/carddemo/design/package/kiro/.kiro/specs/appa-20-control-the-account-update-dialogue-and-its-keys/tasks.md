# Implementation plan: Control the account update dialogue and its keys (APPA-C20)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 31 of 152, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-UPDATE.

- [ ] 1. APPA-C20-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-116, APPA-REQ-F-117, APPA-REQ-F-118, APPA-REQ-F-119, APPA-REQ-F-120_
- [ ] 2. APPA-C20-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-116, APPA-REQ-F-117_
  - _Rules: APPA-BR-149, APPA-BR-150_
  - _After: APPA-C20-T1_
- [ ] 3. APPA-C20-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: APPA-REQ-F-120_
  - _Rules: APPA-BR-153_
  - _After: APPA-C20-T1_
- [ ] 4. APPA-C20-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: APPA-REQ-F-116, APPA-REQ-F-117, APPA-REQ-F-120_
  - _Rules: APPA-BR-149, APPA-BR-150, APPA-BR-153_
  - _After: APPA-C20-T1, APPA-C20-T2, APPA-C20-T3_
- [ ] 5. APPA-C20-T5 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - button "Review changes": Nothing changed: 'No change detected with respect to values fetched.'
  - button "Discard changes"
  - message "Save result"
  - _Requirements: APPA-REQ-F-116, APPA-REQ-F-117, APPA-REQ-F-118, APPA-REQ-F-119, APPA-REQ-F-120_
  - _Rules: APPA-BR-149, APPA-BR-150, APPA-BR-151, APPA-BR-152, APPA-BR-153_
  - _After: APPA-C20-T2, APPA-C20-T3, APPA-C20-T4_
- [ ] 6. APPA-C20-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C20.json: 13 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-116, APPA-REQ-F-117, APPA-REQ-F-118, APPA-REQ-F-119, APPA-REQ-F-120_
  - _Criteria: APPA-C20-AC-01, APPA-C20-AC-02, APPA-C20-AC-03, APPA-C20-AC-04, APPA-C20-AC-05_
  - _Golden cases: APPA-C20-GD-01, APPA-C20-GD-02, APPA-C20-GD-03, APPA-C20-GD-04, APPA-C20-GD-05, APPA-C20-GD-06, APPA-C20-GD-07, APPA-C20-GD-08, APPA-C20-GD-09, APPA-C20-GD-10, APPA-C20-GD-11, APPA-C20-GD-12, APPA-C20-GD-13_
  - _After: APPA-C20-T1, APPA-C20-T2, APPA-C20-T3, APPA-C20-T4, APPA-C20-T5_
