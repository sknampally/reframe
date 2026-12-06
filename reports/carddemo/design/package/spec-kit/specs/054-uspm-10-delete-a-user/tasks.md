# Tasks: Delete a user (USPM-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 131 of 152, money, security and audit. Money, security or audit, so last: it touches security, record updates; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] USPM-C10-T1 [data] Model the data the capability reads and writes. Requirements: USPM-REQ-F-079, USPM-REQ-F-080, USPM-REQ-F-081, USPM-REQ-F-082, USPM-REQ-F-083.
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
- [ ] USPM-C10-T2 [business-rules] Implement the business rules. Requirements: USPM-REQ-F-079, USPM-REQ-F-080. Rules: USPM-BR-092, USPM-BR-093, USPM-BR-094. After: USPM-C10-T1.
  - Keep each business rule exactly as specified.
- [ ] USPM-C10-T3 [business-rules] Implement error handling and messages. Requirements: USPM-REQ-F-082, USPM-REQ-F-083, USPM-REQ-F-081. Rules: USPM-BR-095, USPM-BR-096, USPM-BR-097. After: USPM-C10-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] USPM-C10-T4 [api] Build the services behind the screens. Requirements: USPM-REQ-F-079, USPM-REQ-F-080, USPM-REQ-F-081, USPM-REQ-F-082, USPM-REQ-F-083. Rules: USPM-BR-092, USPM-BR-093, USPM-BR-094, USPM-BR-095, USPM-BR-096, USPM-BR-097. After: USPM-C10-T1, USPM-C10-T2, USPM-C10-T3.
  - Expose the rules as the service the screens call.
- [ ] USPM-C10-T5 [ui-modernization] Build the screen Users (S-USER-LIST). Requirements: USPM-REQ-F-079, USPM-REQ-F-080, USPM-REQ-F-081, USPM-REQ-F-082, USPM-REQ-F-083. Rules: USPM-BR-092, USPM-BR-093, USPM-BR-094, USPM-BR-095, USPM-BR-096, USPM-BR-097. After: USPM-C10-T2, USPM-C10-T3, USPM-C10-T4.
  - To the prototype: ui-reference/index.html#/S-USER-LIST.
  - message "List message"
  - button "Delete user": User ID required: 'User ID can NOT be empty...'; already gone: 'User ID NOT found...'
- [ ] USPM-C10-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: USPM-REQ-F-079, USPM-REQ-F-080, USPM-REQ-F-081, USPM-REQ-F-082, USPM-REQ-F-083. Criteria: USPM-C10-AC-01, USPM-C10-AC-02, USPM-C10-AC-03, USPM-C10-AC-04, USPM-C10-AC-05, USPM-C10-AC-06. Golden cases: USPM-C10-GD-01, USPM-C10-GD-02, USPM-C10-GD-03, USPM-C10-GD-04, USPM-C10-GD-05, USPM-C10-GD-06, USPM-C10-GD-07, USPM-C10-GD-08, USPM-C10-GD-09, USPM-C10-GD-10, USPM-C10-GD-11, USPM-C10-GD-12, USPM-C10-GD-13. After: USPM-C10-T1, USPM-C10-T2, USPM-C10-T3, USPM-C10-T4, USPM-C10-T5.
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C10.json: 13 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] USPM-C10-T7 [compliance] Review the handling of security. Requirements: USPM-REQ-F-079, USPM-REQ-F-080, USPM-REQ-F-081, USPM-REQ-F-082, USPM-REQ-F-083. After: USPM-C10-T1, USPM-C10-T2, USPM-C10-T3, USPM-C10-T4, USPM-C10-T5.
  - Check storage, logs, screens and audit against the rules.
