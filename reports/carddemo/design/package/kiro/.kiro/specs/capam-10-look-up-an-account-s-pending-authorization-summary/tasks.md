# Implementation plan: Look up an account's pending authorization summary (CAPAM-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 109 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. CAPAM-C10-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CVACT02Y.
  - _Requirements: CAPAM-REQ-F-070, CAPAM-REQ-F-071, CAPAM-REQ-F-072, CAPAM-REQ-F-073, CAPAM-REQ-F-074, CAPAM-REQ-F-075, CAPAM-REQ-F-076, CAPAM-REQ-F-077, CAPAM-REQ-F-078, CAPAM-REQ-F-079, CAPAM-REQ-F-080, CAPAM-REQ-F-081, CAPAM-REQ-F-082, CAPAM-REQ-F-083, CAPAM-REQ-F-084_
- [ ] 2. CAPAM-C10-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CAPAM-REQ-F-071, CAPAM-REQ-F-072, CAPAM-REQ-F-073, CAPAM-REQ-F-076, CAPAM-REQ-F-077, CAPAM-REQ-F-078_
  - _Rules: CAPAM-BR-075, CAPAM-BR-076, CAPAM-BR-077, CAPAM-BR-080, CAPAM-BR-081, CAPAM-BR-082_
  - _After: CAPAM-C10-T1_
- [ ] 3. CAPAM-C10-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-082, CAPAM-REQ-F-079, CAPAM-REQ-F-080, CAPAM-REQ-F-083, CAPAM-REQ-F-084_
  - _Rules: CAPAM-BR-083, CAPAM-BR-084, CAPAM-BR-086, CAPAM-BR-087, CAPAM-BR-088_
  - _After: CAPAM-C10-T1_
- [ ] 4. CAPAM-C10-T4 [api] Build the services behind the screens
  - CAPAM-BR-078: A lookup of the card cross-reference by account number (an alternate index on account), then keyed reads of the account by the account number and of the customer by the customer number from that cross-reference.
  - CAPAM-BR-079: Keep the customer number and card number from the cross-reference in the operator's session state for later screens.
  - CAPAM-BR-085: A keyed lookup of the account's pending-authorization summary by account id. 'Not found' means show zeros, not an error.
  - _Requirements: CAPAM-REQ-F-074, CAPAM-REQ-F-075, CAPAM-REQ-F-081_
  - _Rules: CAPAM-BR-078, CAPAM-BR-079, CAPAM-BR-085_
  - _After: CAPAM-C10-T1, CAPAM-C10-T2, CAPAM-C10-T3_
- [ ] 5. CAPAM-C10-T5 [ui-modernization] Build the screen Pending authorizations (S-PENDING-AUTHS)
  - To the prototype: ui-reference/index.html#/S-PENDING-AUTHS.
  - page "Pending authorizations"
  - search "Account ID": Required: 'Please enter Acct Id...'. Digits only: 'Acct Id must be Numeric ...'. The field keeps focus so the user can correct it.
  - button "Search"
  - message "Account lookup problem": 'Account:<account> not found in XREF file. Resp:<code> Reas:<code>'; 'Account:<account> not found in ACCT file. Resp:<code> Reas:<code>'; 'Customer:<customer> not found in CUST file. Resp:<code> Reas:<code>' — check the account ID and search again.
  - display "Customer name"
  - display "Customer ID"
  - display "Address"
  - display "Account status"
  - display "Phone"
  - display "Credit limit"
  - display "Cash limit"
  - display "Credit balance"
  - display "Cash balance"
  - display "Approved authorizations"
  - display "Approved amount"
  - display "Declined authorizations"
  - display "Declined amount"
  - _Requirements: CAPAM-REQ-F-070, CAPAM-REQ-F-071, CAPAM-REQ-F-072, CAPAM-REQ-F-073, CAPAM-REQ-F-074, CAPAM-REQ-F-076, CAPAM-REQ-F-077, CAPAM-REQ-F-078, CAPAM-REQ-F-079, CAPAM-REQ-F-080, CAPAM-REQ-F-083, CAPAM-REQ-F-084_
  - _Rules: CAPAM-BR-074, CAPAM-BR-075, CAPAM-BR-076, CAPAM-BR-077, CAPAM-BR-078, CAPAM-BR-080, CAPAM-BR-081, CAPAM-BR-082, CAPAM-BR-083, CAPAM-BR-084, CAPAM-BR-087, CAPAM-BR-088_
  - _After: CAPAM-C10-T2, CAPAM-C10-T3, CAPAM-C10-T4_
- [ ] 6. CAPAM-C10-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 18 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C10.json: 7 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-070, CAPAM-REQ-F-071, CAPAM-REQ-F-072, CAPAM-REQ-F-073, CAPAM-REQ-F-074, CAPAM-REQ-F-075, CAPAM-REQ-F-076, CAPAM-REQ-F-077, CAPAM-REQ-F-078, CAPAM-REQ-F-079, CAPAM-REQ-F-080, CAPAM-REQ-F-081, CAPAM-REQ-F-082, CAPAM-REQ-F-083, CAPAM-REQ-F-084_
  - _Criteria: CAPAM-C10-AC-01, CAPAM-C10-AC-02, CAPAM-C10-AC-03, CAPAM-C10-AC-04, CAPAM-C10-AC-05, CAPAM-C10-AC-06, CAPAM-C10-AC-07, CAPAM-C10-AC-08, CAPAM-C10-AC-09, CAPAM-C10-AC-10, CAPAM-C10-AC-11, CAPAM-C10-AC-12, CAPAM-C10-AC-13, CAPAM-C10-AC-14, CAPAM-C10-AC-15, CAPAM-C10-AC-16, CAPAM-C10-AC-17, CAPAM-C10-AC-18_
  - _Golden cases: CAPAM-C10-GD-01, CAPAM-C10-GD-02, CAPAM-C10-GD-03, CAPAM-C10-GD-04, CAPAM-C10-GD-05, CAPAM-C10-GD-06, CAPAM-C10-GD-07_
  - _After: CAPAM-C10-T1, CAPAM-C10-T2, CAPAM-C10-T3, CAPAM-C10-T4, CAPAM-C10-T5_
- [ ] 7. CAPAM-C10-T7 [compliance] Review the handling of card data, money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-070, CAPAM-REQ-F-071, CAPAM-REQ-F-072, CAPAM-REQ-F-073, CAPAM-REQ-F-074, CAPAM-REQ-F-075, CAPAM-REQ-F-076, CAPAM-REQ-F-077, CAPAM-REQ-F-078, CAPAM-REQ-F-079, CAPAM-REQ-F-080, CAPAM-REQ-F-081, CAPAM-REQ-F-082, CAPAM-REQ-F-083, CAPAM-REQ-F-084_
  - _After: CAPAM-C10-T1, CAPAM-C10-T2, CAPAM-C10-T3, CAPAM-C10-T4, CAPAM-C10-T5_
