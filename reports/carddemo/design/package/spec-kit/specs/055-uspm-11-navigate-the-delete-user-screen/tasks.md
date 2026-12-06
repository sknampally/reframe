# Tasks: Navigate the Delete User screen (USPM-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 132 of 152, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] USPM-C11-T1 [data] Model the data the capability reads and writes. Requirements: USPM-REQ-F-084, USPM-REQ-F-085, USPM-REQ-F-086, USPM-REQ-F-087.
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
- [ ] USPM-C11-T2 [api] Build the services behind the screens. Requirements: USPM-REQ-F-084, USPM-REQ-F-085, USPM-REQ-F-086, USPM-REQ-F-087. Rules: USPM-BR-098, USPM-BR-099, USPM-BR-100, USPM-BR-101. After: USPM-C11-T1.
  - Expose the rules as the service the screens call.
- [ ] USPM-C11-T3 [ui-modernization] Build the screen Users (S-USER-LIST). Requirements: USPM-REQ-F-084, USPM-REQ-F-085, USPM-REQ-F-086, USPM-REQ-F-087. Rules: USPM-BR-098, USPM-BR-099, USPM-BR-100, USPM-BR-101. After: USPM-C11-T2.
  - To the prototype: ui-reference/index.html#/S-USER-LIST.
  - button "Delete user": User ID required: 'User ID can NOT be empty...'; already gone: 'User ID NOT found...'
  - button "Cancel"
- [ ] USPM-C11-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: USPM-REQ-F-084, USPM-REQ-F-085, USPM-REQ-F-086, USPM-REQ-F-087. Criteria: USPM-C11-AC-01, USPM-C11-AC-02, USPM-C11-AC-03, USPM-C11-AC-04. Golden cases: USPM-C11-GD-01, USPM-C11-GD-02, USPM-C11-GD-03, USPM-C11-GD-04, USPM-C11-GD-05, USPM-C11-GD-06, USPM-C11-GD-07. After: USPM-C11-T1, USPM-C11-T2, USPM-C11-T3.
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C11.json: 7 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] USPM-C11-T5 [compliance] Review the handling of security. Requirements: USPM-REQ-F-084, USPM-REQ-F-085, USPM-REQ-F-086, USPM-REQ-F-087. After: USPM-C11-T1, USPM-C11-T2, USPM-C11-T3.
  - Check storage, logs, screens and audit against the rules.
