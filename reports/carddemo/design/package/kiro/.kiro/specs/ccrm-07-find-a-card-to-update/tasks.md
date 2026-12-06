# Implementation plan: Find a card to update (CCRM-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 39 of 152, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] 1. CCRM-C07-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-069, CCRM-REQ-F-070, CCRM-REQ-F-071, CCRM-REQ-F-072, CCRM-REQ-F-073, CCRM-REQ-F-074, CCRM-REQ-F-075, CCRM-REQ-F-076, CCRM-REQ-F-077, CCRM-REQ-F-078, CCRM-REQ-F-079, CCRM-REQ-F-080, CCRM-REQ-F-081, CCRM-REQ-F-082, CCRM-REQ-F-083, CCRM-REQ-F-084, CCRM-REQ-F-085, CCRM-REQ-F-086, CCRM-REQ-F-087, CCRM-REQ-F-088_
- [ ] 2. CCRM-C07-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-077, CCRM-REQ-F-078, CCRM-REQ-F-079, CCRM-REQ-F-080, CCRM-REQ-F-081, CCRM-REQ-F-082, CCRM-REQ-F-084, CCRM-REQ-F-085, CCRM-REQ-F-086, CCRM-REQ-F-087_
  - _Rules: CCRM-BR-083, CCRM-BR-084, CCRM-BR-085, CCRM-BR-086, CCRM-BR-087, CCRM-BR-088, CCRM-BR-089, CCRM-BR-091, CCRM-BR-092, CCRM-BR-093, CCRM-BR-094, CCRM-BR-095_
  - _After: CCRM-C07-T1_
- [ ] 3. CCRM-C07-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CCRM-REQ-F-088, CCRM-REQ-F-069, CCRM-REQ-F-070, CCRM-REQ-F-073, CCRM-REQ-F-074, CCRM-REQ-F-075_
  - _Rules: CCRM-BR-072, CCRM-BR-073, CCRM-BR-074, CCRM-BR-078, CCRM-BR-079, CCRM-BR-080, CCRM-BR-096_
  - _After: CCRM-C07-T1_
- [ ] 4. CCRM-C07-T4 [api] Build the services behind the screens
  - CCRM-BR-076: Model the card update as an explicit state machine (search, details shown, errors, validated, saved, lock failed, save failed); a submit that is not exit, reload or a fresh entry is routed to input validation, which picks the next state.
  - CCRM-BR-077: Same routing as above: one submit handler that validates the form for the current state and returns the next state and screen; no separate entry point is needed.
  - CCRM-BR-081: Normalise the card number input: blank or '*' becomes 'not supplied' (null) before validation; any other value is passed to the 16-digit check.
  - CCRM-BR-082: Normalise the account number input: blank or '*' becomes 'not supplied' (null) before validation; any other value is passed to the 11-digit check.
  - CCRM-BR-090: Once validated, keep the card number in the update's server-side or form state so the later fetch, edit and save steps use the same card.
  - _Requirements: CCRM-REQ-F-072, CCRM-REQ-F-076, CCRM-REQ-F-083_
  - _Rules: CCRM-BR-076, CCRM-BR-077, CCRM-BR-081, CCRM-BR-082, CCRM-BR-090_
  - _After: CCRM-C07-T1, CCRM-C07-T2, CCRM-C07-T3_
- [ ] 5. CCRM-C07-T5 [ui-modernization] Build the screen Edit card (S-CARD-EDIT)
  - To the prototype: ui-reference/index.html#/S-CARD-EDIT.
  - page "Edit card"
  - form "Find the card"
  - text "Account number": Required: 'Account number not provided' ('No input received' when both are blank). Digits only: 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'.
  - text "Card number": Required: 'Card number not provided'. Exactly 16 digits: 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'.
  - button "Find card"
  - message "No card found": 'Did not find cards for this search condition' — check both numbers.
  - _Requirements: CCRM-REQ-F-069, CCRM-REQ-F-071, CCRM-REQ-F-077, CCRM-REQ-F-078, CCRM-REQ-F-079, CCRM-REQ-F-080, CCRM-REQ-F-081, CCRM-REQ-F-082, CCRM-REQ-F-084, CCRM-REQ-F-086, CCRM-REQ-F-087_
  - _Rules: CCRM-BR-072, CCRM-BR-075, CCRM-BR-083, CCRM-BR-084, CCRM-BR-085, CCRM-BR-086, CCRM-BR-087, CCRM-BR-088, CCRM-BR-089, CCRM-BR-091, CCRM-BR-092, CCRM-BR-094, CCRM-BR-095_
  - _After: CCRM-C07-T2, CCRM-C07-T3, CCRM-C07-T4_
- [ ] 6. CCRM-C07-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 34 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C07.json: 33 cases, 25 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-069, CCRM-REQ-F-070, CCRM-REQ-F-071, CCRM-REQ-F-072, CCRM-REQ-F-073, CCRM-REQ-F-074, CCRM-REQ-F-075, CCRM-REQ-F-076, CCRM-REQ-F-077, CCRM-REQ-F-078, CCRM-REQ-F-079, CCRM-REQ-F-080, CCRM-REQ-F-081, CCRM-REQ-F-082, CCRM-REQ-F-083, CCRM-REQ-F-084, CCRM-REQ-F-085, CCRM-REQ-F-086, CCRM-REQ-F-087, CCRM-REQ-F-088_
  - _Criteria: CCRM-C07-AC-01, CCRM-C07-AC-02, CCRM-C07-AC-03, CCRM-C07-AC-04, CCRM-C07-AC-05, CCRM-C07-AC-06, CCRM-C07-AC-07, CCRM-C07-AC-08, CCRM-C07-AC-09, CCRM-C07-AC-10, CCRM-C07-AC-11, CCRM-C07-AC-12, CCRM-C07-AC-13, CCRM-C07-AC-14, CCRM-C07-AC-15, CCRM-C07-AC-16, CCRM-C07-AC-17, CCRM-C07-AC-18, CCRM-C07-AC-19, CCRM-C07-AC-20, CCRM-C07-AC-21, CCRM-C07-AC-22, CCRM-C07-AC-23, CCRM-C07-AC-24, CCRM-C07-AC-25, CCRM-C07-AC-26, CCRM-C07-AC-27, CCRM-C07-AC-28, CCRM-C07-AC-29, CCRM-C07-AC-30, CCRM-C07-AC-31, CCRM-C07-AC-32, CCRM-C07-AC-33, CCRM-C07-AC-34_
  - _Golden cases: CCRM-C07-GD-01, CCRM-C07-GD-02, CCRM-C07-GD-03, CCRM-C07-GD-04, CCRM-C07-GD-05, CCRM-C07-GD-06, CCRM-C07-GD-07, CCRM-C07-GD-08, CCRM-C07-GD-09, CCRM-C07-GD-10, CCRM-C07-GD-11, CCRM-C07-GD-12, CCRM-C07-GD-13, CCRM-C07-GD-14, CCRM-C07-GD-15, CCRM-C07-GD-16, CCRM-C07-GD-17, CCRM-C07-GD-18, CCRM-C07-GD-19, CCRM-C07-GD-20, CCRM-C07-GD-21, CCRM-C07-GD-22, CCRM-C07-GD-23, CCRM-C07-GD-24, CCRM-C07-GD-25, CCRM-C07-GD-26, CCRM-C07-GD-27, CCRM-C07-GD-28, CCRM-C07-GD-29, CCRM-C07-GD-30, CCRM-C07-GD-31, CCRM-C07-GD-32, CCRM-C07-GD-33_
  - _After: CCRM-C07-T1, CCRM-C07-T2, CCRM-C07-T3, CCRM-C07-T4, CCRM-C07-T5_
- [ ] 7. CCRM-C07-T7 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-069, CCRM-REQ-F-070, CCRM-REQ-F-071, CCRM-REQ-F-072, CCRM-REQ-F-073, CCRM-REQ-F-074, CCRM-REQ-F-075, CCRM-REQ-F-076, CCRM-REQ-F-077, CCRM-REQ-F-078, CCRM-REQ-F-079, CCRM-REQ-F-080, CCRM-REQ-F-081, CCRM-REQ-F-082, CCRM-REQ-F-083, CCRM-REQ-F-084, CCRM-REQ-F-085, CCRM-REQ-F-086, CCRM-REQ-F-087, CCRM-REQ-F-088_
  - _After: CCRM-C07-T1, CCRM-C07-T2, CCRM-C07-T3, CCRM-C07-T4, CCRM-C07-T5_
