# Tasks: Select a transaction from the list (OTEI-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 3 of 152, read-only. Read-only, so first: it touches reporting only; low risk. Follows Enter and check the account to view: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] OTEI-C03-T1 [data] Model the data the capability reads and writes. Requirements: OTEI-REQ-F-025, OTEI-REQ-F-026, OTEI-REQ-F-027, OTEI-REQ-F-028, OTEI-REQ-F-029.
  - Stored records (file records, tables or entities): CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
- [ ] OTEI-C03-T2 [business-rules] Implement the business rules. Requirements: OTEI-REQ-F-025, OTEI-REQ-F-027, OTEI-REQ-F-028, OTEI-REQ-F-029. Rules: OTEI-BR-025, OTEI-BR-027, OTEI-BR-028, OTEI-BR-029. After: OTEI-C03-T1.
  - Keep each business rule exactly as specified.
- [ ] OTEI-C03-T3 [api] Build the services behind the screens. Requirements: OTEI-REQ-F-026. Rules: OTEI-BR-026. After: OTEI-C03-T1, OTEI-C03-T2.
  - OTEI-BR-026: Each submission of the list carries the selection afresh. When no row is selected the selected transaction ID is cleared, so that no earlier selection is passed on to the details screen.
- [ ] OTEI-C03-T4 [ui-modernization] Build the screen Transactions (S-TRANSACTION-LIST). Requirements: OTEI-REQ-F-027, OTEI-REQ-F-028, OTEI-REQ-F-029. Rules: OTEI-BR-027, OTEI-BR-028, OTEI-BR-029. After: OTEI-C03-T2, OTEI-C03-T3.
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-LIST.
  - button "View": No selection letter is typed (legacy 'Invalid selection. Valid value is S'); empty rows have no action.
- [ ] OTEI-C03-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: OTEI-REQ-F-025, OTEI-REQ-F-026, OTEI-REQ-F-027, OTEI-REQ-F-028, OTEI-REQ-F-029. Criteria: OTEI-C03-AC-01, OTEI-C03-AC-02, OTEI-C03-AC-03, OTEI-C03-AC-04, OTEI-C03-AC-05, OTEI-C03-AC-06. Golden cases: OTEI-C03-GD-01, OTEI-C03-GD-02, OTEI-C03-GD-03, OTEI-C03-GD-04, OTEI-C03-GD-05, OTEI-C03-GD-06, OTEI-C03-GD-07, OTEI-C03-GD-08, OTEI-C03-GD-09. After: OTEI-C03-T1, OTEI-C03-T2, OTEI-C03-T3, OTEI-C03-T4.
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/OTEI-C03.json: 9 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
