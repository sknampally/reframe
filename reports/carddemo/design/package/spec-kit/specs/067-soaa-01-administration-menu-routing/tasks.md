# Tasks: Administration menu routing (SOAA-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 133 of 152, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] SOAA-C01-T1 [data] Model the data the capability reads and writes. Requirements: SOAA-REQ-F-001, SOAA-REQ-F-002, SOAA-REQ-F-003, SOAA-REQ-F-004, SOAA-REQ-F-005, SOAA-REQ-F-006, SOAA-REQ-F-007, SOAA-REQ-F-008, SOAA-REQ-N-001.
  - Working records it passes or builds: COADM02Y, COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
- [ ] SOAA-C01-T2 [business-rules] Implement the business rules. Requirements: SOAA-REQ-F-004, SOAA-REQ-F-006, SOAA-REQ-N-001, SOAA-REQ-F-008. Rules: SOAA-BR-004, SOAA-BR-006, SOAA-BR-008, SOAA-BR-009. After: SOAA-C01-T1.
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: SOAA-BR-008.
- [ ] SOAA-C01-T3 [business-rules] Implement error handling and messages. Requirements: SOAA-REQ-F-007. Rules: SOAA-BR-007. After: SOAA-C01-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] SOAA-C01-T4 [api] Build the services behind the screens. Requirements: SOAA-REQ-F-002, SOAA-REQ-F-003. Rules: SOAA-BR-002, SOAA-BR-003. After: SOAA-C01-T1, SOAA-C01-T2, SOAA-C01-T3.
  - SOAA-BR-002: The menu screen needs a submit action that sends the entered option to the server as a menu selection. The first display of the menu must be told apart from a submission, so that opening the menu never acts as a selection.
  - SOAA-BR-003: Trim the entered option, read it as an integer and show it back as two digits (for example '1' becomes '01'). Do this before checking it against the range 1–6; a numeric input or a list of options can replace this padding in the new screen.
- [ ] SOAA-C01-T5 [ui-modernization] Build the screen Administration (S-ADMIN-HOME). Requirements: SOAA-REQ-F-001, SOAA-REQ-F-002, SOAA-REQ-F-003, SOAA-REQ-F-004, SOAA-REQ-F-005, SOAA-REQ-F-006, SOAA-REQ-F-007, SOAA-REQ-F-008, SOAA-REQ-N-001. Rules: SOAA-BR-001, SOAA-BR-002, SOAA-BR-003, SOAA-BR-004, SOAA-BR-005, SOAA-BR-006, SOAA-BR-007, SOAA-BR-008, SOAA-BR-009. After: SOAA-C01-T2, SOAA-C01-T3, SOAA-C01-T4.
  - To the prototype: ui-reference/index.html#/S-ADMIN-HOME.
  - section "Administration"
  - link "Users"
  - link "Add user"
  - link "Edit user"
  - link "Delete user"
  - link "Transaction types"
  - link "Maintain transaction type"
  - message "Admin menu message": A function not in the list shows 'Please enter a valid option number...' as 'That function is not available - choose one of the functions listed.'; a function that is not installed shows 'This option is not installed ...'; a key with no action shows 'Invalid key pressed. Please see below...' as 'That key has no action here - use a link or the shortcuts shown.'
  - display "Access"
- [ ] SOAA-C01-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: SOAA-REQ-F-001, SOAA-REQ-F-002, SOAA-REQ-F-003, SOAA-REQ-F-004, SOAA-REQ-F-005, SOAA-REQ-F-006, SOAA-REQ-F-007, SOAA-REQ-F-008, SOAA-REQ-N-001. Criteria: SOAA-C01-AC-01, SOAA-C01-AC-02, SOAA-C01-AC-03, SOAA-C01-AC-04, SOAA-C01-AC-05, SOAA-C01-AC-06, SOAA-C01-AC-07, SOAA-C01-AC-08, SOAA-C01-AC-09, SOAA-C01-AC-10, SOAA-C01-AC-11, SOAA-C01-AC-12, SOAA-C01-AC-13, SOAA-C01-AC-14. Golden cases: SOAA-C01-GD-01, SOAA-C01-GD-02, SOAA-C01-GD-03, SOAA-C01-GD-04, SOAA-C01-GD-05, SOAA-C01-GD-06, SOAA-C01-GD-07, SOAA-C01-GD-08, SOAA-C01-GD-09, SOAA-C01-GD-10, SOAA-C01-GD-11, SOAA-C01-GD-12, SOAA-C01-GD-13, SOAA-C01-GD-14, SOAA-C01-GD-15, SOAA-C01-GD-16. After: SOAA-C01-T1, SOAA-C01-T2, SOAA-C01-T3, SOAA-C01-T4, SOAA-C01-T5.
  - 14 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/SOAA-C01.json: 16 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] SOAA-C01-T7 [compliance] Review the handling of security. Requirements: SOAA-REQ-F-001, SOAA-REQ-F-002, SOAA-REQ-F-003, SOAA-REQ-F-004, SOAA-REQ-F-005, SOAA-REQ-F-006, SOAA-REQ-F-007, SOAA-REQ-F-008, SOAA-REQ-N-001. After: SOAA-C01-T1, SOAA-C01-T2, SOAA-C01-T3, SOAA-C01-T4, SOAA-C01-T5.
  - Check storage, logs, screens and audit against the rules.
