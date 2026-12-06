# Implementation plan: Enter and check the account to view (APPA-C21)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 1 of 152, read-only. Read-only, so first: it touches nothing on the list; low risk.

- [ ] 1. APPA-C21-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
  - _Requirements: APPA-REQ-F-121, APPA-REQ-F-122, APPA-REQ-F-123, APPA-REQ-F-124, APPA-REQ-F-125, APPA-REQ-F-126_
- [ ] 2. APPA-C21-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-121, APPA-REQ-F-122, APPA-REQ-F-123_
  - _Rules: APPA-BR-154, APPA-BR-155, APPA-BR-156, APPA-BR-157_
  - _After: APPA-C21-T1_
- [ ] 3. APPA-C21-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: APPA-REQ-F-124, APPA-REQ-F-125_
  - _Rules: APPA-BR-158, APPA-BR-159_
  - _After: APPA-C21-T1_
- [ ] 4. APPA-C21-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: APPA-REQ-F-121, APPA-REQ-F-122, APPA-REQ-F-123, APPA-REQ-F-124, APPA-REQ-F-125_
  - _Rules: APPA-BR-154, APPA-BR-155, APPA-BR-156, APPA-BR-157, APPA-BR-158, APPA-BR-159_
  - _After: APPA-C21-T1, APPA-C21-T2, APPA-C21-T3_
- [ ] 5. APPA-C21-T5 [ui-modernization] Build the screen Account (S-ACCOUNT-VIEW)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-VIEW.
  - search "Account number": Blank: 'No input received'; not 11 digits or all zeros: 'Account Filter must be a non-zero 11 digit number'
  - button "Show account"
  - message "Prompt"
  - _Requirements: APPA-REQ-F-121, APPA-REQ-F-122, APPA-REQ-F-123, APPA-REQ-F-124, APPA-REQ-F-125, APPA-REQ-F-126_
  - _Rules: APPA-BR-154, APPA-BR-155, APPA-BR-156, APPA-BR-157, APPA-BR-158, APPA-BR-159, APPA-BR-160_
  - _After: APPA-C21-T2, APPA-C21-T3, APPA-C21-T4_
- [ ] 6. APPA-C21-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 13 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C21.json: 9 cases, 7 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-121, APPA-REQ-F-122, APPA-REQ-F-123, APPA-REQ-F-124, APPA-REQ-F-125, APPA-REQ-F-126_
  - _Criteria: APPA-C21-AC-01, APPA-C21-AC-02, APPA-C21-AC-03, APPA-C21-AC-04, APPA-C21-AC-05, APPA-C21-AC-06, APPA-C21-AC-07, APPA-C21-AC-08, APPA-C21-AC-09, APPA-C21-AC-10, APPA-C21-AC-11, APPA-C21-AC-12, APPA-C21-AC-13_
  - _Golden cases: APPA-C21-GD-01, APPA-C21-GD-02, APPA-C21-GD-03, APPA-C21-GD-04, APPA-C21-GD-05, APPA-C21-GD-06, APPA-C21-GD-07, APPA-C21-GD-08, APPA-C21-GD-09_
  - _After: APPA-C21-T1, APPA-C21-T2, APPA-C21-T3, APPA-C21-T4, APPA-C21-T5_
