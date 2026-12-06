# Implementation plan: Look up a transaction type for maintenance (TTRDM-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 6 of 152, read-only. Read-only, so first: it touches nothing on the list; low risk. Follows Enter and check the account to view: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

- [ ] 1. TTRDM-C07-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-075, TTRDM-REQ-F-076, TTRDM-REQ-F-077, TTRDM-REQ-F-078, TTRDM-REQ-F-079, TTRDM-REQ-F-080, TTRDM-REQ-F-081, TTRDM-REQ-F-082, TTRDM-REQ-F-083, TTRDM-REQ-F-084, TTRDM-REQ-F-085, TTRDM-REQ-F-086, TTRDM-REQ-F-087, TTRDM-REQ-F-088, TTRDM-REQ-F-089, TTRDM-REQ-F-090, TTRDM-REQ-F-091, TTRDM-REQ-F-092_
- [ ] 2. TTRDM-C07-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: TTRDM-BR-095.
  - _Requirements: TTRDM-REQ-F-081, TTRDM-REQ-F-082, TTRDM-REQ-F-083, TTRDM-REQ-F-084, TTRDM-REQ-F-086, TTRDM-REQ-F-088, TTRDM-REQ-F-087_
  - _Rules: TTRDM-BR-089, TTRDM-BR-090, TTRDM-BR-091, TTRDM-BR-092, TTRDM-BR-094, TTRDM-BR-095, TTRDM-BR-096, TTRDM-BR-097_
  - _After: TTRDM-C07-T1_
- [ ] 3. TTRDM-C07-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-075, TTRDM-REQ-F-076, TTRDM-REQ-F-077, TTRDM-REQ-F-085, TTRDM-REQ-F-090, TTRDM-REQ-F-091, TTRDM-REQ-F-092_
  - _Rules: TTRDM-BR-083, TTRDM-BR-084, TTRDM-BR-085, TTRDM-BR-093, TTRDM-BR-099, TTRDM-BR-100, TTRDM-BR-101_
  - _After: TTRDM-C07-T1_
- [ ] 4. TTRDM-C07-T4 [api] Build the services behind the screens
  - TTRDM-BR-088: Normalise input at the API boundary: trim the code and description, and map '*' or blank to absent before validation, shared with the list screen's normalisation.
  - TTRDM-BR-098: When a not-found code is resubmitted unchanged, the service keeps the code and description held from the previous request instead of re-reading them from the form; with a stateless API this just means the request carries the same code and the lookup is repeated.
  - _Requirements: TTRDM-REQ-F-080, TTRDM-REQ-F-089_
  - _Rules: TTRDM-BR-088, TTRDM-BR-098_
  - _After: TTRDM-C07-T1, TTRDM-C07-T2, TTRDM-C07-T3_
- [ ] 5. TTRDM-C07-T5 [ui-modernization] Build the screen Transaction type (S-TRAN-TYPE-EDIT)
  - To the prototype: ui-reference/index.html#/S-TRAN-TYPE-EDIT.
  - page "Transaction type"
  - text "Type code": Required: 'Tran Type code must be supplied.' Digits only: 'Tran Type code must be numeric.' Not zero: 'Tran Type code must not be zero.'
  - button "Cancel"
  - _Requirements: TTRDM-REQ-F-075, TTRDM-REQ-F-076, TTRDM-REQ-F-079, TTRDM-REQ-F-081, TTRDM-REQ-F-082, TTRDM-REQ-F-083, TTRDM-REQ-F-084, TTRDM-REQ-F-078_
  - _Rules: TTRDM-BR-083, TTRDM-BR-084, TTRDM-BR-086, TTRDM-BR-087, TTRDM-BR-089, TTRDM-BR-090, TTRDM-BR-091, TTRDM-BR-092_
  - _After: TTRDM-C07-T2, TTRDM-C07-T3, TTRDM-C07-T4_
- [ ] 6. TTRDM-C07-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 20 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C07.json: 17 cases, 9 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-075, TTRDM-REQ-F-076, TTRDM-REQ-F-077, TTRDM-REQ-F-078, TTRDM-REQ-F-079, TTRDM-REQ-F-080, TTRDM-REQ-F-081, TTRDM-REQ-F-082, TTRDM-REQ-F-083, TTRDM-REQ-F-084, TTRDM-REQ-F-085, TTRDM-REQ-F-086, TTRDM-REQ-F-087, TTRDM-REQ-F-088, TTRDM-REQ-F-089, TTRDM-REQ-F-090, TTRDM-REQ-F-091, TTRDM-REQ-F-092_
  - _Criteria: TTRDM-C07-AC-01, TTRDM-C07-AC-02, TTRDM-C07-AC-03, TTRDM-C07-AC-04, TTRDM-C07-AC-05, TTRDM-C07-AC-06, TTRDM-C07-AC-07, TTRDM-C07-AC-08, TTRDM-C07-AC-09, TTRDM-C07-AC-10, TTRDM-C07-AC-11, TTRDM-C07-AC-12, TTRDM-C07-AC-13, TTRDM-C07-AC-14, TTRDM-C07-AC-15, TTRDM-C07-AC-16, TTRDM-C07-AC-17, TTRDM-C07-AC-18, TTRDM-C07-AC-19, TTRDM-C07-AC-20_
  - _Golden cases: TTRDM-C07-GD-01, TTRDM-C07-GD-02, TTRDM-C07-GD-03, TTRDM-C07-GD-04, TTRDM-C07-GD-05, TTRDM-C07-GD-06, TTRDM-C07-GD-07, TTRDM-C07-GD-08, TTRDM-C07-GD-09, TTRDM-C07-GD-10, TTRDM-C07-GD-11, TTRDM-C07-GD-12, TTRDM-C07-GD-13, TTRDM-C07-GD-14, TTRDM-C07-GD-15, TTRDM-C07-GD-16, TTRDM-C07-GD-17_
  - _After: TTRDM-C07-T1, TTRDM-C07-T2, TTRDM-C07-T3, TTRDM-C07-T4, TTRDM-C07-T5_
