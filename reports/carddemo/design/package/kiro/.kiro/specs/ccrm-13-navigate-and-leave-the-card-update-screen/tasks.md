# Implementation plan: Navigate and leave the card update screen (CCRM-C13)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 45 of 152, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] 1. CCRM-C13-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-125, CCRM-REQ-F-126, CCRM-REQ-F-127, CCRM-REQ-F-128, CCRM-REQ-F-129_
- [ ] 2. CCRM-C13-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-127_
  - _Rules: CCRM-BR-140, CCRM-BR-141_
  - _After: CCRM-C13-T1_
- [ ] 3. CCRM-C13-T3 [api] Build the services behind the screens
  - CCRM-BR-142: When navigation returns from Edit card to Cards, do not pass the edited account and card numbers back as a filter or selection: the Cards screen reloads with no account or card selected (the legacy zeroes both values in the hand-back).
  - _Requirements: CCRM-REQ-F-129_
  - _Rules: CCRM-BR-142_
  - _After: CCRM-C13-T1, CCRM-C13-T2_
- [ ] 4. CCRM-C13-T4 [ui-modernization] Build the screen Edit card (S-CARD-EDIT)
  - To the prototype: ui-reference/index.html#/S-CARD-EDIT.
  - button "Save changes"
  - button "Cancel changes"
  - link "Back to cards"
  - _Requirements: CCRM-REQ-F-125, CCRM-REQ-F-126, CCRM-REQ-F-129, CCRM-REQ-F-128_
  - _Rules: CCRM-BR-132, CCRM-BR-138, CCRM-BR-139, CCRM-BR-140, CCRM-BR-142_
  - _After: CCRM-C13-T2, CCRM-C13-T3_
- [ ] 5. CCRM-C13-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C13.json: 3 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-125, CCRM-REQ-F-126, CCRM-REQ-F-127, CCRM-REQ-F-128, CCRM-REQ-F-129_
  - _Criteria: CCRM-C13-AC-01, CCRM-C13-AC-02, CCRM-C13-AC-03, CCRM-C13-AC-04, CCRM-C13-AC-05, CCRM-C13-AC-06_
  - _Golden cases: CCRM-C13-GD-01, CCRM-C13-GD-02, CCRM-C13-GD-03_
  - _After: CCRM-C13-T1, CCRM-C13-T2, CCRM-C13-T3, CCRM-C13-T4_
- [ ] 6. CCRM-C13-T6 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-125, CCRM-REQ-F-126, CCRM-REQ-F-127, CCRM-REQ-F-128, CCRM-REQ-F-129_
  - _After: CCRM-C13-T1, CCRM-C13-T2, CCRM-C13-T3, CCRM-C13-T4_
