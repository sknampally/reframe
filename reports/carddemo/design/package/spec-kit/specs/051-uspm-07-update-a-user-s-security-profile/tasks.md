# Tasks: Update a user's security profile (USPM-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 128 of 152, money, security and audit. Money, security or audit, so last: it touches personal data, security, record updates; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] USPM-C07-T1 [data] Model the data the capability reads and writes. Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061, USPM-REQ-F-062, USPM-REQ-F-063, USPM-REQ-F-064, USPM-REQ-F-065, USPM-REQ-F-066, USPM-REQ-F-067, USPM-REQ-F-068, USPM-REQ-N-005.
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
- [ ] USPM-C07-T2 [business-rules] Implement the business rules. Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061, USPM-REQ-F-062, USPM-REQ-F-063, USPM-REQ-F-064, USPM-REQ-F-065, USPM-REQ-F-066, USPM-REQ-F-067, USPM-REQ-N-005. Rules: USPM-BR-069, USPM-BR-070, USPM-BR-071, USPM-BR-072, USPM-BR-073, USPM-BR-074, USPM-BR-075, USPM-BR-076, USPM-BR-077, USPM-BR-079. After: USPM-C07-T1.
  - Keep each business rule exactly as specified.
- [ ] USPM-C07-T3 [business-rules] Implement error handling and messages. Requirements: USPM-REQ-F-068. Rules: USPM-BR-078. After: USPM-C07-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] USPM-C07-T4 [api] Build the services behind the screens. Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061, USPM-REQ-F-062, USPM-REQ-F-063, USPM-REQ-F-064, USPM-REQ-F-065, USPM-REQ-F-066, USPM-REQ-F-067, USPM-REQ-F-068, USPM-REQ-N-005. Rules: USPM-BR-069, USPM-BR-070, USPM-BR-071, USPM-BR-072, USPM-BR-073, USPM-BR-074, USPM-BR-075, USPM-BR-076, USPM-BR-077, USPM-BR-078, USPM-BR-079. After: USPM-C07-T1, USPM-C07-T2, USPM-C07-T3.
  - Expose the rules as the service the screens call.
- [ ] USPM-C07-T5 [ui-modernization] Build the screen Edit user (S-USER-EDIT). Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061, USPM-REQ-F-062, USPM-REQ-F-063, USPM-REQ-F-064, USPM-REQ-F-065, USPM-REQ-F-066, USPM-REQ-F-067, USPM-REQ-F-068, USPM-REQ-N-005. Rules: USPM-BR-069, USPM-BR-070, USPM-BR-071, USPM-BR-072, USPM-BR-073, USPM-BR-074, USPM-BR-075, USPM-BR-076, USPM-BR-077, USPM-BR-078, USPM-BR-079. After: USPM-C07-T2, USPM-C07-T3, USPM-C07-T4.
  - To the prototype: ui-reference/index.html#/S-USER-EDIT.
  - display "User ID": Missing: 'User ID can NOT be empty...'; not on file: 'User ID NOT found...'
  - text "First name": 'First Name can NOT be empty...'
  - text "Last name": 'Last Name can NOT be empty...'
  - password "Password": 'Password can NOT be empty...'
  - radio "User type": 'User Type can NOT be empty...'
  - button "Save": Nothing changed: 'Please modify to update ...'
  - message "Save result"
- [ ] USPM-C07-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061, USPM-REQ-F-062, USPM-REQ-F-063, USPM-REQ-F-064, USPM-REQ-F-065, USPM-REQ-F-066, USPM-REQ-F-067, USPM-REQ-F-068, USPM-REQ-N-005. Criteria: USPM-C07-AC-01, USPM-C07-AC-02, USPM-C07-AC-03, USPM-C07-AC-04, USPM-C07-AC-05, USPM-C07-AC-06, USPM-C07-AC-07, USPM-C07-AC-08, USPM-C07-AC-09, USPM-C07-AC-10, USPM-C07-AC-11, USPM-C07-AC-12. Golden cases: USPM-C07-GD-01, USPM-C07-GD-02, USPM-C07-GD-03, USPM-C07-GD-04, USPM-C07-GD-05, USPM-C07-GD-06, USPM-C07-GD-07, USPM-C07-GD-08, USPM-C07-GD-09, USPM-C07-GD-10, USPM-C07-GD-11, USPM-C07-GD-12, USPM-C07-GD-13, USPM-C07-GD-14, USPM-C07-GD-15, USPM-C07-GD-16, USPM-C07-GD-17, USPM-C07-GD-18. After: USPM-C07-T1, USPM-C07-T2, USPM-C07-T3, USPM-C07-T4, USPM-C07-T5.
  - 12 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C07.json: 18 cases, 15 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] USPM-C07-T7 [compliance] Review the handling of personal data, security. Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061, USPM-REQ-F-062, USPM-REQ-F-063, USPM-REQ-F-064, USPM-REQ-F-065, USPM-REQ-F-066, USPM-REQ-F-067, USPM-REQ-F-068, USPM-REQ-N-005. After: USPM-C07-T1, USPM-C07-T2, USPM-C07-T3, USPM-C07-T4, USPM-C07-T5.
  - Check storage, logs, screens and audit against the rules.
