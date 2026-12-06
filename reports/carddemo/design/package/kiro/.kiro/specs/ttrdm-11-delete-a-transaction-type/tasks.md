# Implementation plan: Delete a transaction type (TTRDM-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 52 of 152, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.

- [ ] 1. TTRDM-C11-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-121, TTRDM-REQ-F-122, TTRDM-REQ-F-123, TTRDM-REQ-F-124, TTRDM-REQ-F-125_
- [ ] 2. TTRDM-C11-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-121, TTRDM-REQ-F-122, TTRDM-REQ-F-123_
  - _Rules: TTRDM-BR-135, TTRDM-BR-136, TTRDM-BR-137_
  - _After: TTRDM-C11-T1_
- [ ] 3. TTRDM-C11-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-124, TTRDM-REQ-F-125_
  - _Rules: TTRDM-BR-138, TTRDM-BR-139_
  - _After: TTRDM-C11-T1_
- [ ] 4. TTRDM-C11-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: TTRDM-REQ-F-121, TTRDM-REQ-F-122, TTRDM-REQ-F-123, TTRDM-REQ-F-124, TTRDM-REQ-F-125_
  - _Rules: TTRDM-BR-135, TTRDM-BR-136, TTRDM-BR-137, TTRDM-BR-138, TTRDM-BR-139_
  - _After: TTRDM-C11-T1, TTRDM-C11-T2, TTRDM-C11-T3_
- [ ] 5. TTRDM-C11-T5 [ui-modernization] Build the screen Transaction type (S-TRAN-TYPE-EDIT)
  - To the prototype: ui-reference/index.html#/S-TRAN-TYPE-EDIT.
  - button "Delete"
  - dialog "Delete transaction type?"
  - _Requirements: TTRDM-REQ-F-121, TTRDM-REQ-F-122, TTRDM-REQ-F-124_
  - _Rules: TTRDM-BR-135, TTRDM-BR-136, TTRDM-BR-138_
  - _After: TTRDM-C11-T2, TTRDM-C11-T3, TTRDM-C11-T4_
- [ ] 6. TTRDM-C11-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C11.json: 6 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-121, TTRDM-REQ-F-122, TTRDM-REQ-F-123, TTRDM-REQ-F-124, TTRDM-REQ-F-125_
  - _Criteria: TTRDM-C11-AC-01, TTRDM-C11-AC-02, TTRDM-C11-AC-03, TTRDM-C11-AC-04, TTRDM-C11-AC-05_
  - _Golden cases: TTRDM-C11-GD-01, TTRDM-C11-GD-02, TTRDM-C11-GD-03, TTRDM-C11-GD-04, TTRDM-C11-GD-05, TTRDM-C11-GD-06_
  - _After: TTRDM-C11-T1, TTRDM-C11-T2, TTRDM-C11-T3, TTRDM-C11-T4, TTRDM-C11-T5_
