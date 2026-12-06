# Feature specification: Validate account and birth dates

**Feature:** APPA-C09 · Account Profile and Payment Administration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (APPA-C09)

As an operator, I want the Open, Expiry, Reissue and Birth dates checked as real calendar dates, so that only valid dates are saved on the account and customer.

Checks the Open, Expiry, Reissue and Birth dates entered on an account update as real calendar dates, each given as year, month and day, and names the date in every error. It must never save a date with a missing part, a year outside 1900 to 2099, an impossible day for its month, or 29 February outside a leap year.

**Acceptance scenarios:**

1. **Given** changes made: no (screen values equal stored values), **when** the account update processes these inputs, **then** No date checks are run (APPA-C09-AC-01)
2. **Given** Open Date: 2099-12-31, **when** the account update processes these inputs, **then** Year accepted (APPA-C09-AC-02)
3. **Given** Open Date month: 07, **when** the account update processes these inputs, **then** Month accepted (APPA-C09-AC-03)
4. **Given** Open Date: 2023-08-31, **when** the account update processes these inputs, **then** Accepted (APPA-C09-AC-04)
5. **Given** Open Date: 2024-02-29, **when** the account update processes these inputs, **then** Accepted (APPA-C09-AC-05)
6. **Given** Open Date: 2024-03-15; service severity: 0000, **when** the account update processes these inputs, **then** Date accepted (APPA-C09-AC-06)
7. **Given** Open Date: 2023-04-31, **when** the account update processes these inputs, **then** Rejected by the 31-day check; the date service is not called (APPA-C09-AC-07)
8. **Given** Account details are shown and the operator changes the Open Date, leaving its year blank with month 01 and day 15, **when** the changes are submitted, **then** the date is rejected with 'Open Date : Year must be supplied.' (APPA-C09-AC-08)
9. **Given** Account details are shown and the operator enters the Expiry Date year as '20A5', **when** the changes are submitted, **then** the date is rejected with 'Expiry Date must be 4 digit number.' (APPA-C09-AC-09)
10. **Given** Account details are shown and the operator enters the Reissue Date with year 2024, month blank and day 10, **when** the changes are submitted, **then** the date is rejected with 'Reissue Date : Month must be supplied.' (APPA-C09-AC-10)
11. **Given** Account details are shown and the operator enters the Date of Birth with year 1980, month 06 and day blank, **when** the changes are submitted, **then** the date is rejected with 'Date of Birth : Day must be supplied.' (APPA-C09-AC-11)
12. **Given** Account details are shown and the operator enters the Open Date as year 2020, month 01, day 32, **when** the changes are submitted, **then** the date is rejected with 'Open Date:day must be a number between 1 and 31.' (APPA-C09-AC-12)
13. **Given** Account details are shown and the operator enters the Open Date day as 'AB', **when** the changes are submitted, **then** the date is rejected with 'Open Date:day must be a number between 1 and 31.' (APPA-C09-AC-13)
14. **Given** Account details are shown and the operator enters the Expiry Date as year 2025, month 02, day 30, **when** the changes are submitted, **then** the date is rejected with 'Expiry Date:Cannot have 30 days in this month.' (APPA-C09-AC-14)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C09-N-01**: The system shall accept the Open Date, Expiry Date, Reissue Date and Date of Birth only as real calendar dates, applying the same checks to each and naming the date in any error. (restates APPA-REQ-F-046)
- **APPA-C09-N-02**: The system shall require the year, month and day of each date, rejecting a missing part with '<field> : Year must be supplied.', '<field> : Month must be supplied.' or '<field> : Day must be supplied.' (restates APPA-REQ-F-047, APPA-REQ-F-050, APPA-REQ-F-052)
- **APPA-C09-N-03**: The system shall accept only a 4-digit year from 1900 to 2099, a month from 1 to 12 and a day from 1 to 31, rejecting others with '<field> must be 4 digit number.', '<field> : Century is not valid.', '<field>: Month must be a number between 1 and 12.' or '<field>:day must be a number between 1 and 31.' (restates APPA-REQ-F-048, APPA-REQ-F-049, APPA-REQ-F-051, APPA-REQ-F-053)
- **APPA-C09-N-04**: The system shall reject a day that does not exist in its month: 31 in a month without 31 days ('<field>:Cannot have 31 days in this month.'), 30 February ('<field>:Cannot have 30 days in this month.') and 29 February outside a leap year ('<field>:Not a leap year.Cannot have 29 days in this month.'), where a year ending 00 is a leap year only if divisible by 400 and any other year if divisible by 4. (restates APPA-REQ-F-054, APPA-REQ-F-055, APPA-REQ-F-056)
- **APPA-C09-N-05**: The system shall confirm a date that has passed every other check as a valid calendar date in the form YYYYMMDD, rejecting it with '<field> validation error Sev code: <severity> Message code: <message number>' when the confirmation fails, and not attempt the confirmation when an earlier check has failed. (restates APPA-REQ-F-057)

## Requirements

### Functional requirements

- **APPA-REQ-F-046** (business rule): The system shall accept the Open Date, Expiry Date, Reissue Date and Date of Birth only as real calendar dates, applying the same checks to each and naming the date in any error. *As built today:* When a user has changed account or customer details on the account update screen, the system shall check the Open Date, Expiry Date, Reissue Date and Date of Birth, each entered as year, month and day, with the same date checks, naming the field in any message. Rules: APPA-BR-074.
- **APPA-REQ-F-047** (business rule): The system shall require the year, month and day of each date, rejecting a missing part with '<field> : Year must be supplied.', '<field> : Month must be supplied.' or '<field> : Day must be supplied.' *As built today:* If the year of a date is left blank, then the system shall reject the date with '<field> : Year must be supplied.' Rules: APPA-BR-075.
- **APPA-REQ-F-048** (business rule): The system shall accept only a 4-digit year from 1900 to 2099, a month from 1 to 12 and a day from 1 to 31, rejecting others with '<field> must be 4 digit number.', '<field> : Century is not valid.', '<field>: Month must be a number between 1 and 12.' or '<field>:day must be a number between 1 and 31.' *As built today:* If the year of a date is not a 4-digit number, then the system shall reject the date with '<field> must be 4 digit number.' Rules: APPA-BR-076.
- **APPA-REQ-F-049** (business rule): The system shall accept only a 4-digit year from 1900 to 2099, a month from 1 to 12 and a day from 1 to 31, rejecting others with '<field> must be 4 digit number.', '<field> : Century is not valid.', '<field>: Month must be a number between 1 and 12.' or '<field>:day must be a number between 1 and 31.' *As built today:* If the year of a date does not begin with 19 or 20, then the system shall reject the date with '<field> : Century is not valid.', so that only years 1900 to 2099 are accepted. Rules: APPA-BR-077.
- **APPA-REQ-F-050** (business rule): The system shall require the year, month and day of each date, rejecting a missing part with '<field> : Year must be supplied.', '<field> : Month must be supplied.' or '<field> : Day must be supplied.' *As built today:* If the month of a date is left blank, then the system shall reject the date with '<field> : Month must be supplied.' Rules: APPA-BR-078.
- **APPA-REQ-F-051** (business rule): The system shall accept only a 4-digit year from 1900 to 2099, a month from 1 to 12 and a day from 1 to 31, rejecting others with '<field> must be 4 digit number.', '<field> : Century is not valid.', '<field>: Month must be a number between 1 and 12.' or '<field>:day must be a number between 1 and 31.' *As built today:* If the month of a date is not a number from 1 to 12, then the system shall reject the date with '<field>: Month must be a number between 1 and 12.' Rules: APPA-BR-079.
- **APPA-REQ-F-052** (business rule): The system shall require the year, month and day of each date, rejecting a missing part with '<field> : Year must be supplied.', '<field> : Month must be supplied.' or '<field> : Day must be supplied.' *As built today:* If the day of a date is left blank, then the system shall reject the date with '<field> : Day must be supplied.' Rules: APPA-BR-080.
- **APPA-REQ-F-053** (business rule): The system shall accept only a 4-digit year from 1900 to 2099, a month from 1 to 12 and a day from 1 to 31, rejecting others with '<field> must be 4 digit number.', '<field> : Century is not valid.', '<field>: Month must be a number between 1 and 12.' or '<field>:day must be a number between 1 and 31.' *As built today:* If the day of a date is not a number from 1 to 31, then the system shall reject the date with '<field>:day must be a number between 1 and 31.' Rules: APPA-BR-081.
- **APPA-REQ-F-054** (business rule): The system shall reject a day that does not exist in its month: 31 in a month without 31 days ('<field>:Cannot have 31 days in this month.'), 30 February ('<field>:Cannot have 30 days in this month.') and 29 February outside a leap year ('<field>:Not a leap year.Cannot have 29 days in this month.'), where a year ending 00 is a leap year only if divisible by 400 and any other year if divisible by 4. *As built today:* If the day is 31 and the month is not January, March, May, July, August, October or December, then the system shall reject the date with '<field>:Cannot have 31 days in this month.' Rules: APPA-BR-082.
- **APPA-REQ-F-055** (business rule): The system shall reject a day that does not exist in its month: 31 in a month without 31 days ('<field>:Cannot have 31 days in this month.'), 30 February ('<field>:Cannot have 30 days in this month.') and 29 February outside a leap year ('<field>:Not a leap year.Cannot have 29 days in this month.'), where a year ending 00 is a leap year only if divisible by 400 and any other year if divisible by 4. *As built today:* If the month is February and the day is 30, then the system shall reject the date with '<field>:Cannot have 30 days in this month.' Rules: APPA-BR-083.
- **APPA-REQ-F-056** (business rule): The system shall reject a day that does not exist in its month: 31 in a month without 31 days ('<field>:Cannot have 31 days in this month.'), 30 February ('<field>:Cannot have 30 days in this month.') and 29 February outside a leap year ('<field>:Not a leap year.Cannot have 29 days in this month.'), where a year ending 00 is a leap year only if divisible by 400 and any other year if divisible by 4. *As built today:* When the date is 29 February, the system shall accept it only in a leap year (a year ending 00 must divide by 400, any other year by 4) and otherwise reject it with '<field>:Not a leap year.Cannot have 29 days in this month.' Rules: APPA-BR-084.
- **APPA-REQ-F-057** (business rule): The system shall confirm a date that has passed every other check as a valid calendar date in the form YYYYMMDD, rejecting it with '<field> validation error Sev code: <severity> Message code: <message number>' when the confirmation fails, and not attempt the confirmation when an earlier check has failed. *As built today:* When the year, month and day of a date have all passed the earlier checks, the system shall confirm the date with the calendar date service (format 'YYYYMMDD') and, if it returns a non-zero severity, reject the input with '<field> validation error Sev code: <severity> Message code: <message number>', not calling the service when any earlier check failed. Rules: APPA-BR-085.

### Business rules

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

### Key entities

- CSMSG02Y (file record)
- CVACT01Y (file record)
- CVACT03Y (file record)
- CVCUS01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSLKPCDY (working storage)
- CSMSG01Y (working storage)
- CSSETATY (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CSUTLDPY (working storage)
- CSUTLDWY (working storage)
- CVCRD01Y (working storage)

### Needs clarification

- SME-066: When the date-checking service reports a problem with a date, the legacy system still marks the date as valid, so later checks such as 'date of birth cannot be in the future' still run. Should a date the service rejects be treated as invalid, or is accepting it intended? (Business analyst, account servicing) On APPA-BR-083, APPA-BR-084, APPA-BR-085, APPA-BR-077, APPA-BR-079, APPA-BR-081, APPA-BR-082.
- DEF-034: Is this intended? When the calendar date service rejects a date, the code jumps to the exit of that check, which is followed by the statement that marks the date valid, so the date's error flags are reset to valid although the input error and message stand; the field is not flagged and, for Date of Birth, the future-date check still runs. (Subject-matter expert) On APPA-BR-074, APPA-BR-083, APPA-BR-084, APPA-BR-085, APPA-BR-075, APPA-BR-076, APPA-BR-077, APPA-BR-078, APPA-BR-079, APPA-BR-080, APPA-BR-081, APPA-BR-082.

### Decision table gaps

None.
