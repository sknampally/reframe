# Implementation plan: Move through the account update dialogue (APPA-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 79 of 152, money, security and audit. Money, security or audit, so last: it touches money; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. APPA-C05-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-030, APPA-REQ-F-031, APPA-REQ-F-032, APPA-REQ-F-033, APPA-REQ-F-034_
- [ ] 2. APPA-C05-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: APPA-REQ-F-032, APPA-REQ-F-033, APPA-REQ-F-034_
  - _Rules: APPA-BR-058, APPA-BR-059, APPA-BR-060_
  - _After: APPA-C05-T1_
- [ ] 3. APPA-C05-T3 [api] Build the services behind the screens
  - APPA-BR-053: Model the update as an explicit state machine (awaiting account, details shown, changes in error, validated awaiting confirmation, saved, save failed); a submit in any open state runs input binding and checks, computes the next state and re-renders the form. After a completed or failed save the next action starts a fresh search.
  - APPA-BR-054: One submit handler per update session: bind input, validate, decide the next state, return the redrawn form; Back/Exit bypasses it.
  - APPA-BR-055: The default route for a submit is input capture followed by account and customer data checks; only exit and save/cancel actions take other routes.
  - APPA-BR-056: Offer only the actions valid in the current state: Submit always, Back/Exit always, Save only while changes await confirmation, Cancel only once details are fetched; the server treats any other action as Submit.
  - APPA-BR-057: Server-side guard: an action not permitted in the current state (e.g. Save before validation) is handled as Submit rather than rejected.
  - _Requirements: APPA-REQ-F-030, APPA-REQ-F-031_
  - _Rules: APPA-BR-053, APPA-BR-054, APPA-BR-055, APPA-BR-056, APPA-BR-057_
  - _After: APPA-C05-T1, APPA-C05-T2_
- [ ] 4. APPA-C05-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - form "Account and customer details"
  - link "Back to account"
  - _Requirements: APPA-REQ-F-030, APPA-REQ-F-031, APPA-REQ-F-032, APPA-REQ-F-033, APPA-REQ-F-034_
  - _Rules: APPA-BR-053, APPA-BR-054, APPA-BR-055, APPA-BR-056, APPA-BR-057, APPA-BR-058, APPA-BR-059, APPA-BR-060_
  - _After: APPA-C05-T2, APPA-C05-T3_
- [ ] 5. APPA-C05-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C05.json: 9 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-030, APPA-REQ-F-031, APPA-REQ-F-032, APPA-REQ-F-033, APPA-REQ-F-034_
  - _Criteria: APPA-C05-AC-01, APPA-C05-AC-02, APPA-C05-AC-03, APPA-C05-AC-04, APPA-C05-AC-05, APPA-C05-AC-06, APPA-C05-AC-07, APPA-C05-AC-08, APPA-C05-AC-09_
  - _Golden cases: APPA-C05-GD-01, APPA-C05-GD-02, APPA-C05-GD-03, APPA-C05-GD-04, APPA-C05-GD-05, APPA-C05-GD-06, APPA-C05-GD-07, APPA-C05-GD-08, APPA-C05-GD-09_
  - _After: APPA-C05-T1, APPA-C05-T2, APPA-C05-T3, APPA-C05-T4_
- [ ] 6. APPA-C05-T6 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-030, APPA-REQ-F-031, APPA-REQ-F-032, APPA-REQ-F-033, APPA-REQ-F-034_
  - _After: APPA-C05-T1, APPA-C05-T2, APPA-C05-T3, APPA-C05-T4_
