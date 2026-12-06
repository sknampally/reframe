# Implementation plan: Allow only the keys valid at each step (TTRDM-C13)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 9 of 152, read-only. Read-only, so first: it touches nothing on the list; low risk. Follows Enter and check the account to view: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

- [ ] 1. TTRDM-C13-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-133, TTRDM-REQ-F-134, TTRDM-REQ-F-135, TTRDM-REQ-F-136_
- [ ] 2. TTRDM-C13-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-133, TTRDM-REQ-F-134, TTRDM-REQ-F-135_
  - _Rules: TTRDM-BR-147, TTRDM-BR-148, TTRDM-BR-149_
  - _After: TTRDM-C13-T1_
- [ ] 3. TTRDM-C13-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: TTRDM-REQ-F-133, TTRDM-REQ-F-134, TTRDM-REQ-F-135_
  - _Rules: TTRDM-BR-147, TTRDM-BR-148, TTRDM-BR-149_
  - _After: TTRDM-C13-T1, TTRDM-C13-T2_
- [ ] 4. TTRDM-C13-T4 [ui-modernization] Build the screen Transaction type (S-TRAN-TYPE-EDIT)
  - To the prototype: ui-reference/index.html#/S-TRAN-TYPE-EDIT.
  - button "Save"
  - button "Delete"
  - button "Cancel"
  - link "Back to transaction types"
  - message "Page message": Only the actions enabled for the current step work; any other key processes nothing and the page says 'Invalid key pressed'.
  - _Requirements: TTRDM-REQ-F-133, TTRDM-REQ-F-134, TTRDM-REQ-F-135, TTRDM-REQ-F-136_
  - _Rules: TTRDM-BR-147, TTRDM-BR-148, TTRDM-BR-149, TTRDM-BR-150_
  - _After: TTRDM-C13-T2, TTRDM-C13-T3_
- [ ] 5. TTRDM-C13-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 3 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C13.json: 10 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-133, TTRDM-REQ-F-134, TTRDM-REQ-F-135, TTRDM-REQ-F-136_
  - _Criteria: TTRDM-C13-AC-01, TTRDM-C13-AC-02, TTRDM-C13-AC-03_
  - _Golden cases: TTRDM-C13-GD-01, TTRDM-C13-GD-02, TTRDM-C13-GD-03, TTRDM-C13-GD-04, TTRDM-C13-GD-05, TTRDM-C13-GD-06, TTRDM-C13-GD-07, TTRDM-C13-GD-08, TTRDM-C13-GD-09, TTRDM-C13-GD-10_
  - _After: TTRDM-C13-T1, TTRDM-C13-T2, TTRDM-C13-T3, TTRDM-C13-T4_
