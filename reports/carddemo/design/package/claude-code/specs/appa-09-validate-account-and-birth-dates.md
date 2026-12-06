# Validate account and birth dates (APPA-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk medium

## Introduction

Checks the Open, Expiry, Reissue and Birth dates entered on an account update as real calendar dates, each given as year, month and day, and names the date in every error. It must never save a date with a missing part, a year outside 1900 to 2099, an impossible day for its month, or 29 February outside a leap year.

**User story:** As an operator, I want the Open, Expiry, Reissue and Birth dates checked as real calendar dates, so that only valid dates are saved on the account and customer.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C09-N-01**: The system shall accept the Open Date, Expiry Date, Reissue Date and Date of Birth only as real calendar dates, applying the same checks to each and naming the date in any error. (restates APPA-REQ-F-046)
- **APPA-C09-N-02**: The system shall require the year, month and day of each date, rejecting a missing part with '<field> : Year must be supplied.', '<field> : Month must be supplied.' or '<field> : Day must be supplied.' (restates APPA-REQ-F-047, APPA-REQ-F-050, APPA-REQ-F-052)
- **APPA-C09-N-03**: The system shall accept only a 4-digit year from 1900 to 2099, a month from 1 to 12 and a day from 1 to 31, rejecting others with '<field> must be 4 digit number.', '<field> : Century is not valid.', '<field>: Month must be a number between 1 and 12.' or '<field>:day must be a number between 1 and 31.' (restates APPA-REQ-F-048, APPA-REQ-F-049, APPA-REQ-F-051, APPA-REQ-F-053)
- **APPA-C09-N-04**: The system shall reject a day that does not exist in its month: 31 in a month without 31 days ('<field>:Cannot have 31 days in this month.'), 30 February ('<field>:Cannot have 30 days in this month.') and 29 February outside a leap year ('<field>:Not a leap year.Cannot have 29 days in this month.'), where a year ending 00 is a leap year only if divisible by 400 and any other year if divisible by 4. (restates APPA-REQ-F-054, APPA-REQ-F-055, APPA-REQ-F-056)
- **APPA-C09-N-05**: The system shall confirm a date that has passed every other check as a valid calendar date in the form YYYYMMDD, rejecting it with '<field> validation error Sev code: <severity> Message code: <message number>' when the confirmation fails, and not attempt the confirmation when an earlier check has failed. (restates APPA-REQ-F-057)

## Requirements

### Requirement 1: APPA-REQ-F-046 (business rule)

**Business need (APPA-C09-N-01):** The system shall accept the Open Date, Expiry Date, Reissue Date and Date of Birth only as real calendar dates, applying the same checks to each and naming the date in any error.

**As built today:** When a user has changed account or customer details on the account update screen, the system shall check the Open Date, Expiry Date, Reissue Date and Date of Birth, each entered as year, month and day, with the same date checks, naming the field in any message.

#### Acceptance criteria

1. When a user has changed account or customer details on the account update screen, the system shall check the Open Date, Expiry Date, Reissue Date and Date of Birth, each entered as year, month and day, with the same date checks, naming the field in any message. (rules APPA-BR-074)
2. GIVEN changes made: no (screen values equal stored values) WHEN the account update processes these inputs THEN No date checks are run (APPA-C09-AC-01; APPA-BR-074)

### Requirement 2: APPA-REQ-F-047 (business rule)

**Business need (APPA-C09-N-02):** The system shall require the year, month and day of each date, rejecting a missing part with '<field> : Year must be supplied.', '<field> : Month must be supplied.' or '<field> : Day must be supplied.'

**As built today:** If the year of a date is left blank, then the system shall reject the date with '<field> : Year must be supplied.'

#### Acceptance criteria

1. If the year of a date is left blank, then the system shall reject the date with '<field> : Year must be supplied.' (rules APPA-BR-075)
2. GIVEN Account details are shown and the operator changes the Open Date, leaving its year blank with month 01 and day 15 WHEN the changes are submitted THEN the date is rejected with 'Open Date : Year must be supplied.' (APPA-C09-AC-08; APPA-BR-075)

### Requirement 3: APPA-REQ-F-048 (business rule)

**Business need (APPA-C09-N-03):** The system shall accept only a 4-digit year from 1900 to 2099, a month from 1 to 12 and a day from 1 to 31, rejecting others with '<field> must be 4 digit number.', '<field> : Century is not valid.', '<field>: Month must be a number between 1 and 12.' or '<field>:day must be a number between 1 and 31.'

**As built today:** If the year of a date is not a 4-digit number, then the system shall reject the date with '<field> must be 4 digit number.'

#### Acceptance criteria

1. If the year of a date is not a 4-digit number, then the system shall reject the date with '<field> must be 4 digit number.' (rules APPA-BR-076)
2. GIVEN Account details are shown and the operator enters the Expiry Date year as '20A5' WHEN the changes are submitted THEN the date is rejected with 'Expiry Date must be 4 digit number.' (APPA-C09-AC-09; APPA-BR-076)

### Requirement 4: APPA-REQ-F-049 (business rule)

**Business need (APPA-C09-N-03):** The system shall accept only a 4-digit year from 1900 to 2099, a month from 1 to 12 and a day from 1 to 31, rejecting others with '<field> must be 4 digit number.', '<field> : Century is not valid.', '<field>: Month must be a number between 1 and 12.' or '<field>:day must be a number between 1 and 31.'

**As built today:** If the year of a date does not begin with 19 or 20, then the system shall reject the date with '<field> : Century is not valid.', so that only years 1900 to 2099 are accepted.

#### Acceptance criteria

1. If the year of a date does not begin with 19 or 20, then the system shall reject the date with '<field> : Century is not valid.', so that only years 1900 to 2099 are accepted. (rules APPA-BR-077)
2. GIVEN Open Date: 2099-12-31 WHEN the account update processes these inputs THEN Year accepted (APPA-C09-AC-02; APPA-BR-077)

### Requirement 5: APPA-REQ-F-050 (business rule)

**Business need (APPA-C09-N-02):** The system shall require the year, month and day of each date, rejecting a missing part with '<field> : Year must be supplied.', '<field> : Month must be supplied.' or '<field> : Day must be supplied.'

**As built today:** If the month of a date is left blank, then the system shall reject the date with '<field> : Month must be supplied.'

#### Acceptance criteria

1. If the month of a date is left blank, then the system shall reject the date with '<field> : Month must be supplied.' (rules APPA-BR-078)
2. GIVEN Account details are shown and the operator enters the Reissue Date with year 2024, month blank and day 10 WHEN the changes are submitted THEN the date is rejected with 'Reissue Date : Month must be supplied.' (APPA-C09-AC-10; APPA-BR-078)

### Requirement 6: APPA-REQ-F-051 (business rule)

**Business need (APPA-C09-N-03):** The system shall accept only a 4-digit year from 1900 to 2099, a month from 1 to 12 and a day from 1 to 31, rejecting others with '<field> must be 4 digit number.', '<field> : Century is not valid.', '<field>: Month must be a number between 1 and 12.' or '<field>:day must be a number between 1 and 31.'

**As built today:** If the month of a date is not a number from 1 to 12, then the system shall reject the date with '<field>: Month must be a number between 1 and 12.'

#### Acceptance criteria

1. If the month of a date is not a number from 1 to 12, then the system shall reject the date with '<field>: Month must be a number between 1 and 12.' (rules APPA-BR-079)
2. GIVEN Open Date month: 07 WHEN the account update processes these inputs THEN Month accepted (APPA-C09-AC-03; APPA-BR-079)

### Requirement 7: APPA-REQ-F-052 (business rule)

**Business need (APPA-C09-N-02):** The system shall require the year, month and day of each date, rejecting a missing part with '<field> : Year must be supplied.', '<field> : Month must be supplied.' or '<field> : Day must be supplied.'

**As built today:** If the day of a date is left blank, then the system shall reject the date with '<field> : Day must be supplied.'

#### Acceptance criteria

1. If the day of a date is left blank, then the system shall reject the date with '<field> : Day must be supplied.' (rules APPA-BR-080)
2. GIVEN Account details are shown and the operator enters the Date of Birth with year 1980, month 06 and day blank WHEN the changes are submitted THEN the date is rejected with 'Date of Birth : Day must be supplied.' (APPA-C09-AC-11; APPA-BR-080)

### Requirement 8: APPA-REQ-F-053 (business rule)

**Business need (APPA-C09-N-03):** The system shall accept only a 4-digit year from 1900 to 2099, a month from 1 to 12 and a day from 1 to 31, rejecting others with '<field> must be 4 digit number.', '<field> : Century is not valid.', '<field>: Month must be a number between 1 and 12.' or '<field>:day must be a number between 1 and 31.'

**As built today:** If the day of a date is not a number from 1 to 31, then the system shall reject the date with '<field>:day must be a number between 1 and 31.'

#### Acceptance criteria

1. If the day of a date is not a number from 1 to 31, then the system shall reject the date with '<field>:day must be a number between 1 and 31.' (rules APPA-BR-081)
2. GIVEN Account details are shown and the operator enters the Open Date as year 2020, month 01, day 32 WHEN the changes are submitted THEN the date is rejected with 'Open Date:day must be a number between 1 and 31.' (APPA-C09-AC-12; APPA-BR-081)
3. GIVEN Account details are shown and the operator enters the Open Date day as 'AB' WHEN the changes are submitted THEN the date is rejected with 'Open Date:day must be a number between 1 and 31.' (APPA-C09-AC-13; APPA-BR-081)

### Requirement 9: APPA-REQ-F-054 (business rule)

**Business need (APPA-C09-N-04):** The system shall reject a day that does not exist in its month: 31 in a month without 31 days ('<field>:Cannot have 31 days in this month.'), 30 February ('<field>:Cannot have 30 days in this month.') and 29 February outside a leap year ('<field>:Not a leap year.Cannot have 29 days in this month.'), where a year ending 00 is a leap year only if divisible by 400 and any other year if divisible by 4.

**As built today:** If the day is 31 and the month is not January, March, May, July, August, October or December, then the system shall reject the date with '<field>:Cannot have 31 days in this month.'

#### Acceptance criteria

1. If the day is 31 and the month is not January, March, May, July, August, October or December, then the system shall reject the date with '<field>:Cannot have 31 days in this month.' (rules APPA-BR-082)
2. GIVEN Open Date: 2023-08-31 WHEN the account update processes these inputs THEN Accepted (APPA-C09-AC-04; APPA-BR-082)

### Requirement 10: APPA-REQ-F-055 (business rule)

**Business need (APPA-C09-N-04):** The system shall reject a day that does not exist in its month: 31 in a month without 31 days ('<field>:Cannot have 31 days in this month.'), 30 February ('<field>:Cannot have 30 days in this month.') and 29 February outside a leap year ('<field>:Not a leap year.Cannot have 29 days in this month.'), where a year ending 00 is a leap year only if divisible by 400 and any other year if divisible by 4.

**As built today:** If the month is February and the day is 30, then the system shall reject the date with '<field>:Cannot have 30 days in this month.'

#### Acceptance criteria

1. If the month is February and the day is 30, then the system shall reject the date with '<field>:Cannot have 30 days in this month.' (rules APPA-BR-083)
2. GIVEN Account details are shown and the operator enters the Expiry Date as year 2025, month 02, day 30 WHEN the changes are submitted THEN the date is rejected with 'Expiry Date:Cannot have 30 days in this month.' (APPA-C09-AC-14; APPA-BR-083)

### Requirement 11: APPA-REQ-F-056 (business rule)

**Business need (APPA-C09-N-04):** The system shall reject a day that does not exist in its month: 31 in a month without 31 days ('<field>:Cannot have 31 days in this month.'), 30 February ('<field>:Cannot have 30 days in this month.') and 29 February outside a leap year ('<field>:Not a leap year.Cannot have 29 days in this month.'), where a year ending 00 is a leap year only if divisible by 400 and any other year if divisible by 4.

**As built today:** When the date is 29 February, the system shall accept it only in a leap year (a year ending 00 must divide by 400, any other year by 4) and otherwise reject it with '<field>:Not a leap year.Cannot have 29 days in this month.'

#### Acceptance criteria

1. When the date is 29 February, the system shall accept it only in a leap year (a year ending 00 must divide by 400, any other year by 4) and otherwise reject it with '<field>:Not a leap year.Cannot have 29 days in this month.' (rules APPA-BR-084)
2. GIVEN Open Date: 2024-02-29 WHEN the account update processes these inputs THEN Accepted (APPA-C09-AC-05; APPA-BR-084)

### Requirement 12: APPA-REQ-F-057 (business rule)

**Business need (APPA-C09-N-05):** The system shall confirm a date that has passed every other check as a valid calendar date in the form YYYYMMDD, rejecting it with '<field> validation error Sev code: <severity> Message code: <message number>' when the confirmation fails, and not attempt the confirmation when an earlier check has failed.

**As built today:** When the year, month and day of a date have all passed the earlier checks, the system shall confirm the date with the calendar date service (format 'YYYYMMDD') and, if it returns a non-zero severity, reject the input with '<field> validation error Sev code: <severity> Message code: <message number>', not calling the service when any earlier check failed.

#### Acceptance criteria

1. When the year, month and day of a date have all passed the earlier checks, the system shall confirm the date with the calendar date service (format 'YYYYMMDD') and, if it returns a non-zero severity, reject the input with '<field> validation error Sev code: <severity> Message code: <message number>', not calling the service when any earlier check failed. (rules APPA-BR-085)
2. GIVEN Open Date: 2024-03-15; service severity: 0000 WHEN the account update processes these inputs THEN Date accepted (APPA-C09-AC-06; APPA-BR-085)
3. GIVEN Open Date: 2023-04-31 WHEN the account update processes these inputs THEN Rejected by the 31-day check; the date service is not called (APPA-C09-AC-07; APPA-BR-085)

## Screens and components

### Update account (S-ACCOUNT-UPDATE)

Change an account and its customer in one form: fetch, edit, review the changes (every check runs and each failing field shows its own message), then confirm to save. Replaces the Enter / F5 / F12 state cycle with Review, Save and Discard buttons.

Prototype: `ui-reference/index.html#/S-ACCOUNT-UPDATE`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Open Date | date | Open Date as one date (picker or typed YYYY-MM-DD) | 'Open Date : Year must be supplied.', 'Open Date must be 4 digit number.', 'Open Date : Century is not valid.' (years 1900-2099), 'Open Date : Month must be supplied.', 'Open Date: Month must be a number between 1 and 12.', 'Open Date : Day must be supplied.', 'Open Date:day must be a number between 1 and 31.', 'Open Date:Cannot have 31 days in this month.', 'Open Date:Cannot have 30 days in this month.', 'Open Date:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused |  | APPA-REQ-F-046, APPA-REQ-F-047, APPA-REQ-F-048, APPA-REQ-F-049, APPA-REQ-F-050, APPA-REQ-F-051, APPA-REQ-F-052, APPA-REQ-F-053, APPA-REQ-F-054, APPA-REQ-F-055, APPA-REQ-F-056, APPA-REQ-F-057 |
| Expiry Date | date | Expiry Date as one date (picker or typed YYYY-MM-DD) | 'Expiry Date : Year must be supplied.', 'Expiry Date must be 4 digit number.', 'Expiry Date : Century is not valid.' (years 1900-2099), 'Expiry Date : Month must be supplied.', 'Expiry Date: Month must be a number between 1 and 12.', 'Expiry Date : Day must be supplied.', 'Expiry Date:day must be a number between 1 and 31.', 'Expiry Date:Cannot have 31 days in this month.', 'Expiry Date:Cannot have 30 days in this month.', 'Expiry Date:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused |  |  |
| Reissue Date | date | Reissue Date as one date (picker or typed YYYY-MM-DD) | 'Reissue Date : Year must be supplied.', 'Reissue Date must be 4 digit number.', 'Reissue Date : Century is not valid.' (years 1900-2099), 'Reissue Date : Month must be supplied.', 'Reissue Date: Month must be a number between 1 and 12.', 'Reissue Date : Day must be supplied.', 'Reissue Date:day must be a number between 1 and 31.', 'Reissue Date:Cannot have 31 days in this month.', 'Reissue Date:Cannot have 30 days in this month.', 'Reissue Date:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused |  |  |
| Date of Birth | date | Date of Birth as one date (picker or typed YYYY-MM-DD) | 'Date of Birth : Year must be supplied.', 'Date of Birth must be 4 digit number.', 'Date of Birth : Century is not valid.' (years 1900-2099), 'Date of Birth : Month must be supplied.', 'Date of Birth: Month must be a number between 1 and 12.', 'Date of Birth : Day must be supplied.', 'Date of Birth:day must be a number between 1 and 31.', 'Date of Birth:Cannot have 31 days in this month.', 'Date of Birth:Cannot have 30 days in this month.', 'Date of Birth:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused; today or later: 'Date of Birth:cannot be in the future ' |  |  |

Also in its journeys, with nothing of this capability: Account (S-ACCOUNT-VIEW).

## Data models

#### CSMSG02Y

File record of COACTUPC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters | string | VARCHAR(4) |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters | string | VARCHAR(8) |  |
| ABEND-REASON |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| ABEND-MSG |  | X(72) | text, 72 characters | string | VARCHAR(72) |  |

#### CVACT01Y

File record of COACTUPC. Source: `app/cpy/CVACT01Y.cpy`.

Record `ACCOUNT-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| ACCT-ACTIVE-STATUS |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| ACCT-CURR-BAL |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CASH-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-OPEN-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-EXPIRAION-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-REISSUE-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-CURR-CYC-CREDIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CURR-CYC-DEBIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-ADDR-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-GROUP-ID |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| FILLER |  | X(178) | text, 178 characters | string | VARCHAR(178) |  |

#### CVACT03Y

File record of COACTUPC. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVCUS01Y

File record of COACTUPC. Source: `app/cpy/CVCUS01Y.cpy`.

Record `CUSTOMER-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| CUST-FIRST-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-MIDDLE-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-LAST-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-ADDR-LINE-1 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-LINE-2 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-LINE-3 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-STATE-CD |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| CUST-ADDR-COUNTRY-CD |  | X(03) | text, 3 characters | string | VARCHAR(3) |  |
| CUST-ADDR-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-PHONE-NUM-1 |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| CUST-PHONE-NUM-2 |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| CUST-SSN |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| CUST-GOVT-ISSUED-ID |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |
| CUST-DOB-YYYY-MM-DD |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-EFT-ACCOUNT-ID |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-PRI-CARD-HOLDER-IND |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| CUST-FICO-CREDIT-SCORE |  | 9(03) | unsigned integer, 3 digits (zoned decimal) | int | INTEGER |  |
| FILLER |  | X(168) | text, 168 characters | string | VARCHAR(168) |  |

- COCOM01Y (working storage of COACTUPC): see data-contracts.md.
- COTTL01Y (working storage of COACTUPC): see data-contracts.md.
- CSDAT01Y (working storage of COACTUPC): see data-contracts.md.
- CSLKPCDY (working storage of COACTUPC): see data-contracts.md.
- CSMSG01Y (working storage of COACTUPC): see data-contracts.md.
- CSSETATY (working storage of COACTUPC): see data-contracts.md.
- CSSTRPFY (working storage of COACTUPC): see data-contracts.md.
- CSUSR01Y (working storage of COACTUPC): see data-contracts.md.
- CSUTLDPY (working storage of COACTUPC): see data-contracts.md.
- CSUTLDWY (working storage of COACTUPC): see data-contracts.md.
- CVCRD01Y (working storage of COACTUPC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-074 | Validate the four account dates | business rule | WHEN a user has changed account or customer details on the account update screen, THE account update SHALL check the Open Date, Expiry Date, Reissue Date and Date of Birth, each entered as year, month and day, with the same date checks below, naming the field in any message. | high | app/cpy/CSUTLDPY.cpy:18-87, app/cpy/CSUTLDPY.cpy:91-147, app/cpy/CSUTLDPY.cpy:150-207, app/cpy/CSUTLDPY.cpy:209-282 |
| APPA-BR-075 | Reject missing date year | business rule | WHEN the year of a date is left blank, THE account update SHALL reject the date with '<field> : Year must be supplied.' | high | app/cpy/CSUTLDPY.cpy:18-87, app/cpy/CSUTLDPY.cpy:91-147, app/cpy/CSUTLDPY.cpy:150-207, app/cpy/CSUTLDPY.cpy:209-282 |
| APPA-BR-076 | Reject non-numeric date year | business rule | WHEN the year of a date is not a 4-digit number, THE account update SHALL reject the date with '<field> must be 4 digit number.' | high | app/cpy/CSUTLDPY.cpy:18-87, app/cpy/CSUTLDPY.cpy:91-147, app/cpy/CSUTLDPY.cpy:150-207, app/cpy/CSUTLDPY.cpy:209-282 |
| APPA-BR-077 | Restrict date century to 19 or 20 | business rule | WHEN the year of a date does not begin with 19 or 20, THE account update SHALL reject the date with '<field> : Century is not valid.', so only years 1900 to 2099 are accepted. | high | app/cpy/CSUTLDPY.cpy:18-87, app/cpy/CSUTLDPY.cpy:91-147, app/cpy/CSUTLDPY.cpy:150-207, app/cpy/CSUTLDPY.cpy:209-282 |
| APPA-BR-078 | Reject missing date month | business rule | WHEN the month of a date is left blank, THE account update SHALL reject the date with '<field> : Month must be supplied.' | high | app/cpy/CSUTLDPY.cpy:18-87, app/cpy/CSUTLDPY.cpy:91-147, app/cpy/CSUTLDPY.cpy:150-207, app/cpy/CSUTLDPY.cpy:209-282 |
| APPA-BR-079 | Reject month outside 1 to 12 | business rule | WHEN the month of a date is not a number from 1 to 12, THE account update SHALL reject the date with '<field>: Month must be a number between 1 and 12.' | high | app/cpy/CSUTLDPY.cpy:18-87, app/cpy/CSUTLDPY.cpy:91-147, app/cpy/CSUTLDPY.cpy:150-207, app/cpy/CSUTLDPY.cpy:209-282 |
| APPA-BR-080 | Reject missing day of date | business rule | WHEN the day of a date is left blank, THE account update SHALL reject the date with '<field> : Day must be supplied.' | high | app/cpy/CSUTLDPY.cpy:18-87, app/cpy/CSUTLDPY.cpy:91-147, app/cpy/CSUTLDPY.cpy:150-207, app/cpy/CSUTLDPY.cpy:209-282 |
| APPA-BR-081 | Reject non-numeric day of date | business rule | WHEN the day of a date is not a number from 1 to 31, THE account update SHALL reject the date with '<field>:day must be a number between 1 and 31.' | high | app/cpy/CSUTLDPY.cpy:18-87, app/cpy/CSUTLDPY.cpy:91-147, app/cpy/CSUTLDPY.cpy:150-207, app/cpy/CSUTLDPY.cpy:209-282 |
| APPA-BR-082 | Reject day 31 in short month | business rule | WHEN the day is 31 and the month is not January, March, May, July, August, October or December, THE account update SHALL reject the date with '<field>:Cannot have 31 days in this month.' | high | app/cpy/CSUTLDPY.cpy:18-87, app/cpy/CSUTLDPY.cpy:91-147, app/cpy/CSUTLDPY.cpy:150-207, app/cpy/CSUTLDPY.cpy:209-282 |
| APPA-BR-083 | Reject February 30th | business rule | WHEN the month is February and the day is 30, THE account update SHALL reject the date with '<field>:Cannot have 30 days in this month.' | high | app/cpy/CSUTLDPY.cpy:18-87, app/cpy/CSUTLDPY.cpy:91-147, app/cpy/CSUTLDPY.cpy:150-207, app/cpy/CSUTLDPY.cpy:209-282 |
| APPA-BR-084 | Reject February 29th outside leap years | business rule | WHEN the date is 29 February, THE account update SHALL accept it only in a leap year (a year ending 00 must divide by 400, any other year by 4) and otherwise reject it with '<field>:Not a leap year.Cannot have 29 days in this month.' | high | app/cpy/CSUTLDPY.cpy:18-87, app/cpy/CSUTLDPY.cpy:91-147, app/cpy/CSUTLDPY.cpy:150-207, app/cpy/CSUTLDPY.cpy:209-282 |
| APPA-BR-085 | Confirm date with external date service | business rule | WHEN the year, month and day of a date have all passed the checks above, THE account update SHALL confirm the date with the calendar date service (CSUTLDTC, format 'YYYYMMDD') and, when it returns a non-zero severity, reject the input with '<field> validation error Sev code: <severity> Message code: <message number>'; if any earlier check failed the service is not called. | high | app/cpy/CSUTLDPY.cpy:18-87, app/cpy/CSUTLDPY.cpy:91-147, app/cpy/CSUTLDPY.cpy:150-207, app/cpy/CSUTLDPY.cpy:209-282 |

### Worked examples

- APPA-BR-074: changes made = no (screen values equal stored values) → No date checks are run
- APPA-BR-077: Open Date = 2099-12-31 → Year accepted
- APPA-BR-079: Open Date month = 07 → Month accepted
- APPA-BR-082: Open Date = 2023-08-31 → Accepted
- APPA-BR-084: Open Date = 2024-02-29 → Accepted
- APPA-BR-085: Open Date = 2024-03-15; service severity = 0000 → Date accepted
- APPA-BR-085: Open Date = 2023-04-31 → Rejected by the 31-day check; the date service is not called

## Decision tables

#### Date checks

| Year | Month | Day | Result | Rule |
|---|---|---|---|---|
| blank | any | any | Reject: '<field> : Year must be supplied.' | APPA-BR-075 |
| not a 4-digit number | any | any | Reject: '<field> must be 4 digit number.' | APPA-BR-076 |
| does not begin with 19 or 20 | any | any | Reject: '<field> : Century is not valid.' | APPA-BR-077 |
| any | blank | any | Reject: '<field> : Month must be supplied.' | APPA-BR-078 |
| any | not a number from 1 to 12 | any | Reject: '<field>: Month must be a number between 1 and 12.' | APPA-BR-079 |
| any | any | blank | Reject: '<field> : Day must be supplied.' | APPA-BR-080 |
| any | any | not a number from 1 to 31 | Reject: '<field>:day must be a number between 1 and 31.' | APPA-BR-081 |
| any | not January, March, May, July, August, October or December | 31 | Reject: '<field>:Cannot have 31 days in this month.' | APPA-BR-082 |
| any | February | 30 | Reject: '<field>:Cannot have 30 days in this month.' | APPA-BR-083 |
| not a leap year | February | 29 | Reject: '<field>:Not a leap year.Cannot have 29 days in this month.' | APPA-BR-084 |
| leap year | February | 29 | Accept (go on to the calendar date service) | APPA-BR-084 |
| passed all checks | passed all checks | passed all checks | Confirm with the calendar date service; reject on non-zero severity | APPA-BR-085 |


## Design notes

None.

## Open questions

- SME-066: When the date-checking service reports a problem with a date, the legacy system still marks the date as valid, so later checks such as 'date of birth cannot be in the future' still run. Should a date the service rejects be treated as invalid, or is accepting it intended? (Business analyst, account servicing) On APPA-BR-083, APPA-BR-084, APPA-BR-085, APPA-BR-077, APPA-BR-079, APPA-BR-081, APPA-BR-082.
- DEF-034: Is this intended? When the calendar date service rejects a date, the code jumps to the exit of that check, which is followed by the statement that marks the date valid, so the date's error flags are reset to valid although the input error and message stand; the field is not flagged and, for Date of Birth, the future-date check still runs. (Subject-matter expert) On APPA-BR-074, APPA-BR-083, APPA-BR-084, APPA-BR-085, APPA-BR-075, APPA-BR-076, APPA-BR-077, APPA-BR-078, APPA-BR-079, APPA-BR-080, APPA-BR-081, APPA-BR-082.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (14 in all).
