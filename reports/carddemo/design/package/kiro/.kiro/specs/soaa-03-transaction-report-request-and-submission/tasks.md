# Implementation plan: Transaction report request and submission (SOAA-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 135 of 152, money, security and audit. Money, security or audit, so last: it touches reporting only, security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.

- [ ] 1. SOAA-C03-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVTRA05Y.
  - _Requirements: SOAA-REQ-F-021, SOAA-REQ-F-022, SOAA-REQ-F-023, SOAA-REQ-F-024, SOAA-REQ-F-025, SOAA-REQ-F-026, SOAA-REQ-F-027, SOAA-REQ-F-028, SOAA-REQ-F-029, SOAA-REQ-F-030, SOAA-REQ-F-031, SOAA-REQ-F-032, SOAA-REQ-F-033, SOAA-REQ-F-034, SOAA-REQ-F-035, SOAA-REQ-F-036, SOAA-REQ-F-037, SOAA-REQ-F-038, SOAA-REQ-F-039, SOAA-REQ-F-040, SOAA-REQ-F-041, SOAA-REQ-F-042, SOAA-REQ-F-043, SOAA-REQ-F-044_
- [ ] 2. SOAA-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: SOAA-REQ-F-025, SOAA-REQ-F-026, SOAA-REQ-F-027, SOAA-REQ-F-028, SOAA-REQ-F-029, SOAA-REQ-F-031, SOAA-REQ-F-032, SOAA-REQ-F-033, SOAA-REQ-F-034, SOAA-REQ-F-035, SOAA-REQ-F-036, SOAA-REQ-F-037, SOAA-REQ-F-038, SOAA-REQ-F-039, SOAA-REQ-F-040, SOAA-REQ-F-044_
  - _Rules: SOAA-BR-026, SOAA-BR-027, SOAA-BR-028, SOAA-BR-029, SOAA-BR-030, SOAA-BR-032, SOAA-BR-033, SOAA-BR-034, SOAA-BR-035, SOAA-BR-036, SOAA-BR-037, SOAA-BR-038, SOAA-BR-039, SOAA-BR-040, SOAA-BR-041, SOAA-BR-045_
  - _After: SOAA-C03-T1_
- [ ] 3. SOAA-C03-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: SOAA-REQ-F-042, SOAA-REQ-F-022, SOAA-REQ-F-043_
  - _Rules: SOAA-BR-023, SOAA-BR-043, SOAA-BR-044_
  - _After: SOAA-C03-T1_
- [ ] 4. SOAA-C03-T4 [api] Build the services behind the screens
  - SOAA-BR-031: Read each custom date part as a number and build the start and end dates as YYYY-MM-DD (month and day two digits, year four) before the calendar check. A date-picker or typed date fields in the new screen can replace this step.
  - SOAA-BR-042: A confirmed request becomes a message to the batch scheduler: run the transaction-report job with the report name and the start and end dates as parameters. The scheduler must say whether it accepted the request, so that a failure can be reported to the operator. The line-by-line, 80-character, 1000-line job text is not needed.
  - _Requirements: SOAA-REQ-F-030, SOAA-REQ-F-041_
  - _Rules: SOAA-BR-031, SOAA-BR-042_
  - _After: SOAA-C03-T1, SOAA-C03-T2, SOAA-C03-T3_
- [ ] 5. SOAA-C03-T5 [ui-modernization] Build the screen Transaction reports (S-TRANSACTION-REPORTS)
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-REPORTS.
  - form "Request a transaction report"
  - radio "Report type": Required: if none is chosen show 'Select a report type to print report...' as 'Select a report type: Monthly, Yearly or Custom period.' and move focus here.
  - date "Start date": Required for Custom: a blank part shows 'Start Date - Month can NOT be empty...', 'Start Date - Day can NOT be empty...' or 'Start Date - Year can NOT be empty...'; a month above 12, a day above 31 or a non-numeric year shows 'Start Date - Not a valid Month...', 'Start Date - Not a valid Day...' or 'Start Date - Not a valid Year...'; a date not on the calendar shows 'Start Date - Not a valid date...' as 'Start date is not a real date - enter it as MM/DD/YYYY.' A date rejected only as outside the supported range (message 2513) is accepted.
  - date "End date": Required for Custom: a blank part shows 'End Date - Month can NOT be empty...', 'End Date - Day can NOT be empty...' or 'End Date - Year can NOT be empty...'; invalid parts show 'End Date - Not a valid Month...', 'End Date - Not a valid Day...' or 'End Date - Not a valid Year...'; a date not on the calendar shows 'End Date - Not a valid date...' as 'End date is not a real date - enter it as MM/DD/YYYY.' A date rejected only as outside the supported range (message 2513) is accepted. The end date is not checked against the start date, so a reversed period is accepted as today.
  - button "Submit report for printing"
  - dialog "Print the <report name> report?": Nothing is submitted until the user confirms ('Please confirm to print the <report name> report...'); only Submit or Cancel can be chosen, so the legacy '"<value>" is not a valid value to confirm...' cannot arise. Cancel clears the form.
  - message "Report status": Shows the first failing check, says what to fix and moves focus to that field.
  - button "Clear"
  - link "Back to Home"
  - _Requirements: SOAA-REQ-F-021, SOAA-REQ-F-022, SOAA-REQ-F-023, SOAA-REQ-F-024, SOAA-REQ-F-025, SOAA-REQ-F-026, SOAA-REQ-F-027, SOAA-REQ-F-028, SOAA-REQ-F-029, SOAA-REQ-F-030, SOAA-REQ-F-031, SOAA-REQ-F-032, SOAA-REQ-F-033, SOAA-REQ-F-034, SOAA-REQ-F-035, SOAA-REQ-F-036, SOAA-REQ-F-037, SOAA-REQ-F-038, SOAA-REQ-F-039, SOAA-REQ-F-040, SOAA-REQ-F-041, SOAA-REQ-F-042, SOAA-REQ-F-043, SOAA-REQ-F-044_
  - _Rules: SOAA-BR-022, SOAA-BR-023, SOAA-BR-024, SOAA-BR-025, SOAA-BR-026, SOAA-BR-027, SOAA-BR-028, SOAA-BR-029, SOAA-BR-030, SOAA-BR-031, SOAA-BR-032, SOAA-BR-033, SOAA-BR-034, SOAA-BR-035, SOAA-BR-036, SOAA-BR-037, SOAA-BR-038, SOAA-BR-039, SOAA-BR-040, SOAA-BR-041, SOAA-BR-042, SOAA-BR-043, SOAA-BR-044, SOAA-BR-045_
  - _After: SOAA-C03-T2, SOAA-C03-T3, SOAA-C03-T4_
- [ ] 6. SOAA-C03-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 29 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/SOAA-C03.json: 38 cases, 15 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: SOAA-REQ-F-021, SOAA-REQ-F-022, SOAA-REQ-F-023, SOAA-REQ-F-024, SOAA-REQ-F-025, SOAA-REQ-F-026, SOAA-REQ-F-027, SOAA-REQ-F-028, SOAA-REQ-F-029, SOAA-REQ-F-030, SOAA-REQ-F-031, SOAA-REQ-F-032, SOAA-REQ-F-033, SOAA-REQ-F-034, SOAA-REQ-F-035, SOAA-REQ-F-036, SOAA-REQ-F-037, SOAA-REQ-F-038, SOAA-REQ-F-039, SOAA-REQ-F-040, SOAA-REQ-F-041, SOAA-REQ-F-042, SOAA-REQ-F-043, SOAA-REQ-F-044_
  - _Criteria: SOAA-C03-AC-01, SOAA-C03-AC-02, SOAA-C03-AC-03, SOAA-C03-AC-04, SOAA-C03-AC-05, SOAA-C03-AC-06, SOAA-C03-AC-07, SOAA-C03-AC-08, SOAA-C03-AC-09, SOAA-C03-AC-10, SOAA-C03-AC-11, SOAA-C03-AC-12, SOAA-C03-AC-13, SOAA-C03-AC-14, SOAA-C03-AC-15, SOAA-C03-AC-16, SOAA-C03-AC-17, SOAA-C03-AC-18, SOAA-C03-AC-19, SOAA-C03-AC-20, SOAA-C03-AC-21, SOAA-C03-AC-22, SOAA-C03-AC-23, SOAA-C03-AC-24, SOAA-C03-AC-25, SOAA-C03-AC-26, SOAA-C03-AC-27, SOAA-C03-AC-28, SOAA-C03-AC-29_
  - _Golden cases: SOAA-C03-GD-01, SOAA-C03-GD-02, SOAA-C03-GD-03, SOAA-C03-GD-04, SOAA-C03-GD-05, SOAA-C03-GD-06, SOAA-C03-GD-07, SOAA-C03-GD-08, SOAA-C03-GD-09, SOAA-C03-GD-10, SOAA-C03-GD-11, SOAA-C03-GD-12, SOAA-C03-GD-13, SOAA-C03-GD-14, SOAA-C03-GD-15, SOAA-C03-GD-16, SOAA-C03-GD-17, SOAA-C03-GD-18, SOAA-C03-GD-19, SOAA-C03-GD-20, SOAA-C03-GD-21, SOAA-C03-GD-22, SOAA-C03-GD-23, SOAA-C03-GD-24, SOAA-C03-GD-25, SOAA-C03-GD-26, SOAA-C03-GD-27, SOAA-C03-GD-28, SOAA-C03-GD-29, SOAA-C03-GD-30, SOAA-C03-GD-31, SOAA-C03-GD-32, SOAA-C03-GD-33, SOAA-C03-GD-34, SOAA-C03-GD-35, SOAA-C03-GD-36, SOAA-C03-GD-37, SOAA-C03-GD-38_
  - _After: SOAA-C03-T1, SOAA-C03-T2, SOAA-C03-T3, SOAA-C03-T4, SOAA-C03-T5_
- [ ] 7. SOAA-C03-T7 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: SOAA-REQ-F-021, SOAA-REQ-F-022, SOAA-REQ-F-023, SOAA-REQ-F-024, SOAA-REQ-F-025, SOAA-REQ-F-026, SOAA-REQ-F-027, SOAA-REQ-F-028, SOAA-REQ-F-029, SOAA-REQ-F-030, SOAA-REQ-F-031, SOAA-REQ-F-032, SOAA-REQ-F-033, SOAA-REQ-F-034, SOAA-REQ-F-035, SOAA-REQ-F-036, SOAA-REQ-F-037, SOAA-REQ-F-038, SOAA-REQ-F-039, SOAA-REQ-F-040, SOAA-REQ-F-041, SOAA-REQ-F-042, SOAA-REQ-F-043, SOAA-REQ-F-044_
  - _After: SOAA-C03-T1, SOAA-C03-T2, SOAA-C03-T3, SOAA-C03-T4, SOAA-C03-T5_
