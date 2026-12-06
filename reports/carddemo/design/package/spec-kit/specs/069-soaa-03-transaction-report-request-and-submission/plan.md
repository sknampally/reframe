# Implementation plan: Transaction report request and submission (SOAA-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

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

## Data model

- COCOM01Y (working storage of CORPT00C): see data-contracts.md.
- COTTL01Y (working storage of CORPT00C): see data-contracts.md.
- CSDAT01Y (working storage of CORPT00C): see data-contracts.md.
- CSMSG01Y (working storage of CORPT00C): see data-contracts.md.
- CVTRA05Y (working storage of CORPT00C): see data-contracts.md.

## Design notes

- SOAA-BR-031: Read each custom date part as a number and build the start and end dates as YYYY-MM-DD (month and day two digits, year four) before the calendar check. A date-picker or typed date fields in the new screen can replace this step.
- SOAA-BR-042: A confirmed request becomes a message to the batch scheduler: run the transaction-report job with the report name and the start and end dates as parameters. The scheduler must say whether it accepted the request, so that a failure can be reported to the operator. The line-by-line, 80-character, 1000-line job text is not needed.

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

