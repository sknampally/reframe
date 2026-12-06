# Implementation plan: Detect changes and decide whether to validate (APPA-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 81 of 152, money, security and audit. Money, security or audit, so last: it touches money, personal data; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. APPA-C08-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-042, APPA-REQ-F-043, APPA-REQ-F-044, APPA-REQ-F-045_
- [ ] 2. APPA-C08-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-042, APPA-REQ-F-043, APPA-REQ-F-045_
  - _Rules: APPA-BR-070, APPA-BR-071, APPA-BR-073_
  - _After: APPA-C08-T1_
- [ ] 3. APPA-C08-T3 [api] Build the services behind the screens
  - APPA-BR-072: Gate validation on the update state: in 'validated awaiting confirmation' or 'saved' skip the validator and return the form with no field errors.
  - _Requirements: APPA-REQ-F-044_
  - _Rules: APPA-BR-072_
  - _After: APPA-C08-T1, APPA-C08-T2_
- [ ] 4. APPA-C08-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - button "Review changes": Nothing changed: 'No change detected with respect to values fetched.'
  - _Requirements: APPA-REQ-F-042, APPA-REQ-F-043, APPA-REQ-F-044, APPA-REQ-F-045_
  - _Rules: APPA-BR-070, APPA-BR-071, APPA-BR-072, APPA-BR-073_
  - _After: APPA-C08-T2, APPA-C08-T3_
- [ ] 5. APPA-C08-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C08.json: 8 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-042, APPA-REQ-F-043, APPA-REQ-F-044, APPA-REQ-F-045_
  - _Criteria: APPA-C08-AC-01, APPA-C08-AC-02, APPA-C08-AC-03, APPA-C08-AC-04, APPA-C08-AC-05_
  - _Golden cases: APPA-C08-GD-01, APPA-C08-GD-02, APPA-C08-GD-03, APPA-C08-GD-04, APPA-C08-GD-05, APPA-C08-GD-06, APPA-C08-GD-07, APPA-C08-GD-08_
  - _After: APPA-C08-T1, APPA-C08-T2, APPA-C08-T3, APPA-C08-T4_
- [ ] 6. APPA-C08-T6 [compliance] Review the handling of money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-042, APPA-REQ-F-043, APPA-REQ-F-044, APPA-REQ-F-045_
  - _After: APPA-C08-T1, APPA-C08-T2, APPA-C08-T3, APPA-C08-T4_
