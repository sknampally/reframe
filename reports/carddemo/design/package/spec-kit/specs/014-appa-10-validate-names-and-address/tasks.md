# Tasks: Validate names and address (APPA-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 25 of 152, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-UPDATE.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] APPA-C10-T1 [data] Model the data the capability reads and writes. Requirements: APPA-REQ-F-058, APPA-REQ-F-059, APPA-REQ-F-060, APPA-REQ-F-061, APPA-REQ-F-062.
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
- [ ] APPA-C10-T2 [business-rules] Implement the business rules. Requirements: APPA-REQ-F-058, APPA-REQ-F-059, APPA-REQ-F-060, APPA-REQ-F-061, APPA-REQ-F-062. Rules: APPA-BR-086, APPA-BR-087, APPA-BR-088, APPA-BR-089, APPA-BR-090. After: APPA-C10-T1.
  - Keep each business rule exactly as specified.
- [ ] APPA-C10-T3 [api] Build the services behind the screens. Requirements: APPA-REQ-F-058, APPA-REQ-F-059, APPA-REQ-F-060, APPA-REQ-F-061, APPA-REQ-F-062. Rules: APPA-BR-086, APPA-BR-087, APPA-BR-088, APPA-BR-089, APPA-BR-090. After: APPA-C10-T1, APPA-C10-T2.
  - Expose the rules as the service the screens call.
- [ ] APPA-C10-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE). Requirements: APPA-REQ-F-058, APPA-REQ-F-059, APPA-REQ-F-060, APPA-REQ-F-061, APPA-REQ-F-062. Rules: APPA-BR-086, APPA-BR-087, APPA-BR-088, APPA-BR-089, APPA-BR-090. After: APPA-C10-T2, APPA-C10-T3.
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - text "First name": 'First Name must be supplied.'; 'First Name can have alphabets only.'
  - text "Middle name (optional)": 'Middle Name can have alphabets only.'
  - text "Last name": 'Last Name must be supplied.'; 'Last Name can have alphabets only.'
  - text "Address line 1": 'Address Line 1 must be supplied.'
  - text "Address line 2 (optional)"
  - text "City": 'City must be supplied.'; 'City can have alphabets only.'
  - select "State": 'State must be supplied.'; 'State: is not a valid state code'; with ZIP: 'Invalid zip code for state'
  - text "ZIP code": 'Zip must be supplied.', 'Zip must be all numeric.', 'Zip must not be zero.'; with State: 'Invalid zip code for state'
  - display "Country"
  - text "Phone 1 (optional)": Optional (all blank is accepted); otherwise 'Phone Number 1: Area code must be supplied.', 'Phone Number 1: Area code must be A 3 digit number.', 'Phone Number 1: Area code cannot be zero', 'Phone Number 1: Not valid North America general purpose area code', 'Phone Number 1: Prefix code must be supplied.', 'Phone Number 1: Prefix code must be A 3 digit number.', 'Phone Number 1: Prefix code cannot be zero', 'Phone Number 1: Line number code must be supplied.', 'Phone Number 1: Line number code must be A 4 digit number.', 'Phone Number 1: Line number code cannot be zero'
  - text "Phone 2 (optional)": Optional (all blank is accepted); otherwise 'Phone Number 2: Area code must be supplied.', 'Phone Number 2: Area code must be A 3 digit number.', 'Phone Number 2: Area code cannot be zero', 'Phone Number 2: Not valid North America general purpose area code', 'Phone Number 2: Prefix code must be supplied.', 'Phone Number 2: Prefix code must be A 3 digit number.', 'Phone Number 2: Prefix code cannot be zero', 'Phone Number 2: Line number code must be supplied.', 'Phone Number 2: Line number code must be A 4 digit number.', 'Phone Number 2: Line number code cannot be zero'
  - text "EFT account ID": 'EFT Account Id must be supplied.', 'EFT Account Id must be all numeric.', 'EFT Account Id must not be zero.'
  - radio "Primary card holder": 'Primary Card Holder must be supplied.'; 'Primary Card Holder must be Y or N.'
- [ ] APPA-C10-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: APPA-REQ-F-058, APPA-REQ-F-059, APPA-REQ-F-060, APPA-REQ-F-061, APPA-REQ-F-062. Criteria: APPA-C10-AC-01, APPA-C10-AC-02, APPA-C10-AC-03, APPA-C10-AC-04, APPA-C10-AC-05, APPA-C10-AC-06, APPA-C10-AC-07, APPA-C10-AC-08, APPA-C10-AC-09. Golden cases: APPA-C10-GD-01, APPA-C10-GD-02, APPA-C10-GD-03, APPA-C10-GD-04, APPA-C10-GD-05, APPA-C10-GD-06, APPA-C10-GD-07, APPA-C10-GD-08, APPA-C10-GD-09, APPA-C10-GD-10. After: APPA-C10-T1, APPA-C10-T2, APPA-C10-T3, APPA-C10-T4.
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C10.json: 10 cases, 7 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] APPA-C10-T6 [compliance] Review the handling of personal data. Requirements: APPA-REQ-F-058, APPA-REQ-F-059, APPA-REQ-F-060, APPA-REQ-F-061, APPA-REQ-F-062. After: APPA-C10-T1, APPA-C10-T2, APPA-C10-T3, APPA-C10-T4.
  - Check storage, logs, screens and audit against the rules.
