# Implementation plan: View card details (CCRM-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 38 of 152, updates. It changes data, so after the read-only capabilities: it touches card data, personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] 1. CCRM-C06-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-059, CCRM-REQ-F-060, CCRM-REQ-F-061, CCRM-REQ-F-062, CCRM-REQ-F-063, CCRM-REQ-F-064, CCRM-REQ-F-065, CCRM-REQ-F-066, CCRM-REQ-F-067, CCRM-REQ-N-001, CCRM-REQ-F-068_
- [ ] 2. CCRM-C06-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-059, CCRM-REQ-F-060, CCRM-REQ-F-061, CCRM-REQ-F-062, CCRM-REQ-F-066_
  - _Rules: CCRM-BR-061, CCRM-BR-062, CCRM-BR-063, CCRM-BR-064, CCRM-BR-068_
  - _After: CCRM-C06-T1_
- [ ] 3. CCRM-C06-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CCRM-REQ-F-063, CCRM-REQ-F-064, CCRM-REQ-F-065_
  - _Rules: CCRM-BR-065, CCRM-BR-066, CCRM-BR-067_
  - _After: CCRM-C06-T1_
- [ ] 4. CCRM-C06-T4 [api] Build the services behind the screens
  - CCRM-BR-070: After each response the card details view stays open and waits for the next submit; a stateless request/response page (or a client-side view) gives this without any server-held conversation.
  - _Requirements: CCRM-REQ-N-001_
  - _Rules: CCRM-BR-070_
  - _After: CCRM-C06-T1, CCRM-C06-T2, CCRM-C06-T3_
- [ ] 5. CCRM-C06-T5 [ui-modernization] Build the screen Card details (S-CARD-VIEW)
  - To the prototype: ui-reference/index.html#/S-CARD-VIEW.
  - text "Account number": Required: 'Account number not provided' ('No input received' when neither field is filled). Digits only: 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'. The field in error is outlined and focused.
  - display "Name on card"
  - link "Back to cards"
  - message "Page message"
  - _Requirements: CCRM-REQ-F-065, CCRM-REQ-F-066, CCRM-REQ-F-067, CCRM-REQ-F-068_
  - _Rules: CCRM-BR-067, CCRM-BR-068, CCRM-BR-069, CCRM-BR-071_
  - _After: CCRM-C06-T2, CCRM-C06-T3, CCRM-C06-T4_
- [ ] 6. CCRM-C06-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 15 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C06.json: 10 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-059, CCRM-REQ-F-060, CCRM-REQ-F-061, CCRM-REQ-F-062, CCRM-REQ-F-063, CCRM-REQ-F-064, CCRM-REQ-F-065, CCRM-REQ-F-066, CCRM-REQ-F-067, CCRM-REQ-N-001, CCRM-REQ-F-068_
  - _Criteria: CCRM-C06-AC-01, CCRM-C06-AC-02, CCRM-C06-AC-03, CCRM-C06-AC-04, CCRM-C06-AC-05, CCRM-C06-AC-06, CCRM-C06-AC-07, CCRM-C06-AC-08, CCRM-C06-AC-09, CCRM-C06-AC-10, CCRM-C06-AC-11, CCRM-C06-AC-12, CCRM-C06-AC-13, CCRM-C06-AC-14, CCRM-C06-AC-15_
  - _Golden cases: CCRM-C06-GD-01, CCRM-C06-GD-02, CCRM-C06-GD-03, CCRM-C06-GD-04, CCRM-C06-GD-05, CCRM-C06-GD-06, CCRM-C06-GD-07, CCRM-C06-GD-08, CCRM-C06-GD-09, CCRM-C06-GD-10_
  - _After: CCRM-C06-T1, CCRM-C06-T2, CCRM-C06-T3, CCRM-C06-T4, CCRM-C06-T5_
- [ ] 7. CCRM-C06-T7 [compliance] Review the handling of card data, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-059, CCRM-REQ-F-060, CCRM-REQ-F-061, CCRM-REQ-F-062, CCRM-REQ-F-063, CCRM-REQ-F-064, CCRM-REQ-F-065, CCRM-REQ-F-066, CCRM-REQ-F-067, CCRM-REQ-N-001, CCRM-REQ-F-068_
  - _After: CCRM-C06-T1, CCRM-C06-T2, CCRM-C06-T3, CCRM-C06-T4, CCRM-C06-T5_
