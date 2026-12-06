# Tasks: Validate entered changes before saving (APPA-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 78 of 152, money, security and audit. Money, security or audit, so last: it touches money, personal data, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] APPA-C04-T1 [data] Model the data the capability reads and writes. Requirements: APPA-REQ-F-022, APPA-REQ-F-023, APPA-REQ-F-024, APPA-REQ-F-025, APPA-REQ-F-026, APPA-REQ-F-027, APPA-REQ-F-028, APPA-REQ-F-029.
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
- [ ] APPA-C04-T2 [business-rules] Implement the business rules. Requirements: APPA-REQ-F-022, APPA-REQ-F-023, APPA-REQ-F-024, APPA-REQ-F-025, APPA-REQ-F-026, APPA-REQ-F-027, APPA-REQ-F-028. Rules: APPA-BR-041, APPA-BR-042, APPA-BR-043, APPA-BR-044, APPA-BR-045, APPA-BR-046, APPA-BR-047, APPA-BR-048, APPA-BR-049, APPA-BR-050, APPA-BR-051. After: APPA-C04-T1.
  - Keep each business rule exactly as specified.
- [ ] APPA-C04-T3 [business-rules] Implement error handling and messages. Requirements: APPA-REQ-F-029. Rules: APPA-BR-052. After: APPA-C04-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] APPA-C04-T4 [api] Build the services behind the screens. Requirements: APPA-REQ-F-022, APPA-REQ-F-023, APPA-REQ-F-024, APPA-REQ-F-025, APPA-REQ-F-026, APPA-REQ-F-027, APPA-REQ-F-028, APPA-REQ-F-029. Rules: APPA-BR-041, APPA-BR-042, APPA-BR-043, APPA-BR-044, APPA-BR-045, APPA-BR-046, APPA-BR-047, APPA-BR-048, APPA-BR-049, APPA-BR-050, APPA-BR-051, APPA-BR-052. After: APPA-C04-T1, APPA-C04-T2, APPA-C04-T3.
  - Expose the rules as the service the screens call.
- [ ] APPA-C04-T5 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE). Requirements: APPA-REQ-F-022, APPA-REQ-F-023, APPA-REQ-F-024, APPA-REQ-F-025, APPA-REQ-F-026, APPA-REQ-F-027, APPA-REQ-F-028, APPA-REQ-F-029. Rules: APPA-BR-041, APPA-BR-042, APPA-BR-043, APPA-BR-044, APPA-BR-045, APPA-BR-046, APPA-BR-047, APPA-BR-048, APPA-BR-049, APPA-BR-050, APPA-BR-051, APPA-BR-052. After: APPA-C04-T2, APPA-C04-T3, APPA-C04-T4.
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - message "Status"
  - message "Fix these before saving"
  - date "Date of Birth": 'Date of Birth : Year must be supplied.', 'Date of Birth must be 4 digit number.', 'Date of Birth : Century is not valid.' (years 1900-2099), 'Date of Birth : Month must be supplied.', 'Date of Birth: Month must be a number between 1 and 12.', 'Date of Birth : Day must be supplied.', 'Date of Birth:day must be a number between 1 and 31.', 'Date of Birth:Cannot have 31 days in this month.', 'Date of Birth:Cannot have 30 days in this month.', 'Date of Birth:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused; today or later: 'Date of Birth:cannot be in the future '
  - number "FICO score": 'FICO Score must be supplied.', 'FICO Score must be all numeric.', 'FICO Score must not be zero.'; outside 300-850: 'FICO Score: should be between 300 and 850'
  - text "Address line 1": 'Address Line 1 must be supplied.'
  - button "Review changes": Nothing changed: 'No change detected with respect to values fetched.'
- [ ] APPA-C04-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: APPA-REQ-F-022, APPA-REQ-F-023, APPA-REQ-F-024, APPA-REQ-F-025, APPA-REQ-F-026, APPA-REQ-F-027, APPA-REQ-F-028, APPA-REQ-F-029. Criteria: APPA-C04-AC-01, APPA-C04-AC-02, APPA-C04-AC-03, APPA-C04-AC-04, APPA-C04-AC-05, APPA-C04-AC-06, APPA-C04-AC-07, APPA-C04-AC-08, APPA-C04-AC-09, APPA-C04-AC-10, APPA-C04-AC-11, APPA-C04-AC-12, APPA-C04-AC-13, APPA-C04-AC-14, APPA-C04-AC-15. Golden cases: APPA-C04-GD-01, APPA-C04-GD-02, APPA-C04-GD-03, APPA-C04-GD-04, APPA-C04-GD-05, APPA-C04-GD-06, APPA-C04-GD-07, APPA-C04-GD-08, APPA-C04-GD-09, APPA-C04-GD-10, APPA-C04-GD-11, APPA-C04-GD-12, APPA-C04-GD-13, APPA-C04-GD-14, APPA-C04-GD-15, APPA-C04-GD-16, APPA-C04-GD-17, APPA-C04-GD-18, APPA-C04-GD-19. After: APPA-C04-T1, APPA-C04-T2, APPA-C04-T3, APPA-C04-T4, APPA-C04-T5.
  - 15 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C04.json: 19 cases, 13 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] APPA-C04-T7 [compliance] Review the handling of money, personal data. Requirements: APPA-REQ-F-022, APPA-REQ-F-023, APPA-REQ-F-024, APPA-REQ-F-025, APPA-REQ-F-026, APPA-REQ-F-027, APPA-REQ-F-028, APPA-REQ-F-029. After: APPA-C04-T1, APPA-C04-T2, APPA-C04-T3, APPA-C04-T4, APPA-C04-T5.
  - Check storage, logs, screens and audit against the rules.
