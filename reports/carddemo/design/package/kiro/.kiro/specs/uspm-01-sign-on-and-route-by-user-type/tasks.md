# Implementation plan: Sign on and route by user type (USPM-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 122 of 152, money, security and audit. Money, security or audit, so last: it touches personal data, security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] 1. USPM-C01-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-001, USPM-REQ-F-002, USPM-REQ-F-003, USPM-REQ-F-004, USPM-REQ-F-005, USPM-REQ-F-006, USPM-REQ-F-007, USPM-REQ-F-008, USPM-REQ-F-009, USPM-REQ-F-010, USPM-REQ-F-011, USPM-REQ-F-012, USPM-REQ-F-013, USPM-REQ-F-014_
- [ ] 2. USPM-C01-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-002, USPM-REQ-F-004, USPM-REQ-F-005, USPM-REQ-F-007, USPM-REQ-F-008, USPM-REQ-F-009, USPM-REQ-F-010, USPM-REQ-F-011_
  - _Rules: USPM-BR-002, USPM-BR-004, USPM-BR-005, USPM-BR-007, USPM-BR-008, USPM-BR-009, USPM-BR-010, USPM-BR-011, USPM-BR-012_
  - _After: USPM-C01-T1_
- [ ] 3. USPM-C01-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-012, USPM-REQ-F-001, USPM-REQ-F-013_
  - _Rules: USPM-BR-001, USPM-BR-013, USPM-BR-014_
  - _After: USPM-C01-T1_
- [ ] 4. USPM-C01-T4 [api] Build the services behind the screens
  - USPM-BR-003: Upper-case the User ID and password before the lookup and comparison, and carry the upper-cased User ID as the authenticated principal of the session.
  - USPM-BR-006: Look the user up by User ID with a single keyed read of the user store. Treat 'not found' separately from any other read failure so that each gets its own message.
  - USPM-BR-007: When sign-on succeeds, create the session context (user ID, user type, origin = sign-on, first-entry flag) that the menus and later screens read. The server keeps it, for example in a session or a token's claims.
  - _Requirements: USPM-REQ-F-003, USPM-REQ-F-006_
  - _Rules: USPM-BR-003, USPM-BR-006_
  - _After: USPM-C01-T1, USPM-C01-T2, USPM-C01-T3_
- [ ] 5. USPM-C01-T5 [ui-modernization] Build the screen Sign in (S-SIGN-IN)
  - To the prototype: ui-reference/index.html#/S-SIGN-IN.
  - page "Sign in to CardDemo"
  - message "Signed-out notice"
  - text "User ID": Required: 'Please enter User ID ...'; unknown ID: 'User not found. Try again ...' (focus returns to User ID)
  - password "Password": Required: 'Please enter Password ...'; mismatch: 'Wrong Password. Try again ...' (focus returns to Password)
  - button "Sign in"
  - message "Sign-in error"
  - _Requirements: USPM-REQ-F-001, USPM-REQ-F-002, USPM-REQ-F-003, USPM-REQ-F-004, USPM-REQ-F-005, USPM-REQ-F-006, USPM-REQ-F-007, USPM-REQ-F-008, USPM-REQ-F-009, USPM-REQ-F-010, USPM-REQ-F-011, USPM-REQ-F-012, USPM-REQ-F-013, USPM-REQ-F-014_
  - _Rules: USPM-BR-001, USPM-BR-002, USPM-BR-003, USPM-BR-004, USPM-BR-005, USPM-BR-006, USPM-BR-007, USPM-BR-008, USPM-BR-009, USPM-BR-010, USPM-BR-011, USPM-BR-012, USPM-BR-013, USPM-BR-014, USPM-BR-015_
  - _After: USPM-C01-T2, USPM-C01-T3, USPM-C01-T4_
- [ ] 6. USPM-C01-T6 [ui-modernization] Build the screen CardDemo header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - nav "Main navigation"
  - button "Sign out"
  - _Requirements: USPM-REQ-F-008, USPM-REQ-F-009, USPM-REQ-F-013_
  - _Rules: USPM-BR-008, USPM-BR-009, USPM-BR-010, USPM-BR-014_
  - _After: USPM-C01-T2, USPM-C01-T3, USPM-C01-T4_
- [ ] 7. USPM-C01-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 16 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C01.json: 22 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-001, USPM-REQ-F-002, USPM-REQ-F-003, USPM-REQ-F-004, USPM-REQ-F-005, USPM-REQ-F-006, USPM-REQ-F-007, USPM-REQ-F-008, USPM-REQ-F-009, USPM-REQ-F-010, USPM-REQ-F-011, USPM-REQ-F-012, USPM-REQ-F-013, USPM-REQ-F-014_
  - _Criteria: USPM-C01-AC-01, USPM-C01-AC-02, USPM-C01-AC-03, USPM-C01-AC-04, USPM-C01-AC-05, USPM-C01-AC-06, USPM-C01-AC-07, USPM-C01-AC-08, USPM-C01-AC-09, USPM-C01-AC-10, USPM-C01-AC-11, USPM-C01-AC-12, USPM-C01-AC-13, USPM-C01-AC-14, USPM-C01-AC-15, USPM-C01-AC-16_
  - _Golden cases: USPM-C01-GD-01, USPM-C01-GD-02, USPM-C01-GD-03, USPM-C01-GD-04, USPM-C01-GD-05, USPM-C01-GD-06, USPM-C01-GD-07, USPM-C01-GD-08, USPM-C01-GD-09, USPM-C01-GD-10, USPM-C01-GD-11, USPM-C01-GD-12, USPM-C01-GD-13, USPM-C01-GD-14, USPM-C01-GD-15, USPM-C01-GD-16, USPM-C01-GD-17, USPM-C01-GD-18, USPM-C01-GD-19, USPM-C01-GD-20, USPM-C01-GD-21, USPM-C01-GD-22_
  - _After: USPM-C01-T1, USPM-C01-T2, USPM-C01-T3, USPM-C01-T4, USPM-C01-T5, USPM-C01-T6_
- [ ] 8. USPM-C01-T8 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-001, USPM-REQ-F-002, USPM-REQ-F-003, USPM-REQ-F-004, USPM-REQ-F-005, USPM-REQ-F-006, USPM-REQ-F-007, USPM-REQ-F-008, USPM-REQ-F-009, USPM-REQ-F-010, USPM-REQ-F-011, USPM-REQ-F-012, USPM-REQ-F-013, USPM-REQ-F-014_
  - _After: USPM-C01-T1, USPM-C01-T2, USPM-C01-T3, USPM-C01-T4, USPM-C01-T5, USPM-C01-T6_
