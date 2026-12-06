# Requirements: Validate dates against a format mask (APPA-C28)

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
