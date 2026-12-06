# Tasks: Look up a user for update (USPM-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 127 of 152, money, security and audit. Money, security or audit, so last: it touches personal data, security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] USPM-C06-T1 [data] Model the data the capability reads and writes. Requirements: USPM-REQ-F-053, USPM-REQ-F-054, USPM-REQ-F-055, USPM-REQ-F-056, USPM-REQ-F-057, USPM-REQ-F-058, USPM-REQ-N-004.
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
- [ ] USPM-C06-T2 [business-rules] Implement the business rules. Requirements: USPM-REQ-F-053, USPM-REQ-F-054, USPM-REQ-F-057, USPM-REQ-N-004. Rules: USPM-BR-061, USPM-BR-062, USPM-BR-066, USPM-BR-068. After: USPM-C06-T1.
  - Keep each business rule exactly as specified.
- [ ] USPM-C06-T3 [business-rules] Implement error handling and messages. Requirements: USPM-REQ-F-058, USPM-REQ-F-055, USPM-REQ-F-056. Rules: USPM-BR-063, USPM-BR-064, USPM-BR-065, USPM-BR-067. After: USPM-C06-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] USPM-C06-T4 [api] Build the services behind the screens. Requirements: USPM-REQ-F-053, USPM-REQ-F-054, USPM-REQ-F-055, USPM-REQ-F-056, USPM-REQ-F-057, USPM-REQ-F-058, USPM-REQ-N-004. Rules: USPM-BR-061, USPM-BR-062, USPM-BR-063, USPM-BR-064, USPM-BR-065, USPM-BR-066, USPM-BR-067, USPM-BR-068. After: USPM-C06-T1, USPM-C06-T2, USPM-C06-T3.
  - Expose the rules as the service the screens call.
- [ ] USPM-C06-T5 [ui-modernization] Build the screen Edit user (S-USER-EDIT). Requirements: USPM-REQ-F-054, USPM-REQ-F-055, USPM-REQ-F-056, USPM-REQ-F-057, USPM-REQ-F-058, USPM-REQ-N-004. Rules: USPM-BR-062, USPM-BR-063, USPM-BR-064, USPM-BR-065, USPM-BR-066, USPM-BR-067, USPM-BR-068. After: USPM-C06-T2, USPM-C06-T3, USPM-C06-T4.
  - To the prototype: ui-reference/index.html#/S-USER-EDIT.
  - form "User details"
  - display "User ID": Missing: 'User ID can NOT be empty...'; not on file: 'User ID NOT found...'
  - password "Password": 'Password can NOT be empty...'
  - message "Save result"
- [ ] USPM-C06-T6 [ui-modernization] Build the screen CardDemo header and navigation (S-APP-SHELL). Requirements: USPM-REQ-F-053. Rules: USPM-BR-061. After: USPM-C06-T2, USPM-C06-T3, USPM-C06-T4.
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - message "Session required"
- [ ] USPM-C06-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: USPM-REQ-F-053, USPM-REQ-F-054, USPM-REQ-F-055, USPM-REQ-F-056, USPM-REQ-F-057, USPM-REQ-F-058, USPM-REQ-N-004. Criteria: USPM-C06-AC-01, USPM-C06-AC-02, USPM-C06-AC-03, USPM-C06-AC-04, USPM-C06-AC-05, USPM-C06-AC-06, USPM-C06-AC-07, USPM-C06-AC-08. Golden cases: USPM-C06-GD-01, USPM-C06-GD-02, USPM-C06-GD-03, USPM-C06-GD-04, USPM-C06-GD-05, USPM-C06-GD-06, USPM-C06-GD-07, USPM-C06-GD-08, USPM-C06-GD-09, USPM-C06-GD-10, USPM-C06-GD-11, USPM-C06-GD-12, USPM-C06-GD-13. After: USPM-C06-T1, USPM-C06-T2, USPM-C06-T3, USPM-C06-T4, USPM-C06-T5, USPM-C06-T6.
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C06.json: 13 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] USPM-C06-T8 [compliance] Review the handling of personal data, security. Requirements: USPM-REQ-F-053, USPM-REQ-F-054, USPM-REQ-F-055, USPM-REQ-F-056, USPM-REQ-F-057, USPM-REQ-F-058, USPM-REQ-N-004. After: USPM-C06-T1, USPM-C06-T2, USPM-C06-T3, USPM-C06-T4, USPM-C06-T5, USPM-C06-T6.
  - Check storage, logs, screens and audit against the rules.
