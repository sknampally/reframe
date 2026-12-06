# Implementation plan: Fetch account and customer for update (APPA-C17)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 84 of 152, money, security and audit. Money, security or audit, so last: it touches money, personal data; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. APPA-C17-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-090, APPA-REQ-F-091, APPA-REQ-F-092, APPA-REQ-F-093, APPA-REQ-F-094, APPA-REQ-F-095_
- [ ] 2. APPA-C17-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-090, APPA-REQ-F-091, APPA-REQ-F-092, APPA-REQ-F-093, APPA-REQ-F-094_
  - _Rules: APPA-BR-121, APPA-BR-122, APPA-BR-123, APPA-BR-124, APPA-BR-125_
  - _After: APPA-C17-T1_
- [ ] 3. APPA-C17-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: APPA-REQ-F-095_
  - _Rules: APPA-BR-126_
  - _After: APPA-C17-T1_
- [ ] 4. APPA-C17-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: APPA-REQ-F-090, APPA-REQ-F-091, APPA-REQ-F-092, APPA-REQ-F-093, APPA-REQ-F-094, APPA-REQ-F-095_
  - _Rules: APPA-BR-121, APPA-BR-122, APPA-BR-123, APPA-BR-124, APPA-BR-125, APPA-BR-126_
  - _After: APPA-C17-T1, APPA-C17-T2, APPA-C17-T3_
- [ ] 5. APPA-C17-T5 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - button "Fetch account"
  - message "Lookup error"
  - button "Discard changes"
  - _Requirements: APPA-REQ-F-090, APPA-REQ-F-091, APPA-REQ-F-092, APPA-REQ-F-093, APPA-REQ-F-094, APPA-REQ-F-095_
  - _Rules: APPA-BR-121, APPA-BR-122, APPA-BR-123, APPA-BR-124, APPA-BR-125, APPA-BR-126_
  - _After: APPA-C17-T2, APPA-C17-T3, APPA-C17-T4_
- [ ] 6. APPA-C17-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C17.json: 7 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-090, APPA-REQ-F-091, APPA-REQ-F-092, APPA-REQ-F-093, APPA-REQ-F-094, APPA-REQ-F-095_
  - _Criteria: APPA-C17-AC-01, APPA-C17-AC-02, APPA-C17-AC-03, APPA-C17-AC-04, APPA-C17-AC-05, APPA-C17-AC-06, APPA-C17-AC-07, APPA-C17-AC-08_
  - _Golden cases: APPA-C17-GD-01, APPA-C17-GD-02, APPA-C17-GD-03, APPA-C17-GD-04, APPA-C17-GD-05, APPA-C17-GD-06, APPA-C17-GD-07_
  - _After: APPA-C17-T1, APPA-C17-T2, APPA-C17-T3, APPA-C17-T4, APPA-C17-T5_
- [ ] 7. APPA-C17-T7 [compliance] Review the handling of money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-090, APPA-REQ-F-091, APPA-REQ-F-092, APPA-REQ-F-093, APPA-REQ-F-094, APPA-REQ-F-095_
  - _After: APPA-C17-T1, APPA-C17-T2, APPA-C17-T3, APPA-C17-T4, APPA-C17-T5_
