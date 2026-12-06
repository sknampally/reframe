# Implementation plan: Validate customer profile changes (APPA-C18)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 30 of 152, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-UPDATE.

- [ ] 1. APPA-C18-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-096, APPA-REQ-F-097, APPA-REQ-F-098, APPA-REQ-F-099, APPA-REQ-F-100, APPA-REQ-F-101, APPA-REQ-F-102, APPA-REQ-F-103, APPA-REQ-F-104, APPA-REQ-F-105, APPA-REQ-F-106, APPA-REQ-F-107_
- [ ] 2. APPA-C18-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-096, APPA-REQ-F-097, APPA-REQ-F-098, APPA-REQ-F-099, APPA-REQ-F-100, APPA-REQ-F-101, APPA-REQ-F-102, APPA-REQ-F-103, APPA-REQ-F-104, APPA-REQ-F-105, APPA-REQ-F-106_
  - _Rules: APPA-BR-127, APPA-BR-128, APPA-BR-129, APPA-BR-130, APPA-BR-131, APPA-BR-132, APPA-BR-133, APPA-BR-134, APPA-BR-135, APPA-BR-136_
  - _After: APPA-C18-T1_
- [ ] 3. APPA-C18-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: APPA-REQ-F-096, APPA-REQ-F-097, APPA-REQ-F-098, APPA-REQ-F-099, APPA-REQ-F-100, APPA-REQ-F-101, APPA-REQ-F-102, APPA-REQ-F-103, APPA-REQ-F-104, APPA-REQ-F-105, APPA-REQ-F-106_
  - _Rules: APPA-BR-127, APPA-BR-128, APPA-BR-129, APPA-BR-130, APPA-BR-131, APPA-BR-132, APPA-BR-133, APPA-BR-134, APPA-BR-135, APPA-BR-136_
  - _After: APPA-C18-T1, APPA-C18-T2_
- [ ] 4. APPA-C18-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - message "Fix these before saving"
  - text "SSN": Each part: '<part> must be supplied.', '<part> must be all numeric.', '<part> must not be zero.'; 'SSN: First 3 chars: should not be 000, 666, or between 900 and 999'
  - date "Date of Birth": 'Date of Birth : Year must be supplied.', 'Date of Birth must be 4 digit number.', 'Date of Birth : Century is not valid.' (years 1900-2099), 'Date of Birth : Month must be supplied.', 'Date of Birth: Month must be a number between 1 and 12.', 'Date of Birth : Day must be supplied.', 'Date of Birth:day must be a number between 1 and 31.', 'Date of Birth:Cannot have 31 days in this month.', 'Date of Birth:Cannot have 30 days in this month.', 'Date of Birth:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused; today or later: 'Date of Birth:cannot be in the future '
  - number "FICO score": 'FICO Score must be supplied.', 'FICO Score must be all numeric.', 'FICO Score must not be zero.'; outside 300-850: 'FICO Score: should be between 300 and 850'
  - select "State": 'State must be supplied.'; 'State: is not a valid state code'; with ZIP: 'Invalid zip code for state'
  - text "ZIP code": 'Zip must be supplied.', 'Zip must be all numeric.', 'Zip must not be zero.'; with State: 'Invalid zip code for state'
  - text "Phone 1 (optional)": Optional (all blank is accepted); otherwise 'Phone Number 1: Area code must be supplied.', 'Phone Number 1: Area code must be A 3 digit number.', 'Phone Number 1: Area code cannot be zero', 'Phone Number 1: Not valid North America general purpose area code', 'Phone Number 1: Prefix code must be supplied.', 'Phone Number 1: Prefix code must be A 3 digit number.', 'Phone Number 1: Prefix code cannot be zero', 'Phone Number 1: Line number code must be supplied.', 'Phone Number 1: Line number code must be A 4 digit number.', 'Phone Number 1: Line number code cannot be zero'
  - text "Phone 2 (optional)": Optional (all blank is accepted); otherwise 'Phone Number 2: Area code must be supplied.', 'Phone Number 2: Area code must be A 3 digit number.', 'Phone Number 2: Area code cannot be zero', 'Phone Number 2: Not valid North America general purpose area code', 'Phone Number 2: Prefix code must be supplied.', 'Phone Number 2: Prefix code must be A 3 digit number.', 'Phone Number 2: Prefix code cannot be zero', 'Phone Number 2: Line number code must be supplied.', 'Phone Number 2: Line number code must be A 4 digit number.', 'Phone Number 2: Line number code cannot be zero'
  - button "Review changes": Nothing changed: 'No change detected with respect to values fetched.'
  - _Requirements: APPA-REQ-F-096, APPA-REQ-F-097, APPA-REQ-F-098, APPA-REQ-F-099, APPA-REQ-F-100, APPA-REQ-F-101, APPA-REQ-F-102, APPA-REQ-F-103, APPA-REQ-F-104, APPA-REQ-F-105, APPA-REQ-F-106, APPA-REQ-F-107_
  - _Rules: APPA-BR-127, APPA-BR-128, APPA-BR-129, APPA-BR-130, APPA-BR-131, APPA-BR-132, APPA-BR-133, APPA-BR-134, APPA-BR-135, APPA-BR-136, APPA-BR-137_
  - _After: APPA-C18-T2, APPA-C18-T3_
- [ ] 5. APPA-C18-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 18 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C18.json: 15 cases, 9 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-096, APPA-REQ-F-097, APPA-REQ-F-098, APPA-REQ-F-099, APPA-REQ-F-100, APPA-REQ-F-101, APPA-REQ-F-102, APPA-REQ-F-103, APPA-REQ-F-104, APPA-REQ-F-105, APPA-REQ-F-106, APPA-REQ-F-107_
  - _Criteria: APPA-C18-AC-01, APPA-C18-AC-02, APPA-C18-AC-03, APPA-C18-AC-04, APPA-C18-AC-05, APPA-C18-AC-06, APPA-C18-AC-07, APPA-C18-AC-08, APPA-C18-AC-09, APPA-C18-AC-10, APPA-C18-AC-11, APPA-C18-AC-12, APPA-C18-AC-13, APPA-C18-AC-14, APPA-C18-AC-15, APPA-C18-AC-16, APPA-C18-AC-17, APPA-C18-AC-18_
  - _Golden cases: APPA-C18-GD-01, APPA-C18-GD-02, APPA-C18-GD-03, APPA-C18-GD-04, APPA-C18-GD-05, APPA-C18-GD-06, APPA-C18-GD-07, APPA-C18-GD-08, APPA-C18-GD-09, APPA-C18-GD-10, APPA-C18-GD-11, APPA-C18-GD-12, APPA-C18-GD-13, APPA-C18-GD-14, APPA-C18-GD-15_
  - _After: APPA-C18-T1, APPA-C18-T2, APPA-C18-T3, APPA-C18-T4_
- [ ] 6. APPA-C18-T6 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-096, APPA-REQ-F-097, APPA-REQ-F-098, APPA-REQ-F-099, APPA-REQ-F-100, APPA-REQ-F-101, APPA-REQ-F-102, APPA-REQ-F-103, APPA-REQ-F-104, APPA-REQ-F-105, APPA-REQ-F-106, APPA-REQ-F-107_
  - _After: APPA-C18-T1, APPA-C18-T2, APPA-C18-T3, APPA-C18-T4_
