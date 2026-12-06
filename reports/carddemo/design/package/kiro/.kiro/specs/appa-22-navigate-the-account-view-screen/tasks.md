# Implementation plan: Navigate the Account View screen (APPA-C22)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 86 of 152, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. APPA-C22-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
  - _Requirements: APPA-REQ-F-127, APPA-REQ-F-128, APPA-REQ-F-129, APPA-REQ-F-130, APPA-REQ-F-131, APPA-REQ-F-132, APPA-REQ-F-133_
- [ ] 2. APPA-C22-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: APPA-REQ-F-130_
  - _Rules: APPA-BR-165_
  - _After: APPA-C22-T1_
- [ ] 3. APPA-C22-T3 [api] Build the services behind the screens
  - APPA-BR-161: Offer only Search and Back controls on the view page. Keyboard shortcuts other than Back submit the search form, so there is no other action to handle.
  - APPA-BR-162: Same as the allowed-actions rule: any unrecognised submit is handled as Search. One form handler is enough.
  - APPA-BR-163: Terminal key folding (PF13–PF24 as PF1–PF12) has no modern equivalent. Bind Back to the Back control and to a single keyboard shortcut (for example Escape).
  - APPA-BR-164: Treat a navigation to the view route from the menu, or with no session navigation state, as a fresh page load: clear any per-page state kept in the session or the route.
  - APPA-BR-168: Keep a navigation context in the user's session (return route, last page, user role). On Back, record Account View as the origin, mark the destination to open fresh and route there, leaving the user's signed-in role unchanged.
  - _Requirements: APPA-REQ-F-127, APPA-REQ-F-128, APPA-REQ-F-129, APPA-REQ-F-133_
  - _Rules: APPA-BR-161, APPA-BR-162, APPA-BR-163, APPA-BR-164, APPA-BR-168_
  - _After: APPA-C22-T1, APPA-C22-T2_
- [ ] 4. APPA-C22-T4 [ui-modernization] Build the screen Account (S-ACCOUNT-VIEW)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-VIEW.
  - button "Show account"
  - message "Prompt"
  - message "Lookup result"
  - _Requirements: APPA-REQ-F-127, APPA-REQ-F-130, APPA-REQ-F-131, APPA-REQ-F-132_
  - _Rules: APPA-BR-161, APPA-BR-162, APPA-BR-165, APPA-BR-166, APPA-BR-167_
  - _After: APPA-C22-T2, APPA-C22-T3_
- [ ] 5. APPA-C22-T5 [ui-modernization] Build the screen CardDemo header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - nav "Main navigation"
  - message "Session required"
  - _Requirements: APPA-REQ-F-128, APPA-REQ-F-129, APPA-REQ-F-132, APPA-REQ-F-133_
  - _Rules: APPA-BR-163, APPA-BR-164, APPA-BR-167, APPA-BR-168_
  - _After: APPA-C22-T2, APPA-C22-T3_
- [ ] 6. APPA-C22-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C22.json: 1 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-127, APPA-REQ-F-128, APPA-REQ-F-129, APPA-REQ-F-130, APPA-REQ-F-131, APPA-REQ-F-132, APPA-REQ-F-133_
  - _Criteria: APPA-C22-AC-01, APPA-C22-AC-02, APPA-C22-AC-03, APPA-C22-AC-04, APPA-C22-AC-05, APPA-C22-AC-06, APPA-C22-AC-07, APPA-C22-AC-08, APPA-C22-AC-09, APPA-C22-AC-10_
  - _Golden cases: APPA-C22-GD-01_
  - _After: APPA-C22-T1, APPA-C22-T2, APPA-C22-T3, APPA-C22-T4, APPA-C22-T5_
- [ ] 7. APPA-C22-T7 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-127, APPA-REQ-F-128, APPA-REQ-F-129, APPA-REQ-F-130, APPA-REQ-F-131, APPA-REQ-F-132, APPA-REQ-F-133_
  - _After: APPA-C22-T1, APPA-C22-T2, APPA-C22-T3, APPA-C22-T4, APPA-C22-T5_
