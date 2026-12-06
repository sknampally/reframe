# Tasks: Update a user (USPM-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 126 of 152, money, security and audit. Money, security or audit, so last: it touches personal data, security, record updates; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] USPM-C05-T1 [data] Model the data the capability reads and writes. Requirements: USPM-REQ-F-050, USPM-REQ-F-051, USPM-REQ-F-052.
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
- [ ] USPM-C05-T2 [business-rules] Implement the business rules. Requirements: USPM-REQ-F-051. Rules: USPM-BR-059. After: USPM-C05-T1.
  - Keep each business rule exactly as specified.
- [ ] USPM-C05-T3 [business-rules] Implement error handling and messages. Requirements: USPM-REQ-F-052. Rules: USPM-BR-060. After: USPM-C05-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] USPM-C05-T4 [api] Build the services behind the screens. Requirements: USPM-REQ-F-051, USPM-REQ-F-052. Rules: USPM-BR-059, USPM-BR-060. After: USPM-C05-T1, USPM-C05-T2, USPM-C05-T3.
  - Expose the rules as the service the screens call.
- [ ] USPM-C05-T5 [ui-modernization] Build the screen Edit user (S-USER-EDIT). Requirements: USPM-REQ-F-050, USPM-REQ-F-051, USPM-REQ-F-052. Rules: USPM-BR-058, USPM-BR-059, USPM-BR-060. After: USPM-C05-T2, USPM-C05-T3, USPM-C05-T4.
  - To the prototype: ui-reference/index.html#/S-USER-EDIT.
  - display "User ID": Missing: 'User ID can NOT be empty...'; not on file: 'User ID NOT found...'
  - button "Save": Nothing changed: 'Please modify to update ...'
  - message "Save result"
- [ ] USPM-C05-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: USPM-REQ-F-050, USPM-REQ-F-051, USPM-REQ-F-052. Criteria: USPM-C05-AC-01, USPM-C05-AC-02. Golden cases: USPM-C05-GD-01, USPM-C05-GD-02. After: USPM-C05-T1, USPM-C05-T2, USPM-C05-T3, USPM-C05-T4, USPM-C05-T5.
  - 2 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C05.json: 2 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] USPM-C05-T7 [compliance] Review the handling of personal data, security. Requirements: USPM-REQ-F-050, USPM-REQ-F-051, USPM-REQ-F-052. After: USPM-C05-T1, USPM-C05-T2, USPM-C05-T3, USPM-C05-T4, USPM-C05-T5.
  - Check storage, logs, screens and audit against the rules.
