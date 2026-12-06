# Implementation plan: Validate dates against a format mask (APPA-C28)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 10 of 152, read-only. Read-only, so first: it touches nothing on the list; low risk.

- [ ] 1. APPA-C28-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-165, APPA-REQ-F-166, APPA-REQ-F-167, APPA-REQ-F-168, APPA-REQ-F-169, APPA-REQ-F-170, APPA-REQ-F-171_
  - _Rules: APPA-BR-208, APPA-BR-209, APPA-BR-210, APPA-BR-211, APPA-BR-212, APPA-BR-213, APPA-BR-214, APPA-BR-215, APPA-BR-216, APPA-BR-217, APPA-BR-218, APPA-BR-219_
- [ ] 2. APPA-C28-T2 [api] Build the services behind the screens
  - APPA-BR-206: Provide one shared date-validation function that takes a date and a format, starts each call with an empty result, and returns a structured result (severity, message number, result text, date tested, format used) that the screens can read field by field; a standard date library replaces the system date service, and the fixed 80-character message layout is not needed.
  - APPA-BR-207: Expose the severity as the function's outcome (for example a status value in the result) so callers can tell valid from invalid without parsing the text; no separate program return code is needed.
  - _Requirements: APPA-REQ-F-164_
  - _Rules: APPA-BR-207_
  - _After: APPA-C28-T1_
- [ ] 3. APPA-C28-T3 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - date "Open Date": 'Open Date : Year must be supplied.', 'Open Date must be 4 digit number.', 'Open Date : Century is not valid.' (years 1900-2099), 'Open Date : Month must be supplied.', 'Open Date: Month must be a number between 1 and 12.', 'Open Date : Day must be supplied.', 'Open Date:day must be a number between 1 and 31.', 'Open Date:Cannot have 31 days in this month.', 'Open Date:Cannot have 30 days in this month.', 'Open Date:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused
  - _Requirements: APPA-REQ-F-163, APPA-REQ-F-164, APPA-REQ-F-165, APPA-REQ-F-166, APPA-REQ-F-167, APPA-REQ-F-168, APPA-REQ-F-169, APPA-REQ-F-170, APPA-REQ-F-171_
  - _Rules: APPA-BR-205, APPA-BR-206, APPA-BR-207, APPA-BR-208, APPA-BR-209, APPA-BR-210, APPA-BR-211, APPA-BR-212, APPA-BR-213, APPA-BR-214, APPA-BR-215, APPA-BR-216, APPA-BR-217, APPA-BR-218, APPA-BR-219_
  - _After: APPA-C28-T1, APPA-C28-T2_
- [ ] 4. APPA-C28-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C28.json: 16 cases, 10 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-163, APPA-REQ-F-164, APPA-REQ-F-165, APPA-REQ-F-166, APPA-REQ-F-167, APPA-REQ-F-168, APPA-REQ-F-169, APPA-REQ-F-170, APPA-REQ-F-171_
  - _Criteria: APPA-C28-AC-01, APPA-C28-AC-02, APPA-C28-AC-03, APPA-C28-AC-04, APPA-C28-AC-05, APPA-C28-AC-06, APPA-C28-AC-07, APPA-C28-AC-08, APPA-C28-AC-09, APPA-C28-AC-10_
  - _Golden cases: APPA-C28-GD-01, APPA-C28-GD-02, APPA-C28-GD-03, APPA-C28-GD-04, APPA-C28-GD-05, APPA-C28-GD-06, APPA-C28-GD-07, APPA-C28-GD-08, APPA-C28-GD-09, APPA-C28-GD-10, APPA-C28-GD-11, APPA-C28-GD-12, APPA-C28-GD-13, APPA-C28-GD-14, APPA-C28-GD-15, APPA-C28-GD-16_
  - _After: APPA-C28-T1, APPA-C28-T2, APPA-C28-T3_
