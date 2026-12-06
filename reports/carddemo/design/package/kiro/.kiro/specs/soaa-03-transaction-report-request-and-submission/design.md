# Design: Transaction report request and submission (SOAA-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

An operator uses Transaction Reports to ask for a transaction report covering the current month, the current year or a custom date range. They confirm the request and it is sent for printing. The period must be exactly right. A custom date that is incomplete or not a real calendar date must be refused with a message naming the field. Nothing may be submitted until the operator answers 'Y' to the confirmation.

Runs as online. Journeys: J10.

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