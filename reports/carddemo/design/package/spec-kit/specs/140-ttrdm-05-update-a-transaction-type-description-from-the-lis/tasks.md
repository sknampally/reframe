# Tasks: Update a transaction type description from the list (TTRDM-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 48 of 152, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] TTRDM-C05-T1 [data] Model the data the capability reads and writes. Requirements: TTRDM-REQ-F-062, TTRDM-REQ-F-063, TTRDM-REQ-F-064, TTRDM-REQ-F-065, TTRDM-REQ-F-066, TTRDM-REQ-F-067.
  - Stored records (file records, tables or entities): TRANSACTION_TYPE (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSDB2RPY, CSDB2RWY, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
- [ ] TTRDM-C05-T2 [business-rules] Implement the business rules. Requirements: TTRDM-REQ-F-062, TTRDM-REQ-F-063. Rules: TTRDM-BR-070, TTRDM-BR-071. After: TTRDM-C05-T1.
  - Keep each business rule exactly as specified.
- [ ] TTRDM-C05-T3 [business-rules] Implement error handling and messages. Requirements: TTRDM-REQ-F-065, TTRDM-REQ-F-066, TTRDM-REQ-F-067, TTRDM-REQ-F-064. Rules: TTRDM-BR-072, TTRDM-BR-073, TTRDM-BR-074, TTRDM-BR-075. After: TTRDM-C05-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] TTRDM-C05-T4 [api] Build the services behind the screens. Requirements: TTRDM-REQ-F-062, TTRDM-REQ-F-063, TTRDM-REQ-F-064, TTRDM-REQ-F-065, TTRDM-REQ-F-066, TTRDM-REQ-F-067. Rules: TTRDM-BR-070, TTRDM-BR-071, TTRDM-BR-072, TTRDM-BR-073, TTRDM-BR-074, TTRDM-BR-075. After: TTRDM-C05-T1, TTRDM-C05-T2, TTRDM-C05-T3.
  - Expose the rules as the service the screens call.
- [ ] TTRDM-C05-T5 [ui-modernization] Build the screen Transaction types (S-TRAN-TYPE-LIST). Requirements: TTRDM-REQ-F-063. Rules: TTRDM-BR-071. After: TTRDM-C05-T2, TTRDM-C05-T3, TTRDM-C05-T4.
  - To the prototype: ui-reference/index.html#/S-TRAN-TYPE-LIST.
  - button "Save description": The save is honoured only while an update is pending and nothing changed since the prompt.
  - message "Page message"
- [ ] TTRDM-C05-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: TTRDM-REQ-F-062, TTRDM-REQ-F-063, TTRDM-REQ-F-064, TTRDM-REQ-F-065, TTRDM-REQ-F-066, TTRDM-REQ-F-067. Criteria: TTRDM-C05-AC-01, TTRDM-C05-AC-02, TTRDM-C05-AC-03, TTRDM-C05-AC-04, TTRDM-C05-AC-05, TTRDM-C05-AC-06, TTRDM-C05-AC-07. Golden cases: TTRDM-C05-GD-01, TTRDM-C05-GD-02, TTRDM-C05-GD-03, TTRDM-C05-GD-04, TTRDM-C05-GD-05, TTRDM-C05-GD-06, TTRDM-C05-GD-07, TTRDM-C05-GD-08, TTRDM-C05-GD-09, TTRDM-C05-GD-10, TTRDM-C05-GD-11. After: TTRDM-C05-T1, TTRDM-C05-T2, TTRDM-C05-T3, TTRDM-C05-T4, TTRDM-C05-T5.
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C05.json: 11 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
