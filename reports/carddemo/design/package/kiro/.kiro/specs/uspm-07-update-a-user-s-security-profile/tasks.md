# Implementation plan: Update a user's security profile (USPM-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 128 of 152, money, security and audit. Money, security or audit, so last: it touches personal data, security, record updates; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] 1. USPM-C07-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061, USPM-REQ-F-062, USPM-REQ-F-063, USPM-REQ-F-064, USPM-REQ-F-065, USPM-REQ-F-066, USPM-REQ-F-067, USPM-REQ-F-068, USPM-REQ-N-005_
- [ ] 2. USPM-C07-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061, USPM-REQ-F-062, USPM-REQ-F-063, USPM-REQ-F-064, USPM-REQ-F-065, USPM-REQ-F-066, USPM-REQ-F-067, USPM-REQ-N-005_
  - _Rules: USPM-BR-069, USPM-BR-070, USPM-BR-071, USPM-BR-072, USPM-BR-073, USPM-BR-074, USPM-BR-075, USPM-BR-076, USPM-BR-077, USPM-BR-079_
  - _After: USPM-C07-T1_
- [ ] 3. USPM-C07-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-068_
  - _Rules: USPM-BR-078_
  - _After: USPM-C07-T1_
- [ ] 4. USPM-C07-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061, USPM-REQ-F-062, USPM-REQ-F-063, USPM-REQ-F-064, USPM-REQ-F-065, USPM-REQ-F-066, USPM-REQ-F-067, USPM-REQ-F-068, USPM-REQ-N-005_
  - _Rules: USPM-BR-069, USPM-BR-070, USPM-BR-071, USPM-BR-072, USPM-BR-073, USPM-BR-074, USPM-BR-075, USPM-BR-076, USPM-BR-077, USPM-BR-078, USPM-BR-079_
  - _After: USPM-C07-T1, USPM-C07-T2, USPM-C07-T3_
- [ ] 5. USPM-C07-T5 [ui-modernization] Build the screen Edit user (S-USER-EDIT)
  - To the prototype: ui-reference/index.html#/S-USER-EDIT.
  - display "User ID": Missing: 'User ID can NOT be empty...'; not on file: 'User ID NOT found...'
  - text "First name": 'First Name can NOT be empty...'
  - text "Last name": 'Last Name can NOT be empty...'
  - password "Password": 'Password can NOT be empty...'
  - radio "User type": 'User Type can NOT be empty...'
  - button "Save": Nothing changed: 'Please modify to update ...'
  - message "Save result"
  - _Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061, USPM-REQ-F-062, USPM-REQ-F-063, USPM-REQ-F-064, USPM-REQ-F-065, USPM-REQ-F-066, USPM-REQ-F-067, USPM-REQ-F-068, USPM-REQ-N-005_
  - _Rules: USPM-BR-069, USPM-BR-070, USPM-BR-071, USPM-BR-072, USPM-BR-073, USPM-BR-074, USPM-BR-075, USPM-BR-076, USPM-BR-077, USPM-BR-078, USPM-BR-079_
  - _After: USPM-C07-T2, USPM-C07-T3, USPM-C07-T4_
- [ ] 6. USPM-C07-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 12 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C07.json: 18 cases, 15 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061, USPM-REQ-F-062, USPM-REQ-F-063, USPM-REQ-F-064, USPM-REQ-F-065, USPM-REQ-F-066, USPM-REQ-F-067, USPM-REQ-F-068, USPM-REQ-N-005_
  - _Criteria: USPM-C07-AC-01, USPM-C07-AC-02, USPM-C07-AC-03, USPM-C07-AC-04, USPM-C07-AC-05, USPM-C07-AC-06, USPM-C07-AC-07, USPM-C07-AC-08, USPM-C07-AC-09, USPM-C07-AC-10, USPM-C07-AC-11, USPM-C07-AC-12_
  - _Golden cases: USPM-C07-GD-01, USPM-C07-GD-02, USPM-C07-GD-03, USPM-C07-GD-04, USPM-C07-GD-05, USPM-C07-GD-06, USPM-C07-GD-07, USPM-C07-GD-08, USPM-C07-GD-09, USPM-C07-GD-10, USPM-C07-GD-11, USPM-C07-GD-12, USPM-C07-GD-13, USPM-C07-GD-14, USPM-C07-GD-15, USPM-C07-GD-16, USPM-C07-GD-17, USPM-C07-GD-18_
  - _After: USPM-C07-T1, USPM-C07-T2, USPM-C07-T3, USPM-C07-T4, USPM-C07-T5_
- [ ] 7. USPM-C07-T7 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061, USPM-REQ-F-062, USPM-REQ-F-063, USPM-REQ-F-064, USPM-REQ-F-065, USPM-REQ-F-066, USPM-REQ-F-067, USPM-REQ-F-068, USPM-REQ-N-005_
  - _After: USPM-C07-T1, USPM-C07-T2, USPM-C07-T3, USPM-C07-T4, USPM-C07-T5_
