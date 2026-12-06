# Implementation plan: Cancel pending work and restart (TTRDM-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 8 of 152, read-only. Read-only, so first: it touches nothing on the list; low risk. Follows Enter and check the account to view: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

- [ ] 1. TTRDM-C12-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-126, TTRDM-REQ-F-127, TTRDM-REQ-F-128, TTRDM-REQ-F-129, TTRDM-REQ-F-130, TTRDM-REQ-F-131, TTRDM-REQ-F-132_
- [ ] 2. TTRDM-C12-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-126, TTRDM-REQ-F-127, TTRDM-REQ-F-129, TTRDM-REQ-F-131_
  - _Rules: TTRDM-BR-140, TTRDM-BR-141, TTRDM-BR-142, TTRDM-BR-145_
  - _After: TTRDM-C12-T1_
- [ ] 3. TTRDM-C12-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: TTRDM-REQ-F-126, TTRDM-REQ-F-127, TTRDM-REQ-F-129, TTRDM-REQ-F-131_
  - _Rules: TTRDM-BR-140, TTRDM-BR-141, TTRDM-BR-142, TTRDM-BR-145_
  - _After: TTRDM-C12-T1, TTRDM-C12-T2_
- [ ] 4. TTRDM-C12-T4 [ui-modernization] Build the screen Transaction type (S-TRAN-TYPE-EDIT)
  - To the prototype: ui-reference/index.html#/S-TRAN-TYPE-EDIT.
  - button "Find": Unknown code: 'No record found for this key in database'; the page then offers to add it.
  - button "Cancel"
  - message "Page message": Only the actions enabled for the current step work; any other key processes nothing and the page says 'Invalid key pressed'.
  - _Requirements: TTRDM-REQ-F-126, TTRDM-REQ-F-127, TTRDM-REQ-F-129, TTRDM-REQ-F-130, TTRDM-REQ-F-128, TTRDM-REQ-F-132_
  - _Rules: TTRDM-BR-140, TTRDM-BR-141, TTRDM-BR-142, TTRDM-BR-143, TTRDM-BR-144, TTRDM-BR-146_
  - _After: TTRDM-C12-T2, TTRDM-C12-T3_
- [ ] 5. TTRDM-C12-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C12.json: 10 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-126, TTRDM-REQ-F-127, TTRDM-REQ-F-128, TTRDM-REQ-F-129, TTRDM-REQ-F-130, TTRDM-REQ-F-131, TTRDM-REQ-F-132_
  - _Criteria: TTRDM-C12-AC-01, TTRDM-C12-AC-02, TTRDM-C12-AC-03, TTRDM-C12-AC-04, TTRDM-C12-AC-05, TTRDM-C12-AC-06, TTRDM-C12-AC-07_
  - _Golden cases: TTRDM-C12-GD-01, TTRDM-C12-GD-02, TTRDM-C12-GD-03, TTRDM-C12-GD-04, TTRDM-C12-GD-05, TTRDM-C12-GD-06, TTRDM-C12-GD-07, TTRDM-C12-GD-08, TTRDM-C12-GD-09, TTRDM-C12-GD-10_
  - _After: TTRDM-C12-T1, TTRDM-C12-T2, TTRDM-C12-T3, TTRDM-C12-T4_
