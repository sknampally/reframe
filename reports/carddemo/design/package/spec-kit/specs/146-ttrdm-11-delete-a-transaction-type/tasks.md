# Tasks: Delete a transaction type (TTRDM-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 52 of 152, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] TTRDM-C11-T1 [data] Model the data the capability reads and writes. Requirements: TTRDM-REQ-F-121, TTRDM-REQ-F-122, TTRDM-REQ-F-123, TTRDM-REQ-F-124, TTRDM-REQ-F-125.
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
- [ ] TTRDM-C11-T2 [business-rules] Implement the business rules. Requirements: TTRDM-REQ-F-121, TTRDM-REQ-F-122, TTRDM-REQ-F-123. Rules: TTRDM-BR-135, TTRDM-BR-136, TTRDM-BR-137. After: TTRDM-C11-T1.
  - Keep each business rule exactly as specified.
- [ ] TTRDM-C11-T3 [business-rules] Implement error handling and messages. Requirements: TTRDM-REQ-F-124, TTRDM-REQ-F-125. Rules: TTRDM-BR-138, TTRDM-BR-139. After: TTRDM-C11-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] TTRDM-C11-T4 [api] Build the services behind the screens. Requirements: TTRDM-REQ-F-121, TTRDM-REQ-F-122, TTRDM-REQ-F-123, TTRDM-REQ-F-124, TTRDM-REQ-F-125. Rules: TTRDM-BR-135, TTRDM-BR-136, TTRDM-BR-137, TTRDM-BR-138, TTRDM-BR-139. After: TTRDM-C11-T1, TTRDM-C11-T2, TTRDM-C11-T3.
  - Expose the rules as the service the screens call.
- [ ] TTRDM-C11-T5 [ui-modernization] Build the screen Transaction type (S-TRAN-TYPE-EDIT). Requirements: TTRDM-REQ-F-121, TTRDM-REQ-F-122, TTRDM-REQ-F-124. Rules: TTRDM-BR-135, TTRDM-BR-136, TTRDM-BR-138. After: TTRDM-C11-T2, TTRDM-C11-T3, TTRDM-C11-T4.
  - To the prototype: ui-reference/index.html#/S-TRAN-TYPE-EDIT.
  - button "Delete"
  - dialog "Delete transaction type?"
- [ ] TTRDM-C11-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: TTRDM-REQ-F-121, TTRDM-REQ-F-122, TTRDM-REQ-F-123, TTRDM-REQ-F-124, TTRDM-REQ-F-125. Criteria: TTRDM-C11-AC-01, TTRDM-C11-AC-02, TTRDM-C11-AC-03, TTRDM-C11-AC-04, TTRDM-C11-AC-05. Golden cases: TTRDM-C11-GD-01, TTRDM-C11-GD-02, TTRDM-C11-GD-03, TTRDM-C11-GD-04, TTRDM-C11-GD-05, TTRDM-C11-GD-06. After: TTRDM-C11-T1, TTRDM-C11-T2, TTRDM-C11-T3, TTRDM-C11-T4, TTRDM-C11-T5.
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C11.json: 6 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
