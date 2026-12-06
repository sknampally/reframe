# Implementation plan: Choose a user to update or delete (USPM-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 124 of 152, money, security and audit. Money, security or audit, so last: it touches personal data, security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] 1. USPM-C03-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-034, USPM-REQ-F-035, USPM-REQ-F-036, USPM-REQ-F-037, USPM-REQ-F-038_
- [ ] 2. USPM-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-034, USPM-REQ-F-035, USPM-REQ-F-036, USPM-REQ-F-037_
  - _Rules: USPM-BR-039, USPM-BR-040, USPM-BR-041, USPM-BR-042_
  - _After: USPM-C03-T1_
- [ ] 3. USPM-C03-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-038_
  - _Rules: USPM-BR-043, USPM-BR-044_
  - _After: USPM-C03-T1_
- [ ] 4. USPM-C03-T4 [api] Build the services behind the screens
  - USPM-BR-043: Treat the selection as request-scoped: derive it from each submission and clear any selected action or user left from an earlier request, so a stale selection never opens Update or Delete.
  - _Requirements: USPM-REQ-F-034, USPM-REQ-F-035, USPM-REQ-F-036, USPM-REQ-F-037, USPM-REQ-F-038_
  - _Rules: USPM-BR-039, USPM-BR-040, USPM-BR-041, USPM-BR-042, USPM-BR-043, USPM-BR-044_
  - _After: USPM-C03-T1, USPM-C03-T2, USPM-C03-T3_
- [ ] 5. USPM-C03-T5 [ui-modernization] Build the screen Users (S-USER-LIST)
  - To the prototype: ui-reference/index.html#/S-USER-LIST.
  - button "Edit"
  - button "Delete"
  - _Requirements: USPM-REQ-F-034, USPM-REQ-F-035, USPM-REQ-F-036, USPM-REQ-F-037, USPM-REQ-F-038_
  - _Rules: USPM-BR-039, USPM-BR-040, USPM-BR-041, USPM-BR-042, USPM-BR-043, USPM-BR-044_
  - _After: USPM-C03-T2, USPM-C03-T3, USPM-C03-T4_
- [ ] 6. USPM-C03-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C03.json: 6 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-034, USPM-REQ-F-035, USPM-REQ-F-036, USPM-REQ-F-037, USPM-REQ-F-038_
  - _Criteria: USPM-C03-AC-01, USPM-C03-AC-02, USPM-C03-AC-03, USPM-C03-AC-04, USPM-C03-AC-05, USPM-C03-AC-06_
  - _Golden cases: USPM-C03-GD-01, USPM-C03-GD-02, USPM-C03-GD-03, USPM-C03-GD-04, USPM-C03-GD-05, USPM-C03-GD-06_
  - _After: USPM-C03-T1, USPM-C03-T2, USPM-C03-T3, USPM-C03-T4, USPM-C03-T5_
- [ ] 7. USPM-C03-T7 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-034, USPM-REQ-F-035, USPM-REQ-F-036, USPM-REQ-F-037, USPM-REQ-F-038_
  - _After: USPM-C03-T1, USPM-C03-T2, USPM-C03-T3, USPM-C03-T4, USPM-C03-T5_
