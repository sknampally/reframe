# Tasks: Add a user (USPM-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 125 of 152, money, security and audit. Money, security or audit, so last: it touches personal data, security, record updates; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] USPM-C04-T1 [data] Model the data the capability reads and writes. Requirements: USPM-REQ-F-039, USPM-REQ-N-002, USPM-REQ-F-040, USPM-REQ-F-041, USPM-REQ-F-042, USPM-REQ-F-043, USPM-REQ-F-044, USPM-REQ-F-045, USPM-REQ-F-046, USPM-REQ-N-003, USPM-REQ-F-047, USPM-REQ-F-048, USPM-REQ-F-049.
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
- [ ] USPM-C04-T2 [business-rules] Implement the business rules. Requirements: USPM-REQ-F-039, USPM-REQ-N-002, USPM-REQ-F-040, USPM-REQ-F-041, USPM-REQ-F-042, USPM-REQ-F-043, USPM-REQ-F-044, USPM-REQ-F-045, USPM-REQ-F-046, USPM-REQ-N-003, USPM-REQ-F-048. Rules: USPM-BR-045, USPM-BR-046, USPM-BR-047, USPM-BR-048, USPM-BR-049, USPM-BR-050, USPM-BR-051, USPM-BR-052, USPM-BR-053, USPM-BR-054, USPM-BR-056. After: USPM-C04-T1.
  - Keep each business rule exactly as specified.
- [ ] USPM-C04-T3 [business-rules] Implement error handling and messages. Requirements: USPM-REQ-F-049, USPM-REQ-F-047. Rules: USPM-BR-055, USPM-BR-057. After: USPM-C04-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] USPM-C04-T4 [api] Build the services behind the screens. Requirements: USPM-REQ-F-039, USPM-REQ-N-002, USPM-REQ-F-040, USPM-REQ-F-041, USPM-REQ-F-042, USPM-REQ-F-043, USPM-REQ-F-044, USPM-REQ-F-045, USPM-REQ-F-046, USPM-REQ-N-003, USPM-REQ-F-047, USPM-REQ-F-048, USPM-REQ-F-049. Rules: USPM-BR-045, USPM-BR-046, USPM-BR-047, USPM-BR-048, USPM-BR-049, USPM-BR-050, USPM-BR-051, USPM-BR-052, USPM-BR-053, USPM-BR-054, USPM-BR-055, USPM-BR-056, USPM-BR-057. After: USPM-C04-T1, USPM-C04-T2, USPM-C04-T3.
  - Expose the rules as the service the screens call.
- [ ] USPM-C04-T5 [ui-modernization] Build the screen Add user (S-USER-ADD). Requirements: USPM-REQ-N-002, USPM-REQ-F-040, USPM-REQ-F-041, USPM-REQ-F-042, USPM-REQ-F-043, USPM-REQ-F-044, USPM-REQ-F-045, USPM-REQ-F-046, USPM-REQ-N-003, USPM-REQ-F-047, USPM-REQ-F-048, USPM-REQ-F-049. Rules: USPM-BR-046, USPM-BR-047, USPM-BR-048, USPM-BR-049, USPM-BR-050, USPM-BR-051, USPM-BR-052, USPM-BR-053, USPM-BR-054, USPM-BR-055, USPM-BR-056, USPM-BR-057. After: USPM-C04-T2, USPM-C04-T3, USPM-C04-T4.
  - To the prototype: ui-reference/index.html#/S-USER-ADD.
  - form "New user"
  - text "First name": 'First Name can NOT be empty...'
  - text "Last name": 'Last Name can NOT be empty...'
  - text "User ID": 'User ID can NOT be empty...'; taken: 'User ID already exist...'
  - password "Password": 'Password can NOT be empty...'
  - radio "User type": 'User Type can NOT be empty...'
  - button "Add user"
  - message "Add result"
- [ ] USPM-C04-T6 [ui-modernization] Build the screen CardDemo header and navigation (S-APP-SHELL). Requirements: USPM-REQ-F-039, USPM-REQ-N-002. Rules: USPM-BR-045, USPM-BR-046. After: USPM-C04-T2, USPM-C04-T3, USPM-C04-T4.
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - nav "Main navigation"
  - message "Session required"
- [ ] USPM-C04-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: USPM-REQ-F-039, USPM-REQ-N-002, USPM-REQ-F-040, USPM-REQ-F-041, USPM-REQ-F-042, USPM-REQ-F-043, USPM-REQ-F-044, USPM-REQ-F-045, USPM-REQ-F-046, USPM-REQ-N-003, USPM-REQ-F-047, USPM-REQ-F-048, USPM-REQ-F-049. Criteria: USPM-C04-AC-01, USPM-C04-AC-02, USPM-C04-AC-03, USPM-C04-AC-04, USPM-C04-AC-05, USPM-C04-AC-06, USPM-C04-AC-07, USPM-C04-AC-08, USPM-C04-AC-09, USPM-C04-AC-10, USPM-C04-AC-11, USPM-C04-AC-12, USPM-C04-AC-13, USPM-C04-AC-14, USPM-C04-AC-15. Golden cases: USPM-C04-GD-01, USPM-C04-GD-02, USPM-C04-GD-03, USPM-C04-GD-04, USPM-C04-GD-05, USPM-C04-GD-06, USPM-C04-GD-07, USPM-C04-GD-08, USPM-C04-GD-09, USPM-C04-GD-10, USPM-C04-GD-11, USPM-C04-GD-12, USPM-C04-GD-13, USPM-C04-GD-14, USPM-C04-GD-15, USPM-C04-GD-16, USPM-C04-GD-17, USPM-C04-GD-18, USPM-C04-GD-19, USPM-C04-GD-20. After: USPM-C04-T1, USPM-C04-T2, USPM-C04-T3, USPM-C04-T4, USPM-C04-T5, USPM-C04-T6.
  - 15 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C04.json: 20 cases, 15 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] USPM-C04-T8 [compliance] Review the handling of personal data, security. Requirements: USPM-REQ-F-039, USPM-REQ-N-002, USPM-REQ-F-040, USPM-REQ-F-041, USPM-REQ-F-042, USPM-REQ-F-043, USPM-REQ-F-044, USPM-REQ-F-045, USPM-REQ-F-046, USPM-REQ-N-003, USPM-REQ-F-047, USPM-REQ-F-048, USPM-REQ-F-049. After: USPM-C04-T1, USPM-C04-T2, USPM-C04-T3, USPM-C04-T4, USPM-C04-T5, USPM-C04-T6.
  - Check storage, logs, screens and audit against the rules.
