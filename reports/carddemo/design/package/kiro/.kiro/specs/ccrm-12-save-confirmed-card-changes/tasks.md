# Implementation plan: Save confirmed card changes (CCRM-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 44 of 152, updates. It changes data, so after the read-only capabilities: it touches card data, personal data, record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] 1. CCRM-C12-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-118, CCRM-REQ-F-119, CCRM-REQ-F-120, CCRM-REQ-F-121, CCRM-REQ-F-122, CCRM-REQ-F-123, CCRM-REQ-F-124_
- [ ] 2. CCRM-C12-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-121, CCRM-REQ-F-122_
  - _Rules: CCRM-BR-131, CCRM-BR-135_
  - _After: CCRM-C12-T1_
- [ ] 3. CCRM-C12-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CCRM-REQ-F-119, CCRM-REQ-F-124, CCRM-REQ-F-123_
  - _Rules: CCRM-BR-133, CCRM-BR-136, CCRM-BR-137_
  - _After: CCRM-C12-T1_
- [ ] 4. CCRM-C12-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CCRM-REQ-F-119, CCRM-REQ-F-121, CCRM-REQ-F-122, CCRM-REQ-F-123, CCRM-REQ-F-124_
  - _Rules: CCRM-BR-131, CCRM-BR-133, CCRM-BR-135, CCRM-BR-136, CCRM-BR-137_
  - _After: CCRM-C12-T1, CCRM-C12-T2, CCRM-C12-T3_
- [ ] 5. CCRM-C12-T5 [ui-modernization] Build the screen Edit card (S-CARD-EDIT)
  - To the prototype: ui-reference/index.html#/S-CARD-EDIT.
  - button "Save changes"
  - dialog "Confirm card changes"
  - message "Save result"
  - _Requirements: CCRM-REQ-F-123, CCRM-REQ-F-124, CCRM-REQ-F-118, CCRM-REQ-F-120_
  - _Rules: CCRM-BR-132, CCRM-BR-134, CCRM-BR-136, CCRM-BR-137_
  - _After: CCRM-C12-T2, CCRM-C12-T3, CCRM-C12-T4_
- [ ] 6. CCRM-C12-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C12.json: 12 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-118, CCRM-REQ-F-119, CCRM-REQ-F-120, CCRM-REQ-F-121, CCRM-REQ-F-122, CCRM-REQ-F-123, CCRM-REQ-F-124_
  - _Criteria: CCRM-C12-AC-01, CCRM-C12-AC-02, CCRM-C12-AC-03, CCRM-C12-AC-04, CCRM-C12-AC-05, CCRM-C12-AC-06_
  - _Golden cases: CCRM-C12-GD-01, CCRM-C12-GD-02, CCRM-C12-GD-03, CCRM-C12-GD-04, CCRM-C12-GD-05, CCRM-C12-GD-06, CCRM-C12-GD-07, CCRM-C12-GD-08, CCRM-C12-GD-09, CCRM-C12-GD-10, CCRM-C12-GD-11, CCRM-C12-GD-12_
  - _After: CCRM-C12-T1, CCRM-C12-T2, CCRM-C12-T3, CCRM-C12-T4, CCRM-C12-T5_
- [ ] 7. CCRM-C12-T7 [compliance] Review the handling of card data, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-118, CCRM-REQ-F-119, CCRM-REQ-F-120, CCRM-REQ-F-121, CCRM-REQ-F-122, CCRM-REQ-F-123, CCRM-REQ-F-124_
  - _After: CCRM-C12-T1, CCRM-C12-T2, CCRM-C12-T3, CCRM-C12-T4, CCRM-C12-T5_
