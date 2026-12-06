# Requirements: Validate a date (OTEI-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Online Transaction Entry and Inquiry · runs as online · risk low

## Introduction

A shared date check used when adding a transaction: given a date and a date format, it says whether the date is a real calendar date and, if not, why. It returns a result code and a readable message naming the reason. It must never report an impossible date as valid.

**User story:** As a calling program, I want a date checked against a date mask with a clear result message and return code, so that I can tell whether an entered date is a real calendar date and why not.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **OTEI-C09-N-01**: The system shall check a date against a given date format and tell the caller whether it is a real calendar date, a result of zero meaning valid. (restates OTEI-REQ-F-089, OTEI-REQ-F-091)
- **OTEI-C09-N-02**: The system shall return a result message giving the severity, the message number, the reason, the date tested and the format used. (restates OTEI-REQ-F-090)
- **OTEI-C09-N-03**: The system shall name the reason a date fails: 'Insufficient' (2507), 'Invalid Era', 'Unsupp. Range' (2513), 'Invalid month' (2517), 'Bad Pic String' (2518), 'Nonnumeric data' (2520), 'YearInEra is 0' (2521), and 'Date is invalid' for any other failure. (restates OTEI-REQ-F-092, OTEI-REQ-F-093, OTEI-REQ-F-094, OTEI-REQ-F-095, OTEI-REQ-F-096, OTEI-REQ-F-097, OTEI-REQ-F-098, OTEI-REQ-F-099)

## Requirements

### Requirement 1: OTEI-REQ-F-089 (design note)

**Business need (OTEI-C09-N-01):** The system shall check a date against a given date format and tell the caller whether it is a real calendar date, a result of zero meaning valid.

**As built today:** The system shall check the 10-character date it is given against the 10-character date mask it is given, using the system calendar service, and return a freshly built 80-character result message to the calling program on every call.

#### Acceptance criteria

1. The system shall check the 10-character date it is given against the 10-character date mask it is given, using the system calendar service, and return a freshly built 80-character result message to the calling program on every call. (rules OTEI-BR-089)
2. GIVEN date: 2024-03-15; mask: YYYY-MM-DD WHEN the Date Validation Service processes these inputs THEN The caller receives a result message reading 'Date is valid' with severity '0000'. (OTEI-C09-AC-01; OTEI-BR-089)
3. GIVEN date: 2024-02-30; mask: YYYY-MM-DD WHEN the Date Validation Service processes these inputs THEN The caller receives a result message with a non-zero severity and 'Datevalue error'. (OTEI-C09-AC-02; OTEI-BR-089)

### Requirement 2: OTEI-REQ-F-090 (legacy interaction)

**Business need (OTEI-C09-N-02):** The system shall return a result message giving the severity, the message number, the reason, the date tested and the format used.

**As built today:** The system shall lay out the result message as the 4-digit severity, 'Mesg Code:' and the 4-digit message number, the 15-character result text, 'TstDate:' and the date tested, then 'Mask used:' and the mask.

#### Acceptance criteria

1. The system shall lay out the result message as the 4-digit severity, 'Mesg Code:' and the 4-digit message number, the 15-character result text, 'TstDate:' and the date tested, then 'Mask used:' and the mask. (rules OTEI-BR-090)
2. GIVEN date '2026-13-01' and mask 'YYYY-MM-DD' WHEN the date is checked THEN the result message reads, in order: the 4-digit severity, 'Mesg Code:' followed by 2517, the 15-character text 'Invalid month ', 'TstDate:' followed by 2026-13-01, and 'Mask used:' followed by YYYY-MM-DD (OTEI-C09-AC-08; OTEI-BR-090)

### Requirement 3: OTEI-REQ-F-091 (design note)

**Business need (OTEI-C09-N-01):** The system shall check a date against a given date format and tell the caller whether it is a real calendar date, a result of zero meaning valid.

**As built today:** The system shall also hand the severity back to the caller as the return code, so that zero means the date is valid.

#### Acceptance criteria

1. The system shall also hand the severity back to the caller as the return code, so that zero means the date is valid. (rules OTEI-BR-091)
2. GIVEN date: 2024-03-15; mask: YYYY-MM-DD WHEN the Date Validation Service processes these inputs THEN Return code is 0. (OTEI-C09-AC-03; OTEI-BR-091)
3. GIVEN date: 2024-13-01; mask: YYYY-MM-DD WHEN the Date Validation Service processes these inputs THEN Return code is the non-zero severity the calendar service reported (for example 3). (OTEI-C09-AC-04; OTEI-BR-091)

### Requirement 4: OTEI-REQ-F-092 (business rule)

**Business need (OTEI-C09-N-03):** The system shall name the reason a date fails: 'Insufficient' (2507), 'Invalid Era', 'Unsupp. Range' (2513), 'Invalid month' (2517), 'Bad Pic String' (2518), 'Nonnumeric data' (2520), 'YearInEra is 0' (2521), and 'Date is invalid' for any other failure.

**As built today:** When the calendar service reports that the date does not contain enough data for the mask (message number 2507), the system shall report the result text 'Insufficient'.

#### Acceptance criteria

1. When the calendar service reports that the date does not contain enough data for the mask (message number 2507), the system shall report the result text 'Insufficient'. (rules OTEI-BR-092)
2. GIVEN a date that does not contain enough data for mask 'YYYY-MM-DD' (calendar message number 2507) WHEN the date is checked THEN the result text is 'Insufficient' and the message number is 2507 (OTEI-C09-AC-09; OTEI-BR-092)

### Requirement 5: OTEI-REQ-F-093 (historical artifact)

**Business need (OTEI-C09-N-03):** The system shall name the reason a date fails: 'Insufficient' (2507), 'Invalid Era', 'Unsupp. Range' (2513), 'Invalid month' (2517), 'Bad Pic String' (2518), 'Nonnumeric data' (2520), 'YearInEra is 0' (2521), and 'Date is invalid' for any other failure.

**As built today:** When the calendar service reports that the date has an invalid era, the system shall report the result text 'Invalid Era '.

#### Acceptance criteria

1. When the calendar service reports that the date has an invalid era, the system shall report the result text 'Invalid Era '. (rules OTEI-BR-093)
2. GIVEN date service feedback: invalid era (X'000309CD59C3C5C5'); date format: YYYY-MM-DD WHEN the date validation routine processes these inputs THEN The result returned to the caller carries the text 'Invalid Era '; the Add Transaction and Report screens never read this text and show their own message instead, such as 'Orig Date - Not a valid date...'. (OTEI-C09-AC-05; OTEI-BR-093)

### Requirement 6: OTEI-REQ-F-094 (business rule)

**Business need (OTEI-C09-N-03):** The system shall name the reason a date fails: 'Insufficient' (2507), 'Invalid Era', 'Unsupp. Range' (2513), 'Invalid month' (2517), 'Bad Pic String' (2518), 'Nonnumeric data' (2520), 'YearInEra is 0' (2521), and 'Date is invalid' for any other failure.

**As built today:** When the calendar service reports that the date falls outside the supported date range (message number 2513), the system shall report the result text 'Unsupp. Range '.

#### Acceptance criteria

1. When the calendar service reports that the date falls outside the supported date range (message number 2513), the system shall report the result text 'Unsupp. Range '. (rules OTEI-BR-094)
2. GIVEN date: 1500-01-01; mask: YYYY-MM-DD; calendar service feedback: X'000309D159C3C5C5' (unsupported range) WHEN the Date Validation Service processes these inputs THEN Result text is 'Unsupp. Range ' with message number '2513'. (OTEI-C09-AC-06; OTEI-BR-094)

### Requirement 7: OTEI-REQ-F-095 (business rule)

**Business need (OTEI-C09-N-03):** The system shall name the reason a date fails: 'Insufficient' (2507), 'Invalid Era', 'Unsupp. Range' (2513), 'Invalid month' (2517), 'Bad Pic String' (2518), 'Nonnumeric data' (2520), 'YearInEra is 0' (2521), and 'Date is invalid' for any other failure.

**As built today:** When the calendar service reports an invalid month (message number 2517), the system shall report the result text 'Invalid month '.

#### Acceptance criteria

1. When the calendar service reports an invalid month (message number 2517), the system shall report the result text 'Invalid month '. (rules OTEI-BR-095)
2. GIVEN date '2026-13-01' and mask 'YYYY-MM-DD' (calendar message number 2517) WHEN the date is checked THEN the result text is 'Invalid month ' and the return code is not zero (OTEI-C09-AC-10; OTEI-BR-095)

### Requirement 8: OTEI-REQ-F-096 (business rule)

**Business need (OTEI-C09-N-03):** The system shall name the reason a date fails: 'Insufficient' (2507), 'Invalid Era', 'Unsupp. Range' (2513), 'Invalid month' (2517), 'Bad Pic String' (2518), 'Nonnumeric data' (2520), 'YearInEra is 0' (2521), and 'Date is invalid' for any other failure.

**As built today:** When the calendar service reports that the date mask itself is not a usable format (message number 2518), the system shall report the result text 'Bad Pic String '.

#### Acceptance criteria

1. When the calendar service reports that the date mask itself is not a usable format (message number 2518), the system shall report the result text 'Bad Pic String '. (rules OTEI-BR-096)
2. GIVEN a mask that is not a usable date format (calendar message number 2518) WHEN a date is checked against it THEN the result text is 'Bad Pic String ' and the message number is 2518 (OTEI-C09-AC-11; OTEI-BR-096)

### Requirement 9: OTEI-REQ-F-097 (business rule)

**Business need (OTEI-C09-N-03):** The system shall name the reason a date fails: 'Insufficient' (2507), 'Invalid Era', 'Unsupp. Range' (2513), 'Invalid month' (2517), 'Bad Pic String' (2518), 'Nonnumeric data' (2520), 'YearInEra is 0' (2521), and 'Date is invalid' for any other failure.

**As built today:** When the calendar service reports non-numeric characters where the mask expects digits (message number 2520), the system shall report the result text 'Nonnumeric data'.

#### Acceptance criteria

1. When the calendar service reports non-numeric characters where the mask expects digits (message number 2520), the system shall report the result text 'Nonnumeric data'. (rules OTEI-BR-097)
2. GIVEN date '2026-AB-01' and mask 'YYYY-MM-DD' (calendar message number 2520) WHEN the date is checked THEN the result text is 'Nonnumeric data' and the message number is 2520 (OTEI-C09-AC-12; OTEI-BR-097)

### Requirement 10: OTEI-REQ-F-098 (business rule)

**Business need (OTEI-C09-N-03):** The system shall name the reason a date fails: 'Insufficient' (2507), 'Invalid Era', 'Unsupp. Range' (2513), 'Invalid month' (2517), 'Bad Pic String' (2518), 'Nonnumeric data' (2520), 'YearInEra is 0' (2521), and 'Date is invalid' for any other failure.

**As built today:** When the calendar service reports a year-in-era of zero (message number 2521), the system shall report the result text 'YearInEra is 0 '.

#### Acceptance criteria

1. When the calendar service reports a year-in-era of zero (message number 2521), the system shall report the result text 'YearInEra is 0 '. (rules OTEI-BR-098)
2. GIVEN a date the calendar service reports as having a year-in-era of zero (message number 2521) WHEN the date is checked THEN the result text is 'YearInEra is 0 ' and the message number is 2521 (OTEI-C09-AC-13; OTEI-BR-098)

### Requirement 11: OTEI-REQ-F-099 (business rule)

**Business need (OTEI-C09-N-03):** The system shall name the reason a date fails: 'Insufficient' (2507), 'Invalid Era', 'Unsupp. Range' (2513), 'Invalid month' (2517), 'Bad Pic String' (2518), 'Nonnumeric data' (2520), 'YearInEra is 0' (2521), and 'Date is invalid' for any other failure.

**As built today:** When the calendar service's feedback matches none of the recognised outcomes (valid, insufficient data, bad date value, invalid era, unsupported range, invalid month, bad mask, non-numeric data, year-in-era zero), the system shall report the result text 'Date is invalid'.

#### Acceptance criteria

1. When the calendar service's feedback matches none of the recognised outcomes (valid, insufficient data, bad date value, invalid era, unsupported range, invalid month, bad mask, non-numeric data, year-in-era zero), the system shall report the result text 'Date is invalid'. (rules OTEI-BR-099)
2. GIVEN calendar service feedback: any condition not in the recognised list WHEN the Date Validation Service processes these inputs THEN Result text is 'Date is invalid'. (OTEI-C09-AC-07; OTEI-BR-099)
