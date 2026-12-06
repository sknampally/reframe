# Tasks: Navigate and leave the card update screen (CCRM-C13)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 45 of 152, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CCRM-C13-T1 [data] Model the data the capability reads and writes. Requirements: CCRM-REQ-F-125, CCRM-REQ-F-126, CCRM-REQ-F-127, CCRM-REQ-F-128, CCRM-REQ-F-129.
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
- [ ] CCRM-C13-T2 [business-rules] Implement the business rules. Requirements: CCRM-REQ-F-127. Rules: CCRM-BR-140, CCRM-BR-141. After: CCRM-C13-T1.
  - Keep each business rule exactly as specified.
- [ ] CCRM-C13-T3 [api] Build the services behind the screens. Requirements: CCRM-REQ-F-129. Rules: CCRM-BR-142. After: CCRM-C13-T1, CCRM-C13-T2.
  - CCRM-BR-142: When navigation returns from Edit card to Cards, do not pass the edited account and card numbers back as a filter or selection: the Cards screen reloads with no account or card selected (the legacy zeroes both values in the hand-back).
- [ ] CCRM-C13-T4 [ui-modernization] Build the screen Edit card (S-CARD-EDIT). Requirements: CCRM-REQ-F-125, CCRM-REQ-F-126, CCRM-REQ-F-129, CCRM-REQ-F-128. Rules: CCRM-BR-132, CCRM-BR-138, CCRM-BR-139, CCRM-BR-140, CCRM-BR-142. After: CCRM-C13-T2, CCRM-C13-T3.
  - To the prototype: ui-reference/index.html#/S-CARD-EDIT.
  - button "Save changes"
  - button "Cancel changes"
  - link "Back to cards"
- [ ] CCRM-C13-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: CCRM-REQ-F-125, CCRM-REQ-F-126, CCRM-REQ-F-127, CCRM-REQ-F-128, CCRM-REQ-F-129. Criteria: CCRM-C13-AC-01, CCRM-C13-AC-02, CCRM-C13-AC-03, CCRM-C13-AC-04, CCRM-C13-AC-05, CCRM-C13-AC-06. Golden cases: CCRM-C13-GD-01, CCRM-C13-GD-02, CCRM-C13-GD-03. After: CCRM-C13-T1, CCRM-C13-T2, CCRM-C13-T3, CCRM-C13-T4.
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C13.json: 3 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] CCRM-C13-T6 [compliance] Review the handling of card data. Requirements: CCRM-REQ-F-125, CCRM-REQ-F-126, CCRM-REQ-F-127, CCRM-REQ-F-128, CCRM-REQ-F-129. After: CCRM-C13-T1, CCRM-C13-T2, CCRM-C13-T3, CCRM-C13-T4.
  - Check storage, logs, screens and audit against the rules.
