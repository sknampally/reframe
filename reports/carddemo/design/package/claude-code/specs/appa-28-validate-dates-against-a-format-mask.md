# Validate dates against a format mask (APPA-C28)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk low

## Introduction

A shared date check used by the transaction add, transaction report and account update screens: it tests an entered date against the expected format and the real calendar and says why a date is rejected. It must never accept a date that does not exist in the calendar or does not match the format, apart from the agreed exception for dates outside the supported range on transaction add and transaction report.

**User story:** As a user of the transaction add, transaction report and account update screens, I want entered dates checked against the expected format and calendar, so that invalid dates are rejected with an explanation.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C28-N-01**: The system shall check an entered 10-character date against the format the screen expects and against the calendar, and return a result giving the severity, the message number, the result text, the date tested and the format used. (restates APPA-REQ-F-163, APPA-REQ-F-164)
- **APPA-C28-N-02**: The system shall report a real calendar date that matches the format as valid, with severity '0000' and the text 'Date is valid'. (restates APPA-REQ-F-165)
- **APPA-C28-N-03**: The system shall report why a date is rejected with a non-zero severity and a reason: 'Datevalue error' (message number 2508) for a day or value that cannot exist, 'Bad Pic String ' for a format that cannot be used, 'Nonnumeric data' for letters where digits are expected, 'Insufficient', 'Invalid Era ', 'Unsupp. Range ' (message number 2513), 'Invalid month ' or 'YearInEra is 0 ' for those conditions, and 'Date is invalid' for any other failure. (restates APPA-REQ-F-166, APPA-REQ-F-167, APPA-REQ-F-168, APPA-REQ-F-169, APPA-REQ-F-170)
- **APPA-C28-N-04**: The system shall reject a date that fails the check on the transaction add, transaction report and account update screens with an error such as 'Orig Date - Not a valid date...', except that transaction add and transaction report accept a date reported only as outside the supported range (message number 2513). (restates APPA-REQ-F-171)

## Requirements

### Requirement 1: APPA-REQ-F-163 (legacy interaction)

**Business need (APPA-C28-N-01):** The system shall check an entered 10-character date against the format the screen expects and against the calendar, and return a result giving the severity, the message number, the result text, the date tested and the format used.

**As built today:** When a screen asks for a date to be validated, the system shall clear its message, check the 10-character date against the format mask the caller supplies using the system date service (CEEDAYS), and return an 80-character message holding the severity, 'Mesg Code:' with the message number, the result text, 'TstDate:' with the date tested, and 'Mask used:' with the mask.

#### Acceptance criteria

1. When a screen asks for a date to be validated, the system shall clear its message, check the 10-character date against the format mask the caller supplies using the system date service (CEEDAYS), and return an 80-character message holding the severity, 'Mesg Code:' with the message number, the result text, 'TstDate:' with the date tested, and 'Mask used:' with the mask. (rules APPA-BR-205, APPA-BR-206)
2. GIVEN A screen supplies the 10-character date '2024-02-29' and the format mask 'YYYY-MM-DD', and the result message still holds text from an earlier check WHEN the date is validated THEN the earlier text is cleared and an 80-character message is returned holding the severity '0000', 'Mesg Code:' with the message number, the result text 'Date is valid', 'TstDate:' with '2024-02-29' and 'Mask used:' with 'YYYY-MM-DD' (APPA-C28-AC-08; APPA-BR-205, APPA-BR-206)

### Requirement 2: APPA-REQ-F-164 (design note)

**Business need (APPA-C28-N-01):** The system shall check an entered 10-character date against the format the screen expects and against the calendar, and return a result giving the severity, the message number, the result text, the date tested and the format used.

**As built today:** The system shall set the program return code to the severity reported by the date-conversion service.

#### Acceptance criteria

1. The system shall set the program return code to the severity reported by the date-conversion service. (rules APPA-BR-207)
2. GIVEN date: 2024-01-15; date conversion feedback: all zeros (valid date) WHEN the Date Validation Utility processes these inputs THEN Return code is 0 and the severity in the message is '0000' (APPA-C28-AC-01; APPA-BR-207)

### Requirement 3: APPA-REQ-F-165 (business rule)

**Business need (APPA-C28-N-02):** The system shall report a real calendar date that matches the format as valid, with severity '0000' and the text 'Date is valid'.

**As built today:** When the date is a real calendar date that matches the mask, the system shall return severity '0000' and the result text 'Date is valid'.

#### Acceptance criteria

1. When the date is a real calendar date that matches the mask, the system shall return severity '0000' and the result text 'Date is valid'. (rules APPA-BR-208)
2. GIVEN Date: 2023-02-28; Format mask: YYYY-MM-DD WHEN the date validation service processes these inputs THEN Severity '0000', result 'Date is valid'. (APPA-C28-AC-02; APPA-BR-208)
3. GIVEN Date: 2024-02-29; Format mask: YYYY-MM-DD WHEN the date validation service processes these inputs THEN Severity '0000', result 'Date is valid' (leap year). (APPA-C28-AC-03; APPA-BR-208)

### Requirement 4: APPA-REQ-F-166 (business rule)

**Business need (APPA-C28-N-03):** The system shall report why a date is rejected with a non-zero severity and a reason: 'Datevalue error' (message number 2508) for a day or value that cannot exist, 'Bad Pic String ' for a format that cannot be used, 'Nonnumeric data' for letters where digits are expected, 'Insufficient', 'Invalid Era ', 'Unsupp. Range ' (message number 2513), 'Invalid month ' or 'YearInEra is 0 ' for those conditions, and 'Date is invalid' for any other failure.

**As built today:** If the date has a day or value that cannot exist in the calendar, then the system shall return a non-zero severity, message number 2508 and the result text 'Datevalue error'.

#### Acceptance criteria

1. If the date has a day or value that cannot exist in the calendar, then the system shall return a non-zero severity, message number 2508 and the result text 'Datevalue error'. (rules APPA-BR-209)
2. GIVEN The date '2023-02-30' and the format mask 'YYYY-MM-DD' WHEN the date is validated THEN a non-zero severity is returned with message number 2508 and the result text 'Datevalue error' (APPA-C28-AC-09; APPA-BR-209)

### Requirement 5: APPA-REQ-F-167 (business rule)

**Business need (APPA-C28-N-03):** The system shall report why a date is rejected with a non-zero severity and a reason: 'Datevalue error' (message number 2508) for a day or value that cannot exist, 'Bad Pic String ' for a format that cannot be used, 'Nonnumeric data' for letters where digits are expected, 'Insufficient', 'Invalid Era ', 'Unsupp. Range ' (message number 2513), 'Invalid month ' or 'YearInEra is 0 ' for those conditions, and 'Date is invalid' for any other failure.

**As built today:** If the date service rejects the format mask itself, then the system shall return a non-zero severity and the result text 'Bad Pic String '.

#### Acceptance criteria

1. If the date service rejects the format mask itself, then the system shall return a non-zero severity and the result text 'Bad Pic String '. (rules APPA-BR-210)
2. GIVEN The date '2024-01-15' and a format mask that the date service rejects as unusable WHEN the date is validated THEN a non-zero severity is returned with the result text 'Bad Pic String ' (APPA-C28-AC-10; APPA-BR-210)

### Requirement 6: APPA-REQ-F-168 (business rule)

**Business need (APPA-C28-N-03):** The system shall report why a date is rejected with a non-zero severity and a reason: 'Datevalue error' (message number 2508) for a day or value that cannot exist, 'Bad Pic String ' for a format that cannot be used, 'Nonnumeric data' for letters where digits are expected, 'Insufficient', 'Invalid Era ', 'Unsupp. Range ' (message number 2513), 'Invalid month ' or 'YearInEra is 0 ' for those conditions, and 'Date is invalid' for any other failure.

**As built today:** If the date contains non-numeric characters where the mask expects digits, then the system shall return a non-zero severity and the result text 'Nonnumeric data'.

#### Acceptance criteria

1. If the date contains non-numeric characters where the mask expects digits, then the system shall return a non-zero severity and the result text 'Nonnumeric data'. (rules APPA-BR-211)
2. GIVEN Date: 2023-AB-15; Format mask: YYYY-MM-DD WHEN the date validation service processes these inputs THEN Non-zero severity, message number 2520, result 'Nonnumeric data'; the calling screen reports the date as not valid. (APPA-C28-AC-04; APPA-BR-211)

### Requirement 7: APPA-REQ-F-169 (business rule)

**Business need (APPA-C28-N-03):** The system shall report why a date is rejected with a non-zero severity and a reason: 'Datevalue error' (message number 2508) for a day or value that cannot exist, 'Bad Pic String ' for a format that cannot be used, 'Nonnumeric data' for letters where digits are expected, 'Insufficient', 'Invalid Era ', 'Unsupp. Range ' (message number 2513), 'Invalid month ' or 'YearInEra is 0 ' for those conditions, and 'Date is invalid' for any other failure.

**As built today:** If the date-conversion service reports insufficient date data, an invalid era, a date outside the supported range (message number 2513), an invalid month or a year-in-era of zero, then the system shall set the result text to 'Insufficient', 'Invalid Era ', 'Unsupp. Range ', 'Invalid month ' or 'YearInEra is 0 ' respectively.

#### Acceptance criteria

1. If the date-conversion service reports insufficient date data, an invalid era, a date outside the supported range (message number 2513), an invalid month or a year-in-era of zero, then the system shall set the result text to 'Insufficient', 'Invalid Era ', 'Unsupp. Range ', 'Invalid month ' or 'YearInEra is 0 ' respectively. (rules APPA-BR-212, APPA-BR-213, APPA-BR-214, APPA-BR-215, APPA-BR-216, APPA-BR-217)
2. GIVEN Date: 2023-13-01; Format mask: YYYY-MM-DD WHEN the date validation service processes these inputs THEN Non-zero severity and a result text such as 'Invalid month ' or 'Date is invalid', depending on the code the date service returns. (APPA-C28-AC-05; APPA-BR-217)

### Requirement 8: APPA-REQ-F-170 (business rule)

**Business need (APPA-C28-N-03):** The system shall report why a date is rejected with a non-zero severity and a reason: 'Datevalue error' (message number 2508) for a day or value that cannot exist, 'Bad Pic String ' for a format that cannot be used, 'Nonnumeric data' for letters where digits are expected, 'Insufficient', 'Invalid Era ', 'Unsupp. Range ' (message number 2513), 'Invalid month ' or 'YearInEra is 0 ' for those conditions, and 'Date is invalid' for any other failure.

**As built today:** If the date-conversion feedback matches none of the recognised conditions, then the system shall set the result text to 'Date is invalid'.

#### Acceptance criteria

1. If the date-conversion feedback matches none of the recognised conditions, then the system shall set the result text to 'Date is invalid'. (rules APPA-BR-218, APPA-BR-217)
2. GIVEN Date: 2023-13-01; Format mask: YYYY-MM-DD WHEN the date validation service processes these inputs THEN Non-zero severity and a result text such as 'Invalid month ' or 'Date is invalid', depending on the code the date service returns. (APPA-C28-AC-05; APPA-BR-217)

### Requirement 9: APPA-REQ-F-171 (business rule)

**Business need (APPA-C28-N-04):** The system shall reject a date that fails the check on the transaction add, transaction report and account update screens with an error such as 'Orig Date - Not a valid date...', except that transaction add and transaction report accept a date reported only as outside the supported range (message number 2513).

**As built today:** If the returned severity is not '0000', then the transaction add, transaction report and account update screens shall treat the date as invalid and show an error (for example 'Orig Date - Not a valid date...'), except that transaction add and transaction report accept message number '2513' (unsupported range) as valid.

#### Acceptance criteria

1. If the returned severity is not '0000', then the transaction add, transaction report and account update screens shall treat the date as invalid and show an error (for example 'Orig Date - Not a valid date...'), except that transaction add and transaction report accept message number '2513' (unsupported range) as valid. (rules APPA-BR-219)
2. GIVEN Origination date on transaction add: 2023-02-30 WHEN the transaction add, transaction report and account update screens processes these inputs THEN The screen shows 'Orig Date - Not a valid date...' and the cursor goes to the origination date. (APPA-C28-AC-06; APPA-BR-219)
3. GIVEN Start date on transaction report: a date outside the supported range (message '2513') WHEN the transaction add, transaction report and account update screens processes these inputs THEN No error is shown and processing continues. (APPA-C28-AC-07; APPA-BR-219)

## Screens and components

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

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-205 | Submit date and mask for conversion | legacy interaction | WHEN a screen asks for a date to be validated, THE date validation service SHALL check the 10-character date against the format mask the caller supplies, using the system date service (CEEDAYS), and return a result line holding the severity code, the message number, a result text, the date tested and the mask used. | high | app/cbl/CSUTLDTC.cbl:42-57, app/cbl/CSUTLDTC.cbl:88-100, app/cbl/CSUTLDTC.cbl:103-149, app/cbl/COTRN02C.cbl:389-406 |
| APPA-BR-206 | Return date validation message to caller | design note | THE Date Validation Utility SHALL clear its message, check the caller's date against the caller's format mask, and return an 80-character message holding the severity, 'Mesg Code:' with the message number, the result text, 'TstDate:' with the date tested, and 'Mask used:' with the mask. | medium | app/cbl/CSUTLDTC.cbl:42-57, app/cbl/CSUTLDTC.cbl:88-100, app/cbl/CSUTLDTC.cbl:105-124 |
| APPA-BR-207 | Return date validation message to caller | design note | THE Date Validation Utility SHALL also set the program return code to the severity reported by the date-conversion service. | medium | app/cbl/CSUTLDTC.cbl:42-57, app/cbl/CSUTLDTC.cbl:88-100, app/cbl/CSUTLDTC.cbl:105-124 |
| APPA-BR-208 | Report date as valid | business rule | WHEN the date is a real calendar date that matches the mask, THE date validation service SHALL return severity '0000' and the result text 'Date is valid'. | high | app/cbl/CSUTLDTC.cbl:42-57, app/cbl/CSUTLDTC.cbl:88-100, app/cbl/CSUTLDTC.cbl:103-149, app/cbl/COTRN02C.cbl:389-406 |
| APPA-BR-209 | Report bad date value | business rule | WHEN the date has a day or value that cannot exist in the calendar, THE date validation service SHALL return a non-zero severity, message number 2508 and the result text 'Datevalue error'. | high | app/cbl/CSUTLDTC.cbl:42-57, app/cbl/CSUTLDTC.cbl:88-100, app/cbl/CSUTLDTC.cbl:103-149, app/cbl/COTRN02C.cbl:389-406 |
| APPA-BR-210 | Report bad format mask | business rule | WHEN the date service rejects the format mask itself, THE date validation service SHALL return a non-zero severity and the result text 'Bad Pic String '. | medium | app/cbl/CSUTLDTC.cbl:68, app/cbl/CSUTLDTC.cbl:141-142 |
| APPA-BR-211 | Report non-numeric date data | business rule | WHEN the date contains non-numeric characters where the mask expects digits, THE date validation service SHALL return a non-zero severity and the result text 'Nonnumeric data'. | medium | app/cbl/CSUTLDTC.cbl:69, app/cbl/CSUTLDTC.cbl:143-144 |
| APPA-BR-212 | Report insufficient date data | legacy interaction | WHEN the date-conversion service reports insufficient date data (feedback X'000309CB59C3C5C5'), THE Date Validation Utility SHALL set the result text in its returned message to 'Insufficient'; no current caller reads this text. | medium | app/cbl/CSUTLDTC.cbl:63, app/cbl/CSUTLDTC.cbl:131-132, app/cbl/CORPT00C.cbl:396-399 |
| APPA-BR-213 | Report invalid era | legacy interaction | WHEN the date-conversion service reports an invalid era (feedback X'000309CD59C3C5C5'), THE Date Validation Utility SHALL set the result text in its returned message to 'Invalid Era '; no current caller reads this text. | medium | app/cbl/CSUTLDTC.cbl:65, app/cbl/CSUTLDTC.cbl:135-136, app/cbl/CORPT00C.cbl:396-399 |
| APPA-BR-214 | Report unsupported date range | legacy interaction | WHEN the date-conversion service reports the date is outside the supported range (feedback X'000309D159C3C5C5', message number 2513), THE Date Validation Utility SHALL set the result text in its returned message to 'Unsupp. Range '; no current caller reads this text. | medium | app/cbl/CSUTLDTC.cbl:66, app/cbl/CSUTLDTC.cbl:137-138, app/cbl/CORPT00C.cbl:136, app/cbl/CORPT00C.cbl:396-399 |
| APPA-BR-215 | Report invalid month | legacy interaction | WHEN the date-conversion service reports an invalid month (feedback X'000309D559C3C5C5'), THE Date Validation Utility SHALL set the result text in its returned message to 'Invalid month '; no current caller reads this text. | medium | app/cbl/CSUTLDTC.cbl:67, app/cbl/CSUTLDTC.cbl:139-140, app/cbl/CORPT00C.cbl:396-399 |
| APPA-BR-216 | Report zero year in era | legacy interaction | WHEN the date-conversion service reports a year-in-era of zero (feedback X'000309D959C3C5C5'), THE Date Validation Utility SHALL set the result text in its returned message to 'YearInEra is 0 '; no current caller reads this text. | medium | app/cbl/CSUTLDTC.cbl:70, app/cbl/CSUTLDTC.cbl:145-146, app/cbl/CORPT00C.cbl:396-399 |
| APPA-BR-217 | Calendar date validity check (CEEDAYS) | business rule | WHEN the date service reports an outcome the service does not list by name, THE date validation service SHALL return the result text 'Date is invalid'; other listed outcomes give 'Insufficient', 'Invalid Era ', 'Unsupp. Range ', 'Invalid month ' and 'YearInEra is 0 '. | high | app/cbl/CSUTLDTC.cbl:42-57, app/cbl/CSUTLDTC.cbl:88-100, app/cbl/CSUTLDTC.cbl:103-149, app/cbl/COTRN02C.cbl:389-406 |
| APPA-BR-218 | Report date as generally invalid | legacy interaction | WHEN the date-conversion feedback matches none of the nine recognised conditions (valid, insufficient data, bad date value, invalid era, unsupported range, invalid month, bad picture string, non-numeric data, year-in-era zero), THE Date Validation Utility SHALL set the result text to 'Date is invalid'; no current caller reads this text. | medium | app/cbl/CSUTLDTC.cbl:62-70, app/cbl/CSUTLDTC.cbl:128-149 |
| APPA-BR-219 | Calendar date validity check (CEEDAYS) | business rule | WHEN the returned severity is not '0000', THE transaction add, transaction report and account update screens SHALL treat the date as invalid and show an error (for example 'Orig Date - Not a valid date...'), except that transaction add and transaction report accept message number '2513' (unsupported range) as valid. | high | app/cbl/CSUTLDTC.cbl:42-57, app/cbl/CSUTLDTC.cbl:88-100, app/cbl/CSUTLDTC.cbl:103-149, app/cbl/COTRN02C.cbl:389-406 |

### Worked examples

- APPA-BR-207: date = 2024-01-15; date conversion feedback = all zeros (valid date) → Return code is 0 and the severity in the message is '0000'
- APPA-BR-208: Date = 2023-02-28; Format mask = YYYY-MM-DD → Severity '0000', result 'Date is valid'.
- APPA-BR-208: Date = 2024-02-29; Format mask = YYYY-MM-DD → Severity '0000', result 'Date is valid' (leap year).
- APPA-BR-211: Date = 2023-AB-15; Format mask = YYYY-MM-DD → Non-zero severity, message number 2520, result 'Nonnumeric data'; the calling screen reports the date as not valid.
- APPA-BR-212: date conversion feedback = insufficient data (X'000309CB59C3C5C5') → Result text is 'Insufficient'
- APPA-BR-213: date conversion feedback = invalid era (X'000309CD59C3C5C5') → Result text is 'Invalid Era '
- APPA-BR-214: date conversion feedback = unsupported range (X'000309D159C3C5C5') → Result text is 'Unsupp. Range '; the calling screen checks only severity and message number 2513
- APPA-BR-215: date = 2024-13-01; date conversion feedback = invalid month (X'000309D559C3C5C5') → Result text is 'Invalid month '
- APPA-BR-216: date conversion feedback = year in era is zero (X'000309D959C3C5C5') → Result text is 'YearInEra is 0 '
- APPA-BR-217: Date = 2023-13-01; Format mask = YYYY-MM-DD → Non-zero severity and a result text such as 'Invalid month ' or 'Date is invalid', depending on the code the date service returns.
- APPA-BR-219: Origination date on transaction add = 2023-02-30 → The screen shows 'Orig Date - Not a valid date...' and the cursor goes to the origination date.
- APPA-BR-219: Start date on transaction report = a date outside the supported range (message '2513') → No error is shown and processing continues.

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


## Design notes

- APPA-BR-206: Provide one shared date-validation function that takes a date and a format, starts each call with an empty result, and returns a structured result (severity, message number, result text, date tested, format used) that the screens can read field by field; a standard date library replaces the system date service, and the fixed 80-character message layout is not needed.
- APPA-BR-207: Expose the severity as the function's outcome (for example a status value in the result) so callers can tell valid from invalid without parsing the text; no separate program return code is needed.

## Open questions

- SME-229: Some screens accept a date as valid when the date check returns condition 2513. What date condition does that stand for, and should the new date check accept it on purpose? (Application architect) On APPA-BR-219.
- DEF-052: Confirm this is deliberate: Transaction add (COTRN02C) and transaction report (CORPT00C) accept any date for which the date service returns message 2513 ('Unsupp. Range') as valid, although its severity is non-zero. Separately, account update passes 8-character date and mask fields, but CSUTLDTC always reads 10 characters, so 2 bytes of whatever follows in storage are included. (Subject-matter expert) On APPA-BR-205, APPA-BR-208, APPA-BR-209, APPA-BR-219.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (10 in all).
