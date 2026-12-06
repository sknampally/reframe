# Validate a date (OTEI-C09)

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

## Screens and components

No screens: it runs as online. Also in its journeys, with nothing of this capability: Add transaction (S-TRANSACTION-ADD).

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| OTEI-BR-089 | Return date validation message to caller | design note | THE Date Validation Service SHALL check the 10-character date it is given against the 10-character date mask it is given, using the system calendar service (CEEDAYS), and return a freshly built 80-character result message to the calling program on every call. | medium | app/cbl/CSUTLDTC.cbl:42-57, app/cbl/CSUTLDTC.cbl:83-102, app/cbl/CSUTLDTC.cbl:105-124, app/cbl/COTRN02C.cbl:62-69 |
| OTEI-BR-090 | Return date validation message to caller | legacy interaction | THE Date Validation Service SHALL lay out the result message as the 4-digit severity, 'Mesg Code:' and the 4-digit message number, the 15-character result text, 'TstDate:' and the date tested, then 'Mask used:' and the mask. | medium | app/cbl/CSUTLDTC.cbl:42-57, app/cbl/CSUTLDTC.cbl:83-102, app/cbl/CSUTLDTC.cbl:105-124, app/cbl/COTRN02C.cbl:62-69 |
| OTEI-BR-091 | Return date validation message to caller | design note | THE Date Validation Service SHALL also hand the severity back to the caller as the program's return code, so zero means the date is valid. | medium | app/cbl/CSUTLDTC.cbl:42-57, app/cbl/CSUTLDTC.cbl:83-102, app/cbl/CSUTLDTC.cbl:105-124, app/cbl/COTRN02C.cbl:62-69 |
| OTEI-BR-092 | Report insufficient date data | business rule | WHEN the calendar service reports that the date does not contain enough data for the mask (feedback X'000309CB59C3C5C5', message number 2507), THE Date Validation Service SHALL report the result text 'Insufficient'. | medium | app/cbl/CSUTLDTC.cbl:63, app/cbl/CSUTLDTC.cbl:131-132 |
| OTEI-BR-093 | Report invalid era | historical artifact | WHEN the system date service reports that a date has an invalid era (condition FC-INVALID-ERA, X'000309CD59C3C5C5'), THE date validation routine SHALL set its result text to 'Invalid Era ' in the result it returns to the calling screen. | medium | app/cbl/CSUTLDTC.cbl:65, app/cbl/CSUTLDTC.cbl:116-124, app/cbl/CSUTLDTC.cbl:128-149, app/cbl/CSUTLDTC.cbl:97 |
| OTEI-BR-094 | Report unsupported date range | business rule | WHEN the calendar service reports that the date falls outside the supported date range (feedback X'000309D159C3C5C5', message number 2513), THE Date Validation Service SHALL report the result text 'Unsupp. Range '. | medium | app/cbl/CSUTLDTC.cbl:66, app/cbl/CSUTLDTC.cbl:137-138 |
| OTEI-BR-095 | Report invalid month | business rule | WHEN the calendar service reports an invalid month (feedback X'000309D559C3C5C5', message number 2517), THE Date Validation Service SHALL report the result text 'Invalid month '. | medium | app/cbl/CSUTLDTC.cbl:67, app/cbl/CSUTLDTC.cbl:139-140 |
| OTEI-BR-096 | Report bad format mask | business rule | WHEN the calendar service reports that the date mask itself is not a usable format (feedback X'000309D659C3C5C5', message number 2518), THE Date Validation Service SHALL report the result text 'Bad Pic String '. | medium | app/cbl/CSUTLDTC.cbl:68, app/cbl/CSUTLDTC.cbl:141-142 |
| OTEI-BR-097 | Report non-numeric date data | business rule | WHEN the calendar service reports non-numeric characters where the mask expects digits (feedback X'000309D859C3C5C5', message number 2520), THE Date Validation Service SHALL report the result text 'Nonnumeric data'. | medium | app/cbl/CSUTLDTC.cbl:69, app/cbl/CSUTLDTC.cbl:143-144 |
| OTEI-BR-098 | Report zero year in era | business rule | WHEN the calendar service reports a year-in-era of zero (feedback X'000309D959C3C5C5', message number 2521), THE Date Validation Service SHALL report the result text 'YearInEra is 0 '. | medium | app/cbl/CSUTLDTC.cbl:70, app/cbl/CSUTLDTC.cbl:145-146 |
| OTEI-BR-099 | Report date as generally invalid | business rule | WHEN the calendar service's feedback matches none of the recognised outcomes (valid, insufficient data, bad date value, invalid era, unsupported range, invalid month, bad mask, non-numeric data, year-in-era zero), THE Date Validation Service SHALL report the result text 'Date is invalid'. | medium | app/cbl/CSUTLDTC.cbl:60-70, app/cbl/CSUTLDTC.cbl:128-149 |

### Worked examples

- OTEI-BR-089: date = 2024-03-15; mask = YYYY-MM-DD → The caller receives a result message reading 'Date is valid' with severity '0000'.
- OTEI-BR-089: date = 2024-02-30; mask = YYYY-MM-DD → The caller receives a result message with a non-zero severity and 'Datevalue error'.
- OTEI-BR-091: date = 2024-03-15; mask = YYYY-MM-DD → Return code is 0.
- OTEI-BR-091: date = 2024-13-01; mask = YYYY-MM-DD → Return code is the non-zero severity the calendar service reported (for example 3).
- OTEI-BR-093: date service feedback = invalid era (X'000309CD59C3C5C5'); date format = YYYY-MM-DD → The result returned to the caller carries the text 'Invalid Era '; the Add Transaction and Report screens never read this text and show their own message instead, such as 'Orig Date - Not a valid date...'.
- OTEI-BR-094: date = 1500-01-01; mask = YYYY-MM-DD; calendar service feedback = X'000309D159C3C5C5' (unsupported range) → Result text is 'Unsupp. Range ' with message number '2513'.
- OTEI-BR-099: calendar service feedback = any condition not in the recognised list → Result text is 'Date is invalid'.

## Decision tables

#### Date validation result text by calendar service feedback

| Calendar service feedback | Result text reported | Rule |
|---|---|---|
| Insufficient data (X'000309CB59C3C5C5', message 2507) | 'Insufficient' | OTEI-BR-092 |
| Invalid era (X'000309CD59C3C5C5') | 'Invalid Era ' | OTEI-BR-093 |
| Unsupported range (X'000309D159C3C5C5', message 2513) | 'Unsupp. Range ' | OTEI-BR-094 |
| Invalid month (X'000309D559C3C5C5', message 2517) | 'Invalid month ' | OTEI-BR-095 |
| Bad mask (X'000309D659C3C5C5', message 2518) | 'Bad Pic String ' | OTEI-BR-096 |
| Non-numeric data (X'000309D859C3C5C5', message 2520) | 'Nonnumeric data' | OTEI-BR-097 |
| Year-in-era zero (X'000309D959C3C5C5', message 2521) | 'YearInEra is 0 ' | OTEI-BR-098 |
| None of the recognised outcomes | 'Date is invalid' | OTEI-BR-099 |
| Valid | **Gap:** Recognised as an outcome, but no rule gives the result text reported for a valid date. | |
| Bad date value | **Gap:** Recognised as an outcome, but no rule gives the result text or message number reported for a bad date value. | |


## Design notes

- OTEI-BR-089: A stateless date check (a shared library function or small internal service) that takes a 10-character date and a 10-character format, checks it with a standard calendar library, and builds a new result every call. It keeps the legacy message numbers (2507, 2513, 2517, 2518, 2520, 2521) so callers can still accept 2513 as described in the add-transaction checks.
- OTEI-BR-091: Return the severity as a typed result field (zero meaning valid) next to the message, so callers decide on the code rather than by parsing the text.

## Open questions

- DEF-136: Confirm this is deliberate: Both callers (transaction add and transaction reports) skip the error when the message number is '2513', which is this unsupported-range outcome (X'09D1'), so a date outside the supported range is accepted as if valid even though this service flags it. (Subject-matter expert) On OTEI-BR-094.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (13 in all).
