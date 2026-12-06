# Requirements: Transaction report request and submission (SOAA-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Technical · System Operations and Application Administration · runs as online · risk high

## Introduction

An operator uses Transaction Reports to ask for a transaction report covering the current month, the current year or a custom date range. They confirm the request and it is sent for printing. The period must be exactly right. A custom date that is incomplete or not a real calendar date must be refused with a message naming the field. Nothing may be submitted until the operator answers 'Y' to the confirmation.

**User story:** As an operator, I want to request a monthly, yearly or custom-period transaction report and confirm it, so that a report job is submitted for printing.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **SOAA-C03-N-01**: The system shall show Transaction Reports only to a signed-on user. Anyone arriving without a session is sent to the sign-on screen. (restates SOAA-REQ-F-021)
- **SOAA-C03-N-02**: The system shall open Transaction Reports as a blank form ready for choosing Monthly, and shall refuse any other action with 'Invalid key pressed. Please see below...'. (restates SOAA-REQ-F-022, SOAA-REQ-F-024)
- **SOAA-C03-N-03**: The system shall let the operator leave Transaction Reports and return to the Main Menu. (restates SOAA-REQ-F-023)
- **SOAA-C03-N-04**: The system shall prepare one report for each request: Monthly if marked, otherwise Yearly if marked, otherwise Custom if marked. When none is marked it shall submit nothing and ask with 'Select a report type to print report...'. (restates SOAA-REQ-F-025, SOAA-REQ-F-026)
- **SOAA-C03-N-05**: The system shall give a Monthly report the period from the first to the last day of the current month. (restates SOAA-REQ-F-027)
- **SOAA-C03-N-06**: The system shall give a Yearly report the period from January 1 to December 31 of the current year. (restates SOAA-REQ-F-028)
- **SOAA-C03-N-07**: The system shall accept a Custom period only when the start and end month, day and year are all entered and valid: the month up to 12, the day up to 31, the year numeric, and each date a real calendar date. It shall refuse the first failing field with its message ('Start Date - Not a valid date...' or 'End Date - Not a valid date...' for an impossible date) and place the operator on that field. (restates SOAA-REQ-F-029, SOAA-REQ-F-030, SOAA-REQ-F-031, SOAA-REQ-F-032, SOAA-REQ-F-033)
- **SOAA-C03-N-08**: The system shall accept a Custom date that is a real date but falls outside the date-checking service's supported range. (restates SOAA-REQ-F-034)
- **SOAA-C03-N-09**: The system shall prepare a Custom report for the start and end dates exactly as entered, without requiring the start to be on or before the end, and shall ask for confirmation before submitting it. (restates SOAA-REQ-F-035, SOAA-REQ-F-036)
- **SOAA-C03-N-10**: The system shall submit a report only when the operator answers 'Y' or 'y' to 'Please confirm to print the <report name> report...'. 'N' or 'n' clears the form with nothing submitted. Any other answer is refused with '"<value>" is not a valid value to confirm...'. (restates SOAA-REQ-F-037, SOAA-REQ-F-038, SOAA-REQ-F-039, SOAA-REQ-F-040)
- **SOAA-C03-N-11**: The system shall hand a confirmed report request to batch processing for printing. On success it clears the form and shows '<report name> report submitted for printing ...'. If the hand-off fails it shows 'Unable to Write TDQ (JOBS)...' and does not claim success. (restates SOAA-REQ-F-041, SOAA-REQ-F-042, SOAA-REQ-F-043)
- **SOAA-C03-N-12**: The system shall print the transaction report from every transaction processed on or between the report's start and end dates, ordered by card number. (restates SOAA-REQ-F-044)

## Requirements

### Requirement 1: SOAA-REQ-F-021 (legacy interaction)

**Business need (SOAA-C03-N-01):** The system shall show Transaction Reports only to a signed-on user. Anyone arriving without a session is sent to the sign-on screen.

**As built today:** If the Transaction Reports program starts without any session data (no commarea), then the system shall transfer control to the sign-on program (COSGN00C).

#### Acceptance criteria

1. If the Transaction Reports program starts without any session data (no commarea), then the system shall transfer control to the sign-on program (COSGN00C). (rules SOAA-BR-022)
2. GIVEN A visitor with no signed-on session WHEN They try to open Transaction Reports directly THEN They are taken to the sign-on screen and the report form is not shown (SOAA-C03-AC-25; SOAA-BR-022)

### Requirement 2: SOAA-REQ-F-022 (formatting)

**Business need (SOAA-C03-N-02):** The system shall open Transaction Reports as a blank form ready for choosing Monthly, and shall refuse any other action with 'Invalid key pressed. Please see below...'.

**As built today:** When a user first arrives at the Transaction Reports screen from another screen, the system shall show a blank form with the cursor on the Monthly option.

#### Acceptance criteria

1. When a user first arrives at the Transaction Reports screen from another screen, the system shall show a blank form with the cursor on the Monthly option. (rules SOAA-BR-023)
2. GIVEN Arrived from: Main menu option 9 'Transaction Reports' WHEN the Transaction Reports screen processes these inputs THEN An empty report form is shown with the cursor on Monthly. (SOAA-C03-AC-01; SOAA-BR-023) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: SOAA-REQ-F-023 (legacy interaction)

**Business need (SOAA-C03-N-03):** The system shall let the operator leave Transaction Reports and return to the Main Menu.

**As built today:** When the user presses PF3 on the Transaction Reports screen, the system shall return the user to the main menu (COMEN01C).

#### Acceptance criteria

1. When the user presses PF3 on the Transaction Reports screen, the system shall return the user to the main menu (COMEN01C). (rules SOAA-BR-024)
2. GIVEN A signed-on operator on Transaction Reports WHEN They choose the Back control THEN They are returned to the Main Menu (SOAA-C03-AC-26; SOAA-BR-024)

### Requirement 4: SOAA-REQ-F-024 (legacy interaction)

**Business need (SOAA-C03-N-02):** The system shall open Transaction Reports as a blank form ready for choosing Monthly, and shall refuse any other action with 'Invalid key pressed. Please see below...'.

**As built today:** If the user presses any key other than Enter or PF3 on the Transaction Reports screen, then the system shall redisplay the screen with the message 'Invalid key pressed. Please see below...' and the cursor on the Monthly option.

#### Acceptance criteria

None: it is only about the old screen's handling of unsupported keys, which the modern screen replaces, so it has no acceptance criterion.

### Requirement 5: SOAA-REQ-F-025 (business rule)

**Business need (SOAA-C03-N-04):** The system shall prepare one report for each request: Monthly if marked, otherwise Yearly if marked, otherwise Custom if marked. When none is marked it shall submit nothing and ask with 'Select a report type to print report...'.

**As built today:** When the operator presses Enter on the Transaction Reports screen, the system shall prepare a Monthly report if the Monthly field is marked, otherwise a Yearly report if Yearly is marked, otherwise a Custom date-range report if Custom is marked.

#### Acceptance criteria

1. When the operator presses Enter on the Transaction Reports screen, the system shall prepare a Monthly report if the Monthly field is marked, otherwise a Yearly report if Yearly is marked, otherwise a Custom date-range report if Custom is marked. (rules SOAA-BR-026)
2. GIVEN Monthly: X; Yearly: X WHEN the screen processes these inputs THEN A Monthly report is prepared; the Yearly mark is ignored. (SOAA-C03-AC-02; SOAA-BR-026) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Yearly: X; Custom: X WHEN the screen processes these inputs THEN A Yearly report is prepared. (SOAA-C03-AC-03; SOAA-BR-026) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: SOAA-REQ-F-026 (business rule)

**Business need (SOAA-C03-N-04):** The system shall prepare one report for each request: Monthly if marked, otherwise Yearly if marked, otherwise Custom if marked. When none is marked it shall submit nothing and ask with 'Select a report type to print report...'.

**As built today:** If none of Monthly, Yearly or Custom is marked, then the system shall show 'Select a report type to print report...', put the cursor on the Monthly field, and submit nothing.

#### Acceptance criteria

1. If none of Monthly, Yearly or Custom is marked, then the system shall show 'Select a report type to print report...', put the cursor on the Monthly field, and submit nothing. (rules SOAA-BR-027)
2. GIVEN Monthly: (blank); Yearly: (blank); Custom: (blank) WHEN the Transaction Reports screen processes these inputs THEN 'Select a report type to print report...' is shown and no job is submitted. (SOAA-C03-AC-04; SOAA-BR-027) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: SOAA-REQ-F-027 (business rule)

**Business need (SOAA-C03-N-05):** The system shall give a Monthly report the period from the first to the last day of the current month.

**As built today:** When the operator selects the monthly report option, the system shall set the report period from the first day to the last day of the current month and request job submission for the 'Monthly' report.

#### Acceptance criteria

1. When the operator selects the monthly report option, the system shall set the report period from the first day to the last day of the current month and request job submission for the 'Monthly' report. (rules SOAA-BR-028)
2. GIVEN Monthly (MONTHLYI): X; Current date: 2027-02-10; Confirm (CONFIRMI): Y WHEN the Report Period Derivation processes these inputs THEN Report period is 2027-02-01 to 2027-02-28 (last day of the month) and the 'Monthly' report job is submitted (SOAA-C03-AC-05; SOAA-BR-028)

### Requirement 8: SOAA-REQ-F-028 (business rule)

**Business need (SOAA-C03-N-06):** The system shall give a Yearly report the period from January 1 to December 31 of the current year.

**As built today:** When the operator selects the yearly report option without the monthly option, the system shall set the report period from January 1 to December 31 of the current year and request job submission for the 'Yearly' report.

#### Acceptance criteria

1. When the operator selects the yearly report option without the monthly option, the system shall set the report period from January 1 to December 31 of the current year and request job submission for the 'Yearly' report. (rules SOAA-BR-029)
2. GIVEN Monthly: 'X'; Yearly: 'X'; Confirm: 'Y' WHEN the Report Period Derivation processes these inputs THEN The Monthly option takes precedence; the yearly period is not used (SOAA-C03-AC-06; SOAA-BR-029)

### Requirement 9: SOAA-REQ-F-029 (business rule)

**Business need (SOAA-C03-N-07):** The system shall accept a Custom period only when the start and end month, day and year are all entered and valid: the month up to 12, the day up to 31, the year numeric, and each date a real calendar date. It shall refuse the first failing field with its message ('Start Date - Not a valid date...' or 'End Date - Not a valid date...' for an impossible date) and place the operator on that field.

**As built today:** If a custom report is requested and any start or end month, day or year component is blank, then the system shall reject the request with the empty-component message for the first missing component and place the cursor on that field.

#### Acceptance criteria

1. If a custom report is requested and any start or end month, day or year component is blank, then the system shall reject the request with the empty-component message for the first missing component and place the cursor on that field. (rules SOAA-BR-030)
2. GIVEN Custom: 'X'; Start month: (blank); Start day: (blank) WHEN the Custom Report Date Validation processes these inputs THEN The request is rejected with 'Start Date - Month can NOT be empty...' and the cursor on the start month (SOAA-C03-AC-07; SOAA-BR-030) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Custom: 'X'; Start date: 03/01/2026; End month: '03'; End day: (blank) WHEN the Custom Report Date Validation processes these inputs THEN The request is rejected with 'End Date - Day can NOT be empty...' and the cursor on the end day (SOAA-C03-AC-08; SOAA-BR-030) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN Custom: 'X'; Start date: 03/01/2026; End month / day: '03' / '31'; End year: (blank) WHEN the Custom Report Date Validation processes these inputs THEN The request is rejected with 'End Date - Year can NOT be empty...' and the cursor on the end year (SOAA-C03-AC-09; SOAA-BR-030) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 10: SOAA-REQ-F-030 (design note)

**Business need (SOAA-C03-N-07):** The system shall accept a Custom period only when the start and end month, day and year are all entered and valid: the month up to 12, the day up to 31, the year numeric, and each date a real calendar date. It shall refuse the first failing field with its message ('Start Date - Not a valid date...' or 'End Date - Not a valid date...' for an impossible date) and place the operator on that field.

**As built today:** When the user asks for a Custom report and all six start and end date parts (month, day, year) have been entered, the system shall convert each part to a number and store it back zero-padded, the month and day as two digits and the year as four digits, before the dates are checked.

#### Acceptance criteria

1. When the user asks for a Custom report and all six start and end date parts (month, day, year) have been entered, the system shall convert each part to a number and store it back zero-padded, the month and day as two digits and the year as four digits, before the dates are checked. (rules SOAA-BR-031)
2. GIVEN Report type: Custom; Start month: 3; Start day: 5; Start year: 2026 WHEN the Transaction Reports screen processes these inputs THEN The start month is held as 03, the day as 05 and the year as 2026, and the date checks run on these values. (SOAA-C03-AC-10; SOAA-BR-031)
3. GIVEN Report type: Custom; End month: 12; End day: 31; End year: 2025 WHEN the Transaction Reports screen processes these inputs THEN The end date parts stay 12, 31 and 2025 and are passed on to the date checks. (SOAA-C03-AC-11; SOAA-BR-031)

### Requirement 11: SOAA-REQ-F-031 (business rule)

**Business need (SOAA-C03-N-07):** The system shall accept a Custom period only when the start and end month, day and year are all entered and valid: the month up to 12, the day up to 31, the year numeric, and each date a real calendar date. It shall refuse the first failing field with its message ('Start Date - Not a valid date...' or 'End Date - Not a valid date...' for an impossible date) and place the operator on that field.

**As built today:** If a custom month is non-numeric or above '12', a day is non-numeric or above '31', or a year is non-numeric, then the system shall reject the request with the matching not-valid message for the first failing component and place the cursor on that field.

#### Acceptance criteria

1. If a custom month is non-numeric or above '12', a day is non-numeric or above '31', or a year is non-numeric, then the system shall reject the request with the matching not-valid message for the first failing component and place the cursor on that field. (rules SOAA-BR-032)
2. GIVEN Custom: 'X'; Start date: 01/32/2026 (day '32'); End date: 12/31/2026 WHEN the Custom Report Date Validation processes these inputs THEN The request is rejected with 'Start Date - Not a valid Day...' and the cursor on the start day (SOAA-C03-AC-12; SOAA-BR-032) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 12: SOAA-REQ-F-032 (business rule)

**Business need (SOAA-C03-N-07):** The system shall accept a Custom period only when the start and end month, day and year are all entered and valid: the month up to 12, the day up to 31, the year numeric, and each date a real calendar date. It shall refuse the first failing field with its message ('Start Date - Not a valid date...' or 'End Date - Not a valid date...' for an impossible date) and place the operator on that field.

**As built today:** If a Custom report's start date passes the field checks but is not a real calendar date in format 'YYYY-MM-DD', then the system shall show 'Start Date - Not a valid date...' with the cursor on the start month and submit nothing.

#### Acceptance criteria

1. If a Custom report's start date passes the field checks but is not a real calendar date in format 'YYYY-MM-DD', then the system shall show 'Start Date - Not a valid date...' with the cursor on the start month and submit nothing. (rules SOAA-BR-033)
2. GIVEN Start date: 2023-02-30; End date: 2023-03-31 WHEN the Transaction Reports screen processes these inputs THEN 'Start Date - Not a valid date...' is shown and no job is submitted. (SOAA-C03-AC-13; SOAA-BR-033) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Start date: 2023-01-15; End date: 2023-03-31 WHEN the Transaction Reports screen processes these inputs THEN The start date is accepted and the end date is checked next. (SOAA-C03-AC-14; SOAA-BR-033) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 13: SOAA-REQ-F-033 (business rule)

**Business need (SOAA-C03-N-07):** The system shall accept a Custom period only when the start and end month, day and year are all entered and valid: the month up to 12, the day up to 31, the year numeric, and each date a real calendar date. It shall refuse the first failing field with its message ('Start Date - Not a valid date...' or 'End Date - Not a valid date...' for an impossible date) and place the operator on that field.

**As built today:** If the Custom start date has been accepted and the end date is not a real calendar date, then the system shall show 'End Date - Not a valid date...' with the cursor on the end month and submit nothing.

#### Acceptance criteria

1. If the Custom start date has been accepted and the end date is not a real calendar date, then the system shall show 'End Date - Not a valid date...' with the cursor on the end month and submit nothing. (rules SOAA-BR-034)
2. GIVEN Start date: 2023-01-01; End date: 2023-04-31 WHEN the Transaction Reports screen processes these inputs THEN 'End Date - Not a valid date...' is shown and no job is submitted. (SOAA-C03-AC-15; SOAA-BR-034) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 14: SOAA-REQ-F-034 (business rule)

**Business need (SOAA-C03-N-08):** The system shall accept a Custom date that is a real date but falls outside the date-checking service's supported range.

**As built today:** When the date check rejects a custom date only because it is outside the supported date range (message number '2513'), the system shall accept that date as valid.

#### Acceptance criteria

1. When the date check rejects a custom date only because it is outside the supported date range (message number '2513'), the system shall accept that date as valid. (rules SOAA-BR-035)
2. GIVEN Start date: 1500-01-01; Date check result: message number '2513' WHEN the Transaction Reports screen processes these inputs THEN The start date is accepted and processing continues. (SOAA-C03-AC-16; SOAA-BR-035)

### Requirement 15: SOAA-REQ-F-035 (business rule)

**Business need (SOAA-C03-N-09):** The system shall prepare a Custom report for the start and end dates exactly as entered, without requiring the start to be on or before the end, and shall ask for confirmation before submitting it.

**As built today:** The system shall not check that the Custom start date is on or before the end date, so a reversed period is accepted and submitted.

#### Acceptance criteria

1. The system shall not check that the Custom start date is on or before the end date, so a reversed period is accepted and submitted. (rules SOAA-BR-036)
2. GIVEN Start date: 2023-03-31; End date: 2023-01-01; Confirm: Y WHEN the Transaction Reports screen processes these inputs THEN The job is submitted and selects no transactions. (SOAA-C03-AC-17; SOAA-BR-036)

### Requirement 16: SOAA-REQ-F-036 (business rule)

**Business need (SOAA-C03-N-09):** The system shall prepare a Custom report for the start and end dates exactly as entered, without requiring the start to be on or before the end, and shall ask for confirmation before submitting it.

**As built today:** When a Custom report is requested and both custom dates pass every check, the system shall set the report period to the entered start and end dates, name the report 'Custom', and go on to the confirmation step before any job is sent.

#### Acceptance criteria

1. When a Custom report is requested and both custom dates pass every check, the system shall set the report period to the entered start and end dates, name the report 'Custom', and go on to the confirmation step before any job is sent. (rules SOAA-BR-037)
2. GIVEN Report type: Custom; Start date: 2023-01-01; End date: 2023-03-31 WHEN the Transaction Reports screen processes these inputs THEN The report is named 'Custom' with period 2023-01-01 to 2023-03-31 and the operator is asked to confirm. (SOAA-C03-AC-18; SOAA-BR-037)

### Requirement 17: SOAA-REQ-F-037 (business rule)

**Business need (SOAA-C03-N-10):** The system shall submit a report only when the operator answers 'Y' or 'y' to 'Please confirm to print the <report name> report...'. 'N' or 'n' clears the form with nothing submitted. Any other answer is refused with '"<value>" is not a valid value to confirm...'.

**As built today:** While a report request is ready to submit and the Confirm field is blank, the system shall show 'Please confirm to print the <report name> report...', put the cursor on Confirm, and submit nothing.

#### Acceptance criteria

1. While a report request is ready to submit and the Confirm field is blank, the system shall show 'Please confirm to print the <report name> report...', put the cursor on Confirm, and submit nothing. (rules SOAA-BR-038)
2. GIVEN Monthly is marked and the Confirm field is blank WHEN The operator submits the form THEN The message 'Please confirm to print the Monthly report...' is shown, focus is on Confirm and no report job is submitted (SOAA-C03-AC-27; SOAA-BR-038)

### Requirement 18: SOAA-REQ-F-038 (business rule)

**Business need (SOAA-C03-N-10):** The system shall submit a report only when the operator answers 'Y' or 'y' to 'Please confirm to print the <report name> report...'. 'N' or 'n' clears the form with nothing submitted. Any other answer is refused with '"<value>" is not a valid value to confirm...'.

**As built today:** When the Confirm field is 'Y' or 'y', the system shall submit the report job.

#### Acceptance criteria

1. When the Confirm field is 'Y' or 'y', the system shall submit the report job. (rules SOAA-BR-039)
2. GIVEN Report type: Yearly; Confirm: y WHEN the Transaction Reports screen processes these inputs THEN The Yearly report job is submitted. (SOAA-C03-AC-19; SOAA-BR-039)

### Requirement 19: SOAA-REQ-F-039 (business rule)

**Business need (SOAA-C03-N-10):** The system shall submit a report only when the operator answers 'Y' or 'y' to 'Please confirm to print the <report name> report...'. 'N' or 'n' clears the form with nothing submitted. Any other answer is refused with '"<value>" is not a valid value to confirm...'.

**As built today:** When the Confirm field is 'N' or 'n', the system shall clear all entry fields, redisplay the screen with the cursor on Monthly and no message, and submit nothing.

#### Acceptance criteria

1. When the Confirm field is 'N' or 'n', the system shall clear all entry fields, redisplay the screen with the cursor on Monthly and no message, and submit nothing. (rules SOAA-BR-040)
2. GIVEN Report type: Monthly; Confirm: N WHEN the Transaction Reports screen processes these inputs THEN All fields are cleared and no job is submitted. (SOAA-C03-AC-20; SOAA-BR-040) *Legacy interaction: clear, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 20: SOAA-REQ-F-040 (business rule)

**Business need (SOAA-C03-N-10):** The system shall submit a report only when the operator answers 'Y' or 'y' to 'Please confirm to print the <report name> report...'. 'N' or 'n' clears the form with nothing submitted. Any other answer is refused with '"<value>" is not a valid value to confirm...'.

**As built today:** If the Confirm field holds any value other than 'Y', 'y', 'N' or 'n', then the system shall show '"<value>" is not a valid value to confirm...', put the cursor on Confirm, and submit nothing.

#### Acceptance criteria

1. If the Confirm field holds any value other than 'Y', 'y', 'N' or 'n', then the system shall show '"<value>" is not a valid value to confirm...', put the cursor on Confirm, and submit nothing. (rules SOAA-BR-041)
2. GIVEN Yearly is marked and the Confirm field holds 'X' WHEN The operator submits the form THEN The message '"X" is not a valid value to confirm...' is shown, focus is on Confirm and no report job is submitted (SOAA-C03-AC-28; SOAA-BR-041)

### Requirement 21: SOAA-REQ-F-041 (design note)

**Business need (SOAA-C03-N-11):** The system shall hand a confirmed report request to batch processing for printing. On success it clears the form and shows '<report name> report submitted for printing ...'. If the hand-off fails it shows 'Unable to Write TDQ (JOBS)...' and does not claim success.

**As built today:** When a report request is confirmed, the system shall write the prepared batch job to the job submission queue 'JOBS' one 80-character line at a time, from the first line up to and including the '/*EOF' line or the first blank line, and never more than 1000 lines.

#### Acceptance criteria

1. When a report request is confirmed, the system shall write the prepared batch job to the job submission queue 'JOBS' one 80-character line at a time, from the first line up to and including the '/*EOF' line or the first blank line, and never more than 1000 lines. (rules SOAA-BR-042)
2. GIVEN Confirm: Y; Report type: Monthly WHEN the Transaction Reports screen processes these inputs THEN Every job line through '/*EOF' is written to queue 'JOBS' and the job is submitted to run. (SOAA-C03-AC-21; SOAA-BR-042)

### Requirement 22: SOAA-REQ-F-042 (error handling)

**Business need (SOAA-C03-N-11):** The system shall hand a confirmed report request to batch processing for printing. On success it clears the form and shows '<report name> report submitted for printing ...'. If the hand-off fails it shows 'Unable to Write TDQ (JOBS)...' and does not claim success.

**As built today:** If a job line cannot be written to the queue 'JOBS', then the system shall stop sending the job, show 'Unable to Write TDQ (JOBS)...' with the cursor on the Monthly field, and not show a success message.

#### Acceptance criteria

1. If a job line cannot be written to the queue 'JOBS', then the system shall stop sending the job, show 'Unable to Write TDQ (JOBS)...' with the cursor on the Monthly field, and not show a success message. (rules SOAA-BR-043)
2. GIVEN Confirm: Y; Queue 'JOBS' write: fails WHEN the Transaction Reports screen processes these inputs THEN 'Unable to Write TDQ (JOBS)...' is shown and no further job lines are written. (SOAA-C03-AC-22; SOAA-BR-043) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 23: SOAA-REQ-F-043 (formatting)

**Business need (SOAA-C03-N-11):** The system shall hand a confirmed report request to batch processing for printing. On success it clears the form and shows '<report name> report submitted for printing ...'. If the hand-off fails it shows 'Unable to Write TDQ (JOBS)...' and does not claim success.

**As built today:** When a report job has been sent with no error, the system shall clear all entry fields, put the cursor on the Monthly field, and show in green '<report name> report submitted for printing ...'.

#### Acceptance criteria

1. When a report job has been sent with no error, the system shall clear all entry fields, put the cursor on the Monthly field, and show in green '<report name> report submitted for printing ...'. (rules SOAA-BR-044)
2. GIVEN Monthly is marked, Confirm is 'Y' and the report job is handed off without error WHEN The operator submits the form THEN All entry fields are cleared, focus is on Monthly and the success message 'Monthly report submitted for printing ...' is shown (SOAA-C03-AC-29; SOAA-BR-044)

### Requirement 24: SOAA-REQ-F-044 (business rule)

**Business need (SOAA-C03-N-12):** The system shall print the transaction report from every transaction processed on or between the report's start and end dates, ordered by card number.

**As built today:** The submitted report job shall select the transactions whose processed date (TRAN-PROC-DT) falls on or between the report start and end dates, sort them by card number, and print the transaction report from them.

#### Acceptance criteria

1. The submitted report job shall select the transactions whose processed date (TRAN-PROC-DT) falls on or between the report start and end dates, sort them by card number, and print the transaction report from them. (rules SOAA-BR-045)
2. GIVEN Report period: 2023-01-01 to 2023-03-31; Transaction processed date: 2023-03-31 WHEN the submitted report job processes these inputs THEN The transaction is included in the report. (SOAA-C03-AC-23; SOAA-BR-045)
3. GIVEN Report period: 2023-01-01 to 2023-03-31; Transaction processed date: 2023-04-01 WHEN the submitted report job processes these inputs THEN The transaction is left out of the report. (SOAA-C03-AC-24; SOAA-BR-045)
