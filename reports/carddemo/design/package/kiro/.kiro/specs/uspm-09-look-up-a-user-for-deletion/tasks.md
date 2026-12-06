# Implementation plan: Look up a user for deletion (USPM-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 130 of 152, money, security and audit. Money, security or audit, so last: it touches personal data, security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] 1. USPM-C09-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-073, USPM-REQ-F-074, USPM-REQ-F-075, USPM-REQ-F-076, USPM-REQ-F-077, USPM-REQ-F-078, USPM-REQ-N-006_
- [ ] 2. USPM-C09-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-073, USPM-REQ-F-075, USPM-REQ-F-077_
  - _Rules: USPM-BR-085, USPM-BR-087, USPM-BR-089_
  - _After: USPM-C09-T1_
- [ ] 3. USPM-C09-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-078, USPM-REQ-F-074, USPM-REQ-F-076_
  - _Rules: USPM-BR-086, USPM-BR-088, USPM-BR-090_
  - _After: USPM-C09-T1_
- [ ] 4. USPM-C09-T4 [api] Build the services behind the screens
  - USPM-BR-091: Use a plain keyed read for the confirmation view. Hold no lock across the administrator's think time; the delete itself reads and removes the record in its own transaction.
  - _Requirements: USPM-REQ-N-006_
  - _Rules: USPM-BR-091_
  - _After: USPM-C09-T1, USPM-C09-T2, USPM-C09-T3_
- [ ] 5. USPM-C09-T5 [ui-modernization] Build the screen Users (S-USER-LIST)
  - To the prototype: ui-reference/index.html#/S-USER-LIST.
  - search "Find user by ID": Looking up one user: blank: 'User ID can NOT be empty...'; unknown: 'User ID NOT found...'
  - button "Delete"
  - message "List message"
  - dialog "Delete this user?"
  - button "Cancel"
  - _Requirements: USPM-REQ-F-073, USPM-REQ-F-074, USPM-REQ-F-075, USPM-REQ-F-076, USPM-REQ-F-077, USPM-REQ-F-078, USPM-REQ-N-006_
  - _Rules: USPM-BR-085, USPM-BR-086, USPM-BR-087, USPM-BR-088, USPM-BR-089, USPM-BR-090, USPM-BR-091_
  - _After: USPM-C09-T2, USPM-C09-T3, USPM-C09-T4_
- [ ] 6. USPM-C09-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C09.json: 4 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-073, USPM-REQ-F-074, USPM-REQ-F-075, USPM-REQ-F-076, USPM-REQ-F-077, USPM-REQ-F-078, USPM-REQ-N-006_
  - _Criteria: USPM-C09-AC-01, USPM-C09-AC-02, USPM-C09-AC-03, USPM-C09-AC-04, USPM-C09-AC-05, USPM-C09-AC-06, USPM-C09-AC-07_
  - _Golden cases: USPM-C09-GD-01, USPM-C09-GD-02, USPM-C09-GD-03, USPM-C09-GD-04_
  - _After: USPM-C09-T1, USPM-C09-T2, USPM-C09-T3, USPM-C09-T4, USPM-C09-T5_
- [ ] 7. USPM-C09-T7 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-073, USPM-REQ-F-074, USPM-REQ-F-075, USPM-REQ-F-076, USPM-REQ-F-077, USPM-REQ-F-078, USPM-REQ-N-006_
  - _After: USPM-C09-T1, USPM-C09-T2, USPM-C09-T3, USPM-C09-T4, USPM-C09-T5_
