# Implementation plan: Find the account to update (APPA-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 75 of 152, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. APPA-C01-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-001, APPA-REQ-F-002, APPA-REQ-F-003, APPA-REQ-F-004, APPA-REQ-F-005_
- [ ] 2. APPA-C01-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: APPA-REQ-F-001, APPA-REQ-F-002, APPA-REQ-F-005_
  - _Rules: APPA-BR-001, APPA-BR-002, APPA-BR-003, APPA-BR-006_
  - _After: APPA-C01-T1_
- [ ] 3. APPA-C01-T3 [api] Build the services behind the screens
  - APPA-BR-004: The search request needs one account-number input; a blank value or the placeholder '*' is normalised to 'no account number' before validation, any other value becomes the lookup key.
  - APPA-BR-005: While the update is in its 'awaiting account' state the request model binds only the account number; the search form shows no editable detail fields, and any other submitted fields are dropped server-side.
  - _Requirements: APPA-REQ-F-003, APPA-REQ-F-004_
  - _Rules: APPA-BR-004, APPA-BR-005_
  - _After: APPA-C01-T1, APPA-C01-T2_
- [ ] 4. APPA-C01-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - form "Find account"
  - search "Account number": Blank: 'No input received'; not 11 digits or zero: 'Account Number if supplied must be a 11 digit Non-Zero Number'
  - message "Status"
  - form "Account and customer details"
  - _Requirements: APPA-REQ-F-001, APPA-REQ-F-002, APPA-REQ-F-003, APPA-REQ-F-004, APPA-REQ-F-005_
  - _Rules: APPA-BR-001, APPA-BR-002, APPA-BR-003, APPA-BR-004, APPA-BR-005, APPA-BR-006_
  - _After: APPA-C01-T2, APPA-C01-T3_
- [ ] 5. APPA-C01-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C01.json: 5 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-001, APPA-REQ-F-002, APPA-REQ-F-003, APPA-REQ-F-004, APPA-REQ-F-005_
  - _Criteria: APPA-C01-AC-01, APPA-C01-AC-02, APPA-C01-AC-03, APPA-C01-AC-04, APPA-C01-AC-05, APPA-C01-AC-06, APPA-C01-AC-07_
  - _Golden cases: APPA-C01-GD-01, APPA-C01-GD-02, APPA-C01-GD-03, APPA-C01-GD-04, APPA-C01-GD-05_
  - _After: APPA-C01-T1, APPA-C01-T2, APPA-C01-T3, APPA-C01-T4_
- [ ] 6. APPA-C01-T6 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-001, APPA-REQ-F-002, APPA-REQ-F-003, APPA-REQ-F-004, APPA-REQ-F-005_
  - _After: APPA-C01-T1, APPA-C01-T2, APPA-C01-T3, APPA-C01-T4_
