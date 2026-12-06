# Requirements: Validate account and birth dates (APPA-C09)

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
