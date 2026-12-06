# Transaction report request and submission (SOAA-C03)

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

## Screens and components

### Transaction reports (S-TRANSACTION-REPORTS)

Request a monthly, yearly or custom-period transaction report for printing, confirm it in a dialog and see that it was submitted.

Prototype: `ui-reference/index.html#/S-TRANSACTION-REPORTS`. Replaces the legacy screens CORPT0A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Request a transaction report | form | Report type, period and submit; opens empty with focus on Report type; tab order: Report type, Start date, End date, Submit, Clear |  |  | SOAA-REQ-F-021, SOAA-REQ-F-022 |
| Report type | radio | Monthly (this month, first to last day) / Yearly (this year, 1 January to 31 December) / Custom period; the period's dates are shown beside Monthly and Yearly | Required: if none is chosen show 'Select a report type to print report...' as 'Select a report type: Monthly, Yearly or Custom period.' and move focus here. |  | SOAA-REQ-F-025, SOAA-REQ-F-026, SOAA-REQ-F-027, SOAA-REQ-F-028 |
| Start date | date | Start of the custom period, shown and required only for Custom period; typed as MM/DD/YYYY or picked | Required for Custom: a blank part shows 'Start Date - Month can NOT be empty...', 'Start Date - Day can NOT be empty...' or 'Start Date - Year can NOT be empty...'; a month above 12, a day above 31 or a non-numeric year shows 'Start Date - Not a valid Month...', 'Start Date - Not a valid Day...' or 'Start Date - Not a valid Year...'; a date not on the calendar shows 'Start Date - Not a valid date...' as 'Start date is not a real date - enter it as MM/DD/YYYY.' A date rejected only as outside the supported range (message 2513) is accepted. |  | SOAA-REQ-F-029, SOAA-REQ-F-030, SOAA-REQ-F-031, SOAA-REQ-F-032, SOAA-REQ-F-034 |
| End date | date | End of the custom period, Custom period only; typed as MM/DD/YYYY or picked | Required for Custom: a blank part shows 'End Date - Month can NOT be empty...', 'End Date - Day can NOT be empty...' or 'End Date - Year can NOT be empty...'; invalid parts show 'End Date - Not a valid Month...', 'End Date - Not a valid Day...' or 'End Date - Not a valid Year...'; a date not on the calendar shows 'End Date - Not a valid date...' as 'End date is not a real date - enter it as MM/DD/YYYY.' A date rejected only as outside the supported range (message 2513) is accepted. The end date is not checked against the start date, so a reversed period is accepted as today. |  | SOAA-REQ-F-029, SOAA-REQ-F-031, SOAA-REQ-F-033, SOAA-REQ-F-034, SOAA-REQ-F-035 |
| Submit report for printing | button | Checks the entries, sets the report period and name, then asks for confirmation |  |  | SOAA-REQ-F-025, SOAA-REQ-F-036 |
| Print the <report name> report? | dialog | Report name and period with Submit (Y) and Cancel (N); focus starts on Submit. The job selects transactions processed in the period, sorted by card number | Nothing is submitted until the user confirms ('Please confirm to print the <report name> report...'); only Submit or Cancel can be chosen, so the legacy '"<value>" is not a valid value to confirm...' cannot arise. Cancel clears the form. |  | SOAA-REQ-F-037, SOAA-REQ-F-038, SOAA-REQ-F-039, SOAA-REQ-F-040, SOAA-REQ-F-041, SOAA-REQ-F-044 |
| Report status | message | Success: '<report name> report submitted for printing ...', then the form is cleared with focus on Report type. Error: 'Unable to Write TDQ (JOBS)...' shown as 'The report could not be sent for printing. Try again, or contact support with the reference in the header.' A key with no action: 'Invalid key pressed. Please see below...'. Field errors are listed in an error summary linking to each field. | Shows the first failing check, says what to fix and moves focus to that field. |  | SOAA-REQ-F-024, SOAA-REQ-F-042, SOAA-REQ-F-043 |
| Clear | button | Clears all entries and returns focus to Report type (new) |  |  | SOAA-REQ-F-039 |
| Back to Home | link |  |  | S-HOME | SOAA-REQ-F-023 |

Also in its journeys, with nothing of this capability: Home (S-HOME).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- SOAA-BR-022 Screen navigation and session entry: session plumbing.
- SOAA-BR-024 Screen navigation and session entry: an exit key.
- SOAA-BR-025 Screen navigation and session entry: an unsupported key.

## Data models

- COCOM01Y (working storage of CORPT00C): see data-contracts.md.
- COTTL01Y (working storage of CORPT00C): see data-contracts.md.
- CSDAT01Y (working storage of CORPT00C): see data-contracts.md.
- CSMSG01Y (working storage of CORPT00C): see data-contracts.md.
- CVTRA05Y (working storage of CORPT00C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| SOAA-BR-022 | Screen navigation and session entry | legacy interaction | WHEN the Transaction Reports program starts without any session data (no commarea), THE Transaction Reports screen SHALL transfer control to the sign-on program (COSGN00C). | medium | app/cbl/CORPT00C.cbl:172-197, app/cbl/CORPT00C.cbl:540-551, app/cbl/CORPT00C.cbl:556-590, app/cpy/CSMSG01Y.cpy:20-21 |
| SOAA-BR-023 | Screen navigation and session entry | formatting | WHEN a user first arrives at the Transaction Reports screen from another screen, THE Transaction Reports screen SHALL show a blank form with the cursor on the Monthly option. | medium | app/cbl/CORPT00C.cbl:172-197, app/cbl/CORPT00C.cbl:540-551, app/cbl/CORPT00C.cbl:556-590, app/cpy/CSMSG01Y.cpy:20-21 |
| SOAA-BR-024 | Screen navigation and session entry | legacy interaction | WHEN the user presses PF3 on the Transaction Reports screen, THE Transaction Reports screen SHALL return the user to the main menu (COMEN01C). | medium | app/cbl/CORPT00C.cbl:172-197, app/cbl/CORPT00C.cbl:540-551, app/cbl/CORPT00C.cbl:556-590, app/cpy/CSMSG01Y.cpy:20-21 |
| SOAA-BR-025 | Screen navigation and session entry | legacy interaction | WHEN the user presses any key other than Enter or PF3 on the Transaction Reports screen, THE Transaction Reports screen SHALL redisplay the screen with the message 'Invalid key pressed. Please see below...' and the cursor on the Monthly option. | medium | app/cbl/CORPT00C.cbl:172-197, app/cbl/CORPT00C.cbl:540-551, app/cbl/CORPT00C.cbl:556-590, app/cpy/CSMSG01Y.cpy:20-21 |
| SOAA-BR-026 | Report type selection and precedence | business rule | WHEN the operator presses Enter on the Transaction Reports screen, THE screen SHALL prepare a Monthly report if the Monthly field is marked, otherwise a Yearly report if Yearly is marked, otherwise a Custom date-range report if Custom is marked. | high | app/cbl/CORPT00C.cbl:212-213, app/cbl/CORPT00C.cbl:239, app/cbl/CORPT00C.cbl:256, app/cbl/CORPT00C.cbl:437-443 |
| SOAA-BR-027 | Require a report type selection | business rule | WHEN none of Monthly, Yearly or Custom is marked, THE Transaction Reports screen SHALL show 'Select a report type to print report...', put the cursor on the Monthly field, and submit nothing. | high | app/cbl/CORPT00C.cbl:212-213, app/cbl/CORPT00C.cbl:239, app/cbl/CORPT00C.cbl:256, app/cbl/CORPT00C.cbl:437-443 |
| SOAA-BR-028 | Derive current month report period | business rule | WHEN the operator selects the monthly report option (`MONTHLYI` not blank), THE Report Period Derivation SHALL set the report period from the first day to the last day of the current month and request job submission for the 'Monthly' report | medium | app/cbl/CORPT00C.cbl:208,212-215,217-221,223-230,232-236,238, app/cbl/CORPT00C.cbl:213-238 |
| SOAA-BR-029 | Derive current year report period | business rule | WHEN the operator selects the yearly report option (`YEARLYI` not blank) without the monthly option, THE Report Period Derivation SHALL set the report period from January 1 to December 31 of the current year and request job submission for the 'Yearly' report | medium | app/cbl/CORPT00C.cbl:239-241,243-248,250-253,255, app/cbl/CORPT00C.cbl:239-255 |
| SOAA-BR-030 | Require all custom date components | business rule | IF a custom report is requested and any start or end month, day or year component is blank, THEN THE Custom Report Date Validation SHALL reject the request with the empty-component message for the first missing component and place the cursor on that field | medium | app/cbl/CORPT00C.cbl:256,258-262,264-269,271-276,278-283,285-290,292-297,299-303, app/cbl/CORPT00C.cbl:258-303 |
| SOAA-BR-031 | Normalize entered custom date components | design note | WHEN the user asks for a Custom report and all six start and end date parts (month, day, year) have been entered, THE Transaction Reports screen SHALL convert each part to a number and store it back zero-padded, the month and day as two digits and the year as four digits, before the dates are checked. | medium | app/cbl/CORPT00C.cbl:74-75, app/cbl/CORPT00C.cbl:256-303, app/cbl/CORPT00C.cbl:305-327, app/cbl/CORPT00C.cbl:556-590 |
| SOAA-BR-032 | Validate custom date component ranges | business rule | IF a custom month is non-numeric or above '12', a day is non-numeric or above '31', or a year is non-numeric, THEN THE Custom Report Date Validation SHALL reject the request with the matching not-valid message for the first failing component and place the cursor on that field | medium | app/cbl/CORPT00C.cbl:329-332,334-336,338-341,343-345,347-349,351-353,355-358,360-362,364-367,369-371,373-375,377-379, app/cbl/CORPT00C.cbl:305-379 |
| SOAA-BR-033 | Validate custom start date calendar | business rule | WHEN a Custom report's start date passes the field checks, THE Transaction Reports screen SHALL check it is a real calendar date in format 'YYYY-MM-DD' and, if not, show 'Start Date - Not a valid date...' with the cursor on the start month and submit nothing. | high | app/cbl/CORPT00C.cbl:381-436, app/cbl/CORPT00C.cbl:556-580, app/cbl/CSUTLDTC.cbl:59-70, app/cbl/CSUTLDTC.cbl:116-145 |
| SOAA-BR-034 | Validate custom end date calendar | business rule | WHEN the Custom start date has been accepted, THE Transaction Reports screen SHALL check the end date the same way and, if it is not a real calendar date, show 'End Date - Not a valid date...' with the cursor on the end month and submit nothing. | high | app/cbl/CORPT00C.cbl:381-436, app/cbl/CORPT00C.cbl:556-580, app/cbl/CSUTLDTC.cbl:59-70, app/cbl/CSUTLDTC.cbl:116-145 |
| SOAA-BR-035 | Validate custom start date calendar | business rule | WHEN the date check rejects a custom date only because it is outside the supported date range (message number '2513'), THE Transaction Reports screen SHALL accept that date as valid. | high | app/cbl/CORPT00C.cbl:381-436, app/cbl/CORPT00C.cbl:556-580, app/cbl/CSUTLDTC.cbl:59-70, app/cbl/CSUTLDTC.cbl:116-145 |
| SOAA-BR-036 | Custom dates must be real calendar dates (out-of-range dates tolerated); no start <= end check | business rule | THE Transaction Reports screen SHALL NOT check that the Custom start date is on or before the end date, so a reversed period is accepted and submitted. | high | app/cbl/CORPT00C.cbl:381-436, app/cbl/CORPT00C.cbl:556-580, app/cbl/CSUTLDTC.cbl:59-70, app/cbl/CSUTLDTC.cbl:116-145 |
| SOAA-BR-037 | Prepare custom report job parameters | business rule | WHEN a Custom report is requested and both custom dates pass every check, THE Transaction Reports screen SHALL set the report period to the entered start and end dates, name the report 'Custom', and go on to the confirmation step before any job is sent. | high | app/cbl/CORPT00C.cbl:81-127, app/cbl/CORPT00C.cbl:429-436, app/cbl/CORPT00C.cbl:445-456, app/cbl/CORPT00C.cbl:496-535 |
| SOAA-BR-038 | Prompt for submission confirmation | business rule | WHEN a report request is ready to submit and the Confirm field is blank, THE Transaction Reports screen SHALL show 'Please confirm to print the <report name> report...', put the cursor on Confirm, and submit nothing. | high | app/cbl/CORPT00C.cbl:462-494, app/cbl/CORPT00C.cbl:633-646, app/cbl/CORPT00C.cbl:556-580 |
| SOAA-BR-039 | Interpret operator confirmation answer | business rule | WHEN the Confirm field is 'Y' or 'y', THE Transaction Reports screen SHALL submit the report job. | high | app/cbl/CORPT00C.cbl:462-494, app/cbl/CORPT00C.cbl:633-646, app/cbl/CORPT00C.cbl:556-580 |
| SOAA-BR-040 | Interpret operator confirmation answer | business rule | WHEN the Confirm field is 'N' or 'n', THE Transaction Reports screen SHALL clear all entry fields, redisplay the screen with the cursor on Monthly and no message, and submit nothing. | high | app/cbl/CORPT00C.cbl:462-494, app/cbl/CORPT00C.cbl:633-646, app/cbl/CORPT00C.cbl:556-580 |
| SOAA-BR-041 | Interpret operator confirmation answer | business rule | WHEN the Confirm field holds any value other than 'Y', 'y', 'N' or 'n', THE Transaction Reports screen SHALL show '"<value>" is not a valid value to confirm...', put the cursor on Confirm, and submit nothing. | high | app/cbl/CORPT00C.cbl:462-494, app/cbl/CORPT00C.cbl:633-646, app/cbl/CORPT00C.cbl:556-580 |
| SOAA-BR-042 | Send report job lines for submission | design note | WHEN a report request is confirmed, THE Transaction Reports screen SHALL write the prepared batch job to the job submission queue 'JOBS' one 80-character line at a time, from the first line up to and including the '/*EOF' line or the first blank line, and never more than 1000 lines. | high | app/cbl/CORPT00C.cbl:81-127, app/cbl/CORPT00C.cbl:429-436, app/cbl/CORPT00C.cbl:445-456, app/cbl/CORPT00C.cbl:496-535 |
| SOAA-BR-043 | Report job submission via internal reader and success outcome | error handling | WHEN a job line cannot be written to the queue 'JOBS', THE Transaction Reports screen SHALL stop sending the job, show 'Unable to Write TDQ (JOBS)...' with the cursor on the Monthly field, and not show a success message. | high | app/cbl/CORPT00C.cbl:81-127, app/cbl/CORPT00C.cbl:429-436, app/cbl/CORPT00C.cbl:445-456, app/cbl/CORPT00C.cbl:496-535 |
| SOAA-BR-044 | Confirm successful report submission | formatting | WHEN a report job has been sent with no error, THE Transaction Reports screen SHALL clear all entry fields, put the cursor on the Monthly field, and show in green '<report name> report submitted for printing ...'. | high | app/cbl/CORPT00C.cbl:81-127, app/cbl/CORPT00C.cbl:429-436, app/cbl/CORPT00C.cbl:445-456, app/cbl/CORPT00C.cbl:496-535 |
| SOAA-BR-045 | Report job submission via internal reader and success outcome | business rule | THE submitted report job SHALL select the transactions whose processed date (TRAN-PROC-DT) falls on or between the report start and end dates, sort them by card number, and print the transaction report from them. | high | app/cbl/CORPT00C.cbl:81-127, app/cbl/CORPT00C.cbl:429-436, app/cbl/CORPT00C.cbl:445-456, app/cbl/CORPT00C.cbl:496-535 |

### Worked examples

- SOAA-BR-022: Session data passed = none → The user is sent to the sign-on screen (COSGN00C).
- SOAA-BR-023: Arrived from = Main menu option 9 'Transaction Reports' → An empty report form is shown with the cursor on Monthly.
- SOAA-BR-024: Key pressed = PF3 → The main menu (COMEN01C) is shown.
- SOAA-BR-025: Key pressed = PF5 → The screen is shown again with 'Invalid key pressed. Please see below...' and the cursor on Monthly.
- SOAA-BR-025: Key pressed = PF7 → The screen is shown again with 'Invalid key pressed. Please see below...'.
- SOAA-BR-026: Monthly = X; Yearly = X → A Monthly report is prepared; the Yearly mark is ignored.
- SOAA-BR-026: Yearly = X; Custom = X → A Yearly report is prepared.
- SOAA-BR-027: Monthly = (blank); Yearly = (blank); Custom = (blank) → 'Select a report type to print report...' is shown and no job is submitted.
- SOAA-BR-028: Monthly (MONTHLYI) = X; Current date = 2027-02-10; Confirm (CONFIRMI) = Y → Report period is 2027-02-01 to 2027-02-28 (last day of the month) and the 'Monthly' report job is submitted
- SOAA-BR-029: Monthly = 'X'; Yearly = 'X'; Confirm = 'Y' → The Monthly option takes precedence; the yearly period is not used
- SOAA-BR-030: Custom = 'X'; Start month = (blank); Start day = (blank) → The request is rejected with 'Start Date - Month can NOT be empty...' and the cursor on the start month
- SOAA-BR-030: Custom = 'X'; Start date = 03/01/2026; End month = '03'; End day = (blank) → The request is rejected with 'End Date - Day can NOT be empty...' and the cursor on the end day
- SOAA-BR-030: Custom = 'X'; Start date = 03/01/2026; End month / day = '03' / '31'; End year = (blank) → The request is rejected with 'End Date - Year can NOT be empty...' and the cursor on the end year
- SOAA-BR-031: Report type = Custom; Start month = 3; Start day = 5; Start year = 2026 → The start month is held as 03, the day as 05 and the year as 2026, and the date checks run on these values.
- SOAA-BR-031: Report type = Custom; End month = 12; End day = 31; End year = 2025 → The end date parts stay 12, 31 and 2025 and are passed on to the date checks.
- SOAA-BR-032: Custom = 'X'; Start date = 01/32/2026 (day '32'); End date = 12/31/2026 → The request is rejected with 'Start Date - Not a valid Day...' and the cursor on the start day
- SOAA-BR-033: Start date = 2023-02-30; End date = 2023-03-31 → 'Start Date - Not a valid date...' is shown and no job is submitted.
- SOAA-BR-033: Start date = 2023-01-15; End date = 2023-03-31 → The start date is accepted and the end date is checked next.
- SOAA-BR-034: Start date = 2023-01-01; End date = 2023-04-31 → 'End Date - Not a valid date...' is shown and no job is submitted.
- SOAA-BR-035: Start date = 1500-01-01; Date check result = message number '2513' → The start date is accepted and processing continues.
- SOAA-BR-036: Start date = 2023-03-31; End date = 2023-01-01; Confirm = Y → The job is submitted and selects no transactions.
- SOAA-BR-037: Report type = Custom; Start date = 2023-01-01; End date = 2023-03-31 → The report is named 'Custom' with period 2023-01-01 to 2023-03-31 and the operator is asked to confirm.
- SOAA-BR-039: Report type = Yearly; Confirm = y → The Yearly report job is submitted.
- SOAA-BR-040: Report type = Monthly; Confirm = N → All fields are cleared and no job is submitted.
- SOAA-BR-042: Confirm = Y; Report type = Monthly → Every job line through '/*EOF' is written to queue 'JOBS' and the job is submitted to run.
- SOAA-BR-043: Confirm = Y; Queue 'JOBS' write = fails → 'Unable to Write TDQ (JOBS)...' is shown and no further job lines are written.
- SOAA-BR-045: Report period = 2023-01-01 to 2023-03-31; Transaction processed date = 2023-03-31 → The transaction is included in the report.
- SOAA-BR-045: Report period = 2023-01-01 to 2023-03-31; Transaction processed date = 2023-04-01 → The transaction is left out of the report.

## Decision tables

#### Report type selection

| Monthly marked | Yearly marked | Custom marked | Report prepared | Rule |
|---|---|---|---|---|
| Yes | - | - | Monthly report: first to last day of current month | SOAA-BR-028 |
| No | Yes | - | Yearly report: January 1 to December 31 of current year | SOAA-BR-029 |
| No | No | Yes | Custom date-range report from the entered dates | SOAA-BR-026 |
| No | No | No | Show 'Select a report type to print report...', cursor on Monthly, submit nothing | SOAA-BR-027 |

#### Custom date validation

| All six date parts entered | Month/day/year components numeric and in range | Start date a real calendar date (or only out of supported range, 2513) | End date a real calendar date (or only out of supported range, 2513) | Custom request result | Rule |
|---|---|---|---|---|---|
| No | - | - | - | Reject with empty-component message, cursor on first missing component | SOAA-BR-030 |
| Yes | No | - | - | Reject with not-valid message for first failing component, cursor on that field | SOAA-BR-032 |
| Yes | Yes | No | - | Show 'Start Date - Not a valid date...', cursor on start month, submit nothing | SOAA-BR-033 |
| Yes | Yes | Yes | No | Show 'End Date - Not a valid date...', cursor on end month, submit nothing | SOAA-BR-034 |
| Yes | Yes | Yes | Yes | Set period to entered dates, name report 'Custom', go to confirmation (no start-before-end check) | SOAA-BR-037 |

#### Confirmation answer

| Confirm field value | Submission result | Rule |
|---|---|---|
| Blank | Show 'Please confirm to print the <report name> report...', cursor on Confirm, submit nothing | SOAA-BR-038 |
| 'Y' or 'y' | Submit the report job | SOAA-BR-039 |
| 'N' or 'n' | Clear fields, cursor on Monthly, no message, submit nothing | SOAA-BR-040 |
| Any other value | Show '"<value>" is not a valid value to confirm...', cursor on Confirm, submit nothing | SOAA-BR-041 |

#### Transaction Reports entry and key handling

| Session data present | Key pressed | Screen response | Rule |
|---|---|---|---|
| No | - | Transfer to sign-on program (COSGN00C) | SOAA-BR-022 |
| Yes | Enter | Prepare report per selected type | SOAA-BR-026 |
| Yes | PF3 | Return to main menu (COMEN01C) | SOAA-BR-024 |
| Yes | Any other key | Redisplay with 'Invalid key pressed. Please see below...', cursor on Monthly | SOAA-BR-025 |


## Design notes

- SOAA-BR-031: Read each custom date part as a number and build the start and end dates as YYYY-MM-DD (month and day two digits, year four) before the calendar check. A date-picker or typed date fields in the new screen can replace this step.
- SOAA-BR-042: A confirmed request becomes a message to the batch scheduler: run the transaction-report job with the report name and the start and end dates as parameters. The scheduler must say whether it accepted the request, so that a failure can be reported to the operator. The line-by-line, 80-character, 1000-line job text is not needed.

## Open questions

- SME-158: On the transaction report screen, when someone enters a custom date range: (a) should the system reject a range where the end date is before the start date, and (b) the date check currently accepts any date it flags with message code 2513 ('outside the supported range') — what does that code mean for the business, and should such dates still be accepted? (Business analyst) On SOAA-BR-032, SOAA-BR-029, SOAA-BR-028, SOAA-BR-030, SOAA-BR-031, SOAA-BR-027, SOAA-BR-035, SOAA-BR-036, SOAA-BR-037, SOAA-BR-042, SOAA-BR-044, SOAA-BR-038, SOAA-BR-041.
- SME-159: When the report job is sent for processing, writing stops after 1,000 lines even if the end-of-job marker was never reached. Should that be treated as an error, and if so, what should the user see? (Operations) On SOAA-BR-032, SOAA-BR-029, SOAA-BR-028, SOAA-BR-030, SOAA-BR-031, SOAA-BR-027, SOAA-BR-035, SOAA-BR-037, SOAA-BR-042, SOAA-BR-044, SOAA-BR-038, SOAA-BR-041.
- SME-160: The 'Monthly' report always covers the current calendar month, from the 1st to the end of the month. Reviewers disagreed on whether this rule is critical to the system's core purpose or costly if wrong. Which is it, and is this the right period? (Reporting business owner) On SOAA-BR-028.
- SME-161: On the report screen, should a custom date with a non-numeric or zero month or day be rejected straight away with a message naming that field, or is it enough for the later calendar-date check to catch it? (Reporting business owner) On SOAA-BR-032.
- SME-162: Should the report period select transactions by their processing date rather than their origination date? And if sending the report job fails partway through, how should the partly sent job be handled? (Reporting business owner) On SOAA-BR-045.
- DEF-044: Is this intended? There is no check that the custom start date is on or before the end date; a reversed range is submitted and produces an empty report. Dates outside the supported range (message 2513) are also let through. (Subject-matter expert) On SOAA-BR-035, SOAA-BR-036.
- DEF-078: Is this intended? If a write to queue 'JOBS' fails part-way, the lines already written stay on the queue (an incomplete job is left for the internal reader); nothing removes or flags them. (Subject-matter expert) On SOAA-BR-037, SOAA-BR-042, SOAA-BR-045, SOAA-BR-044.
- DEF-110: Is this intended? The conversion runs before the 'Not a valid Month/Day' checks. An entry that is not a number is converted by NUMVAL-C before those checks look at it, and the unsigned 2- and 4-digit targets drop any sign and any extra high-order digits. So the later numeric checks see the converted value, not what the user typed. (Subject-matter expert) On SOAA-BR-031.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (29 in all).
