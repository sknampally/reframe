# Implementation plan: Validate account and birth dates (APPA-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 24 of 152, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-UPDATE.

- [ ] 1. APPA-C09-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-046, APPA-REQ-F-047, APPA-REQ-F-048, APPA-REQ-F-049, APPA-REQ-F-050, APPA-REQ-F-051, APPA-REQ-F-052, APPA-REQ-F-053, APPA-REQ-F-054, APPA-REQ-F-055, APPA-REQ-F-056, APPA-REQ-F-057_
- [ ] 2. APPA-C09-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-046, APPA-REQ-F-047, APPA-REQ-F-048, APPA-REQ-F-049, APPA-REQ-F-050, APPA-REQ-F-051, APPA-REQ-F-052, APPA-REQ-F-053, APPA-REQ-F-054, APPA-REQ-F-055, APPA-REQ-F-056, APPA-REQ-F-057_
  - _Rules: APPA-BR-074, APPA-BR-075, APPA-BR-076, APPA-BR-077, APPA-BR-078, APPA-BR-079, APPA-BR-080, APPA-BR-081, APPA-BR-082, APPA-BR-083, APPA-BR-084, APPA-BR-085_
  - _After: APPA-C09-T1_
- [ ] 3. APPA-C09-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: APPA-REQ-F-046, APPA-REQ-F-047, APPA-REQ-F-048, APPA-REQ-F-049, APPA-REQ-F-050, APPA-REQ-F-051, APPA-REQ-F-052, APPA-REQ-F-053, APPA-REQ-F-054, APPA-REQ-F-055, APPA-REQ-F-056, APPA-REQ-F-057_
  - _Rules: APPA-BR-074, APPA-BR-075, APPA-BR-076, APPA-BR-077, APPA-BR-078, APPA-BR-079, APPA-BR-080, APPA-BR-081, APPA-BR-082, APPA-BR-083, APPA-BR-084, APPA-BR-085_
  - _After: APPA-C09-T1, APPA-C09-T2_
- [ ] 4. APPA-C09-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - date "Open Date": 'Open Date : Year must be supplied.', 'Open Date must be 4 digit number.', 'Open Date : Century is not valid.' (years 1900-2099), 'Open Date : Month must be supplied.', 'Open Date: Month must be a number between 1 and 12.', 'Open Date : Day must be supplied.', 'Open Date:day must be a number between 1 and 31.', 'Open Date:Cannot have 31 days in this month.', 'Open Date:Cannot have 30 days in this month.', 'Open Date:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused
  - date "Expiry Date": 'Expiry Date : Year must be supplied.', 'Expiry Date must be 4 digit number.', 'Expiry Date : Century is not valid.' (years 1900-2099), 'Expiry Date : Month must be supplied.', 'Expiry Date: Month must be a number between 1 and 12.', 'Expiry Date : Day must be supplied.', 'Expiry Date:day must be a number between 1 and 31.', 'Expiry Date:Cannot have 31 days in this month.', 'Expiry Date:Cannot have 30 days in this month.', 'Expiry Date:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused
  - date "Reissue Date": 'Reissue Date : Year must be supplied.', 'Reissue Date must be 4 digit number.', 'Reissue Date : Century is not valid.' (years 1900-2099), 'Reissue Date : Month must be supplied.', 'Reissue Date: Month must be a number between 1 and 12.', 'Reissue Date : Day must be supplied.', 'Reissue Date:day must be a number between 1 and 31.', 'Reissue Date:Cannot have 31 days in this month.', 'Reissue Date:Cannot have 30 days in this month.', 'Reissue Date:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused
  - date "Date of Birth": 'Date of Birth : Year must be supplied.', 'Date of Birth must be 4 digit number.', 'Date of Birth : Century is not valid.' (years 1900-2099), 'Date of Birth : Month must be supplied.', 'Date of Birth: Month must be a number between 1 and 12.', 'Date of Birth : Day must be supplied.', 'Date of Birth:day must be a number between 1 and 31.', 'Date of Birth:Cannot have 31 days in this month.', 'Date of Birth:Cannot have 30 days in this month.', 'Date of Birth:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused; today or later: 'Date of Birth:cannot be in the future '
  - _Requirements: APPA-REQ-F-046, APPA-REQ-F-047, APPA-REQ-F-048, APPA-REQ-F-049, APPA-REQ-F-050, APPA-REQ-F-051, APPA-REQ-F-052, APPA-REQ-F-053, APPA-REQ-F-054, APPA-REQ-F-055, APPA-REQ-F-056, APPA-REQ-F-057_
  - _Rules: APPA-BR-074, APPA-BR-075, APPA-BR-076, APPA-BR-077, APPA-BR-078, APPA-BR-079, APPA-BR-080, APPA-BR-081, APPA-BR-082, APPA-BR-083, APPA-BR-084, APPA-BR-085_
  - _After: APPA-C09-T2, APPA-C09-T3_
- [ ] 5. APPA-C09-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 14 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C09.json: 19 cases, 18 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-046, APPA-REQ-F-047, APPA-REQ-F-048, APPA-REQ-F-049, APPA-REQ-F-050, APPA-REQ-F-051, APPA-REQ-F-052, APPA-REQ-F-053, APPA-REQ-F-054, APPA-REQ-F-055, APPA-REQ-F-056, APPA-REQ-F-057_
  - _Criteria: APPA-C09-AC-01, APPA-C09-AC-02, APPA-C09-AC-03, APPA-C09-AC-04, APPA-C09-AC-05, APPA-C09-AC-06, APPA-C09-AC-07, APPA-C09-AC-08, APPA-C09-AC-09, APPA-C09-AC-10, APPA-C09-AC-11, APPA-C09-AC-12, APPA-C09-AC-13, APPA-C09-AC-14_
  - _Golden cases: APPA-C09-GD-01, APPA-C09-GD-02, APPA-C09-GD-03, APPA-C09-GD-04, APPA-C09-GD-05, APPA-C09-GD-06, APPA-C09-GD-07, APPA-C09-GD-08, APPA-C09-GD-09, APPA-C09-GD-10, APPA-C09-GD-11, APPA-C09-GD-12, APPA-C09-GD-13, APPA-C09-GD-14, APPA-C09-GD-15, APPA-C09-GD-16, APPA-C09-GD-17, APPA-C09-GD-18, APPA-C09-GD-19_
  - _After: APPA-C09-T1, APPA-C09-T2, APPA-C09-T3, APPA-C09-T4_
- [ ] 6. APPA-C09-T6 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-046, APPA-REQ-F-047, APPA-REQ-F-048, APPA-REQ-F-049, APPA-REQ-F-050, APPA-REQ-F-051, APPA-REQ-F-052, APPA-REQ-F-053, APPA-REQ-F-054, APPA-REQ-F-055, APPA-REQ-F-056, APPA-REQ-F-057_
  - _After: APPA-C09-T1, APPA-C09-T2, APPA-C09-T3, APPA-C09-T4_
