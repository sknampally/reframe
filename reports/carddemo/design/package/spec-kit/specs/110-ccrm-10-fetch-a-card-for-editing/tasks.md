# Tasks: Fetch a card for editing (CCRM-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 42 of 152, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CCRM-C10-T1 [data] Model the data the capability reads and writes. Requirements: CCRM-REQ-F-108, CCRM-REQ-F-109, CCRM-REQ-F-110.
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
- [ ] CCRM-C10-T2 [business-rules] Implement the business rules. Requirements: CCRM-REQ-F-108, CCRM-REQ-F-109. Rules: CCRM-BR-121. After: CCRM-C10-T1.
  - Keep each business rule exactly as specified.
- [ ] CCRM-C10-T3 [business-rules] Implement error handling and messages. Requirements: CCRM-REQ-F-110. Rules: CCRM-BR-122. After: CCRM-C10-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] CCRM-C10-T4 [api] Build the services behind the screens. Requirements: CCRM-REQ-F-108, CCRM-REQ-F-109, CCRM-REQ-F-110. Rules: CCRM-BR-121, CCRM-BR-122. After: CCRM-C10-T1, CCRM-C10-T2, CCRM-C10-T3.
  - Expose the rules as the service the screens call.
- [ ] CCRM-C10-T5 [ui-modernization] Build the screen Edit card (S-CARD-EDIT). Requirements: CCRM-REQ-F-109. Rules: CCRM-BR-121. After: CCRM-C10-T2, CCRM-C10-T3, CCRM-C10-T4.
  - To the prototype: ui-reference/index.html#/S-CARD-EDIT.
  - button "Find card"
  - button "Cancel changes"
- [ ] CCRM-C10-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: CCRM-REQ-F-108, CCRM-REQ-F-109, CCRM-REQ-F-110. Criteria: CCRM-C10-AC-01, CCRM-C10-AC-02, CCRM-C10-AC-03. Golden cases: CCRM-C10-GD-01, CCRM-C10-GD-02, CCRM-C10-GD-03. After: CCRM-C10-T1, CCRM-C10-T2, CCRM-C10-T3, CCRM-C10-T4, CCRM-C10-T5.
  - 3 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C10.json: 3 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] CCRM-C10-T7 [compliance] Review the handling of card data. Requirements: CCRM-REQ-F-108, CCRM-REQ-F-109, CCRM-REQ-F-110. After: CCRM-C10-T1, CCRM-C10-T2, CCRM-C10-T3, CCRM-C10-T4, CCRM-C10-T5.
  - Check storage, logs, screens and audit against the rules.
