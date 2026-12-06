# Implementation plan: Validate dates against a format mask (APPA-C28)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Update account (S-ACCOUNT-UPDATE)

Change an account and its customer in one form: fetch, edit, review the changes (every check runs and each failing field shows its own message), then confirm to save. Replaces the Enter / F5 / F12 state cycle with Review, Save and Discard buttons.

Prototype: `ui-reference/index.html#/S-ACCOUNT-UPDATE`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Open Date | date | Open Date as one date (picker or typed YYYY-MM-DD) | 'Open Date : Year must be supplied.', 'Open Date must be 4 digit number.', 'Open Date : Century is not valid.' (years 1900-2099), 'Open Date : Month must be supplied.', 'Open Date: Month must be a number between 1 and 12.', 'Open Date : Day must be supplied.', 'Open Date:day must be a number between 1 and 31.', 'Open Date:Cannot have 31 days in this month.', 'Open Date:Cannot have 30 days in this month.', 'Open Date:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused |  | APPA-REQ-F-163, APPA-REQ-F-164, APPA-REQ-F-165, APPA-REQ-F-166, APPA-REQ-F-167, APPA-REQ-F-168, APPA-REQ-F-169, APPA-REQ-F-170, APPA-REQ-F-171 |

Also in its journeys, with nothing of this capability: Account (S-ACCOUNT-VIEW).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- APPA-BR-205 Submit date and mask for conversion: session plumbing.
- APPA-BR-212 Report insufficient date data: session plumbing.
- APPA-BR-213 Report invalid era: session plumbing.
- APPA-BR-214 Report unsupported date range: session plumbing.
- APPA-BR-215 Report invalid month: session plumbing.
- APPA-BR-216 Report zero year in era: session plumbing.
- APPA-BR-218 Report date as generally invalid: session plumbing.

## Data model

None found in the source.

## Design notes

- APPA-BR-206: Provide one shared date-validation function that takes a date and a format, starts each call with an empty result, and returns a structured result (severity, message number, result text, date tested, format used) that the screens can read field by field; a standard date library replaces the system date service, and the fixed 80-character message layout is not needed.
- APPA-BR-207: Expose the severity as the function's outcome (for example a status value in the result) so callers can tell valid from invalid without parsing the text; no separate program return code is needed.

## Decision tables

#### Date validation result by date-conversion outcome

| Date-conversion outcome | Severity and result text | Rule |
|---|---|---|
| valid calendar date matching the mask | Severity '0000', 'Date is valid' | APPA-BR-208 |
| bad date value | Non-zero severity, message number 2508, 'Datevalue error' | APPA-BR-209 |
| bad picture string (mask rejected) | Non-zero severity, 'Bad Pic String ' | APPA-BR-210 |
| non-numeric data | Non-zero severity, 'Nonnumeric data' | APPA-BR-211 |
| insufficient data | 'Insufficient' | APPA-BR-212 |
| invalid era | 'Invalid Era ' | APPA-BR-213 |
| unsupported range (message 2513) | 'Unsupp. Range ' | APPA-BR-214 |
| invalid month | 'Invalid month ' | APPA-BR-215 |
| year-in-era zero | 'YearInEra is 0 ' | APPA-BR-216 |
| any other outcome | 'Date is invalid' | APPA-BR-218 |

