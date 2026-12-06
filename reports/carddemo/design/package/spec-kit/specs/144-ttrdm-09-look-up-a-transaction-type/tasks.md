# Tasks: Look up a transaction type (TTRDM-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 7 of 152, read-only. Read-only, so first: it touches reporting only; low risk. Follows Enter and check the account to view: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] TTRDM-C09-T1 [data] Model the data the capability reads and writes. Requirements: TTRDM-REQ-F-108, TTRDM-REQ-F-109, TTRDM-REQ-F-110, TTRDM-REQ-F-111.
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
- [ ] TTRDM-C09-T2 [business-rules] Implement the business rules. Requirements: TTRDM-REQ-F-108, TTRDM-REQ-F-109. Rules: TTRDM-BR-121, TTRDM-BR-122. After: TTRDM-C09-T1.
  - Keep each business rule exactly as specified.
- [ ] TTRDM-C09-T3 [business-rules] Implement error handling and messages. Requirements: TTRDM-REQ-F-110. Rules: TTRDM-BR-123. After: TTRDM-C09-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] TTRDM-C09-T4 [api] Build the services behind the screens. Requirements: TTRDM-REQ-F-111. Rules: TTRDM-BR-124. After: TTRDM-C09-T1, TTRDM-C09-T2, TTRDM-C09-T3.
  - TTRDM-BR-124: A keyed lookup by type code; the response carries the stored code and description as the original values (cleared when not found), which the client sends back with later edits so the service can detect changes.
- [ ] TTRDM-C09-T5 [ui-modernization] Build the screen Transaction type (S-TRAN-TYPE-EDIT). Requirements: TTRDM-REQ-F-108, TTRDM-REQ-F-109. Rules: TTRDM-BR-121, TTRDM-BR-122. After: TTRDM-C09-T2, TTRDM-C09-T3, TTRDM-C09-T4.
  - To the prototype: ui-reference/index.html#/S-TRAN-TYPE-EDIT.
  - button "Find": Unknown code: 'No record found for this key in database'; the page then offers to add it.
- [ ] TTRDM-C09-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: TTRDM-REQ-F-108, TTRDM-REQ-F-109, TTRDM-REQ-F-110, TTRDM-REQ-F-111. Criteria: TTRDM-C09-AC-01, TTRDM-C09-AC-02, TTRDM-C09-AC-03, TTRDM-C09-AC-04, TTRDM-C09-AC-05. Golden cases: TTRDM-C09-GD-01, TTRDM-C09-GD-02, TTRDM-C09-GD-03, TTRDM-C09-GD-04. After: TTRDM-C09-T1, TTRDM-C09-T2, TTRDM-C09-T3, TTRDM-C09-T4, TTRDM-C09-T5.
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C09.json: 4 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
