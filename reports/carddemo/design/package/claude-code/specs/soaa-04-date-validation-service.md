# Date validation service (SOAA-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Technical · System Operations and Application Administration · runs as service · risk low

## Introduction

A shared service that other functions, such as custom report dates, call to check whether a date is a real calendar date in a given format. It returns a pass/fail severity and a readable reason. It must never report an impossible date as valid. It must return the right reason text for each kind of failure.

**User story:** As a calling program, I want a date checked against a date mask and a result message returned, so that I can tell whether the date is valid and why not.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **SOAA-C04-N-01**: The system shall check any date against the format it is given and tell the caller on every call whether the date is valid, with a severity of zero meaning valid. (restates SOAA-REQ-F-045, SOAA-REQ-F-047)
- **SOAA-C04-N-02**: The system shall return with every check a readable result giving the severity, 'Mesg Code:' and the message number, the result text, 'TstDate:' and the date tested, and 'Mask used:' and the format used. (restates SOAA-REQ-F-046)
- **SOAA-C04-N-03**: The system shall explain an invalid date with the matching reason: 'Insufficient' (message 2507), 'Invalid Era ' (message 2509), 'Unsupp. Range ' (message 2513), 'Invalid month ', 'Bad Pic String ', 'Nonnumeric data' or 'YearInEra is 0 '. Any other failure is reported as 'Date is invalid'. (restates SOAA-REQ-F-048, SOAA-REQ-F-049, SOAA-REQ-F-050, SOAA-REQ-F-051, SOAA-REQ-F-052, SOAA-REQ-F-053, SOAA-REQ-F-054, SOAA-REQ-F-055)

## Requirements

### Requirement 1: SOAA-REQ-F-045 (design note)

**Business need (SOAA-C04-N-01):** The system shall check any date against the format it is given and tell the caller on every call whether the date is valid, with a severity of zero meaning valid.

**As built today:** The system shall check the 10-character date it is given against the 10-character date mask it is given, using the system calendar service (CEEDAYS), and return a freshly built 80-character result message to the calling program on every call.

#### Acceptance criteria

1. The system shall check the 10-character date it is given against the 10-character date mask it is given, using the system calendar service (CEEDAYS), and return a freshly built 80-character result message to the calling program on every call. (rules SOAA-BR-046)
2. GIVEN date: 2024-03-15; mask: YYYY-MM-DD WHEN the Date Validation Service processes these inputs THEN The caller receives a result message reading 'Date is valid' with severity '0000'. (SOAA-C04-AC-01; SOAA-BR-046)
3. GIVEN date: 2024-02-30; mask: YYYY-MM-DD WHEN the Date Validation Service processes these inputs THEN The caller receives a result message with a non-zero severity and 'Datevalue error'. (SOAA-C04-AC-02; SOAA-BR-046)

### Requirement 2: SOAA-REQ-F-046 (legacy interaction)

**Business need (SOAA-C04-N-02):** The system shall return with every check a readable result giving the severity, 'Mesg Code:' and the message number, the result text, 'TstDate:' and the date tested, and 'Mask used:' and the format used.

**As built today:** The system shall lay out the result message as the 4-digit severity, 'Mesg Code:' and the 4-digit message number, the 15-character result text, 'TstDate:' and the date tested, then 'Mask used:' and the mask.

#### Acceptance criteria

1. The system shall lay out the result message as the 4-digit severity, 'Mesg Code:' and the 4-digit message number, the 15-character result text, 'TstDate:' and the date tested, then 'Mask used:' and the mask. (rules SOAA-BR-047)
2. GIVEN The date '2026-12-06' and the format 'YYYY-MM-DD' WHEN The date is checked THEN The result message reads, in order: the 4-digit severity, 'Mesg Code:' with the 4-digit message number, the 15-character result text, 'TstDate:' with '2026-12-06', and 'Mask used:' with 'YYYY-MM-DD' (SOAA-C04-AC-06; SOAA-BR-047)

### Requirement 3: SOAA-REQ-F-047 (design note)

**Business need (SOAA-C04-N-01):** The system shall check any date against the format it is given and tell the caller on every call whether the date is valid, with a severity of zero meaning valid.

**As built today:** The system shall also hand the severity back to the caller as the program's return code, so zero means the date is valid.

#### Acceptance criteria

1. The system shall also hand the severity back to the caller as the program's return code, so zero means the date is valid. (rules SOAA-BR-048)
2. GIVEN date: 2024-03-15; mask: YYYY-MM-DD WHEN the Date Validation Service processes these inputs THEN Return code is 0. (SOAA-C04-AC-03; SOAA-BR-048)
3. GIVEN date: 2024-13-01; mask: YYYY-MM-DD WHEN the Date Validation Service processes these inputs THEN Return code is the non-zero severity the calendar service reported (for example 3). (SOAA-C04-AC-04; SOAA-BR-048)

### Requirement 4: SOAA-REQ-F-048 (business rule)

**Business need (SOAA-C04-N-03):** The system shall explain an invalid date with the matching reason: 'Insufficient' (message 2507), 'Invalid Era ' (message 2509), 'Unsupp. Range ' (message 2513), 'Invalid month ', 'Bad Pic String ', 'Nonnumeric data' or 'YearInEra is 0 '. Any other failure is reported as 'Date is invalid'.

**As built today:** When the calendar service reports that the date does not contain enough data for the mask (feedback X'000309CB59C3C5C5', message number 2507), the system shall report the result text 'Insufficient'.

#### Acceptance criteria

1. When the calendar service reports that the date does not contain enough data for the mask (feedback X'000309CB59C3C5C5', message number 2507), the system shall report the result text 'Insufficient'. (rules SOAA-BR-049)
2. GIVEN The calendar check finds the date does not contain enough data for the format WHEN The date is checked THEN The result shows message number 2507 and the result text 'Insufficient', with a non-zero severity (SOAA-C04-AC-07; SOAA-BR-049)

### Requirement 5: SOAA-REQ-F-049 (business rule)

**Business need (SOAA-C04-N-03):** The system shall explain an invalid date with the matching reason: 'Insufficient' (message 2507), 'Invalid Era ' (message 2509), 'Unsupp. Range ' (message 2513), 'Invalid month ', 'Bad Pic String ', 'Nonnumeric data' or 'YearInEra is 0 '. Any other failure is reported as 'Date is invalid'.

**As built today:** When the calendar service reports an invalid era (feedback X'000309CD59C3C5C5', message number 2509), the system shall report the result text 'Invalid Era '.

#### Acceptance criteria

1. When the calendar service reports an invalid era (feedback X'000309CD59C3C5C5', message number 2509), the system shall report the result text 'Invalid Era '. (rules SOAA-BR-050)
2. GIVEN The calendar check finds an invalid era WHEN The date is checked THEN The result shows message number 2509 and the result text 'Invalid Era ' (SOAA-C04-AC-08; SOAA-BR-050)

### Requirement 6: SOAA-REQ-F-050 (legacy interaction)

**Business need (SOAA-C04-N-03):** The system shall explain an invalid date with the matching reason: 'Insufficient' (message 2507), 'Invalid Era ' (message 2509), 'Unsupp. Range ' (message 2513), 'Invalid month ', 'Bad Pic String ', 'Nonnumeric data' or 'YearInEra is 0 '. Any other failure is reported as 'Date is invalid'.

**As built today:** When the date-conversion service reports the date is outside the supported range (feedback X'000309D159C3C5C5', message number 2513), the system shall set the result text in its returned message to 'Unsupp. Range ' (no current caller reads this text).

#### Acceptance criteria

1. When the date-conversion service reports the date is outside the supported range (feedback X'000309D159C3C5C5', message number 2513), the system shall set the result text in its returned message to 'Unsupp. Range ' (no current caller reads this text). (rules SOAA-BR-051)
2. GIVEN The calendar check finds the date outside the supported range WHEN The date is checked THEN The result shows message number 2513 and the result text 'Unsupp. Range ' (SOAA-C04-AC-09; SOAA-BR-051)

### Requirement 7: SOAA-REQ-F-051 (legacy interaction)

**Business need (SOAA-C04-N-03):** The system shall explain an invalid date with the matching reason: 'Insufficient' (message 2507), 'Invalid Era ' (message 2509), 'Unsupp. Range ' (message 2513), 'Invalid month ', 'Bad Pic String ', 'Nonnumeric data' or 'YearInEra is 0 '. Any other failure is reported as 'Date is invalid'.

**As built today:** When the date-conversion service reports an invalid month (feedback X'000309D559C3C5C5'), the system shall set the result text in its returned message to 'Invalid month ' (no current caller reads this text).

#### Acceptance criteria

1. When the date-conversion service reports an invalid month (feedback X'000309D559C3C5C5'), the system shall set the result text in its returned message to 'Invalid month ' (no current caller reads this text). (rules SOAA-BR-052)
2. GIVEN The calendar check finds an invalid month WHEN The date is checked THEN The result text is 'Invalid month ' (SOAA-C04-AC-10; SOAA-BR-052)

### Requirement 8: SOAA-REQ-F-052 (legacy interaction)

**Business need (SOAA-C04-N-03):** The system shall explain an invalid date with the matching reason: 'Insufficient' (message 2507), 'Invalid Era ' (message 2509), 'Unsupp. Range ' (message 2513), 'Invalid month ', 'Bad Pic String ', 'Nonnumeric data' or 'YearInEra is 0 '. Any other failure is reported as 'Date is invalid'.

**As built today:** When the date-conversion service reports a bad format mask (feedback X'000309D659C3C5C5'), the system shall set the result text in its returned message to 'Bad Pic String ' (no current caller reads this text).

#### Acceptance criteria

1. When the date-conversion service reports a bad format mask (feedback X'000309D659C3C5C5'), the system shall set the result text in its returned message to 'Bad Pic String ' (no current caller reads this text). (rules SOAA-BR-053)
2. GIVEN The calendar check finds the format mask is bad WHEN The date is checked THEN The result text is 'Bad Pic String ' (SOAA-C04-AC-11; SOAA-BR-053)

### Requirement 9: SOAA-REQ-F-053 (legacy interaction)

**Business need (SOAA-C04-N-03):** The system shall explain an invalid date with the matching reason: 'Insufficient' (message 2507), 'Invalid Era ' (message 2509), 'Unsupp. Range ' (message 2513), 'Invalid month ', 'Bad Pic String ', 'Nonnumeric data' or 'YearInEra is 0 '. Any other failure is reported as 'Date is invalid'.

**As built today:** When the date-conversion service reports non-numeric date data (feedback X'000309D859C3C5C5'), the system shall set the result text in its returned message to 'Nonnumeric data' (no current caller reads this text).

#### Acceptance criteria

1. When the date-conversion service reports non-numeric date data (feedback X'000309D859C3C5C5'), the system shall set the result text in its returned message to 'Nonnumeric data' (no current caller reads this text). (rules SOAA-BR-054)
2. GIVEN The calendar check finds non-numeric date data WHEN The date is checked THEN The result text is 'Nonnumeric data' (SOAA-C04-AC-12; SOAA-BR-054)

### Requirement 10: SOAA-REQ-F-054 (legacy interaction)

**Business need (SOAA-C04-N-03):** The system shall explain an invalid date with the matching reason: 'Insufficient' (message 2507), 'Invalid Era ' (message 2509), 'Unsupp. Range ' (message 2513), 'Invalid month ', 'Bad Pic String ', 'Nonnumeric data' or 'YearInEra is 0 '. Any other failure is reported as 'Date is invalid'.

**As built today:** When the date-conversion service reports a year-in-era of zero (feedback X'000309D959C3C5C5'), the system shall set the result text in its returned message to 'YearInEra is 0 ' (no current caller reads this text).

#### Acceptance criteria

1. When the date-conversion service reports a year-in-era of zero (feedback X'000309D959C3C5C5'), the system shall set the result text in its returned message to 'YearInEra is 0 ' (no current caller reads this text). (rules SOAA-BR-055)
2. GIVEN The calendar check finds a year-in-era of zero WHEN The date is checked THEN The result text is 'YearInEra is 0 ' (SOAA-C04-AC-13; SOAA-BR-055)

### Requirement 11: SOAA-REQ-F-055 (business rule)

**Business need (SOAA-C04-N-03):** The system shall explain an invalid date with the matching reason: 'Insufficient' (message 2507), 'Invalid Era ' (message 2509), 'Unsupp. Range ' (message 2513), 'Invalid month ', 'Bad Pic String ', 'Nonnumeric data' or 'YearInEra is 0 '. Any other failure is reported as 'Date is invalid'.

**As built today:** If the calendar service's feedback matches none of the recognised outcomes (valid, insufficient data, bad date value, invalid era, unsupported range, invalid month, bad mask, non-numeric data, year-in-era zero), then the system shall report the result text 'Date is invalid'.

#### Acceptance criteria

1. If the calendar service's feedback matches none of the recognised outcomes (valid, insufficient data, bad date value, invalid era, unsupported range, invalid month, bad mask, non-numeric data, year-in-era zero), then the system shall report the result text 'Date is invalid'. (rules SOAA-BR-056)
2. GIVEN calendar service feedback: any condition not in the recognised list WHEN the Date Validation Service processes these inputs THEN Result text is 'Date is invalid'. (SOAA-C04-AC-05; SOAA-BR-056)

## Screens and components

No screens: it runs as service. Also in its journeys, with nothing of this capability: Home (S-HOME), Transaction reports (S-TRANSACTION-REPORTS).

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| SOAA-BR-046 | Return date validation message to caller | design note | THE Date Validation Service SHALL check the 10-character date it is given against the 10-character date mask it is given, using the system calendar service (CEEDAYS), and return a freshly built 80-character result message to the calling program on every call. | medium | app/cbl/CSUTLDTC.cbl:42-57, app/cbl/CSUTLDTC.cbl:83-102, app/cbl/CSUTLDTC.cbl:105-124, app/cbl/COTRN02C.cbl:62-69 |
| SOAA-BR-047 | Return date validation message to caller | legacy interaction | THE Date Validation Service SHALL lay out the result message as the 4-digit severity, 'Mesg Code:' and the 4-digit message number, the 15-character result text, 'TstDate:' and the date tested, then 'Mask used:' and the mask. | medium | app/cbl/CSUTLDTC.cbl:42-57, app/cbl/CSUTLDTC.cbl:83-102, app/cbl/CSUTLDTC.cbl:105-124, app/cbl/COTRN02C.cbl:62-69 |
| SOAA-BR-048 | Return date validation message to caller | design note | THE Date Validation Service SHALL also hand the severity back to the caller as the program's return code, so zero means the date is valid. | medium | app/cbl/CSUTLDTC.cbl:42-57, app/cbl/CSUTLDTC.cbl:83-102, app/cbl/CSUTLDTC.cbl:105-124, app/cbl/COTRN02C.cbl:62-69 |
| SOAA-BR-049 | Report insufficient date data | business rule | WHEN the calendar service reports that the date does not contain enough data for the mask (feedback X'000309CB59C3C5C5', message number 2507), THE Date Validation Service SHALL report the result text 'Insufficient'. | medium | app/cbl/CSUTLDTC.cbl:63, app/cbl/CSUTLDTC.cbl:131-132 |
| SOAA-BR-050 | Report invalid era | business rule | WHEN the calendar service reports an invalid era (feedback X'000309CD59C3C5C5', message number 2509), THE Date Validation Service SHALL report the result text 'Invalid Era '. | medium | app/cbl/CSUTLDTC.cbl:65, app/cbl/CSUTLDTC.cbl:135-136 |
| SOAA-BR-051 | Report unsupported date range | legacy interaction | WHEN the date-conversion service reports the date is outside the supported range (feedback X'000309D159C3C5C5', message number 2513), THE Date Validation Utility SHALL set the result text in its returned message to 'Unsupp. Range '; no current caller reads this text. | medium | app/cbl/CSUTLDTC.cbl:66, app/cbl/CSUTLDTC.cbl:137-138, app/cbl/COTRN02C.cbl:397-400 |
| SOAA-BR-052 | Report invalid month | legacy interaction | WHEN the date-conversion service reports an invalid month (feedback X'000309D559C3C5C5'), THE Date Validation Utility SHALL set the result text in its returned message to 'Invalid month '; no current caller reads this text. | medium | app/cbl/CSUTLDTC.cbl:67, app/cbl/CSUTLDTC.cbl:139-140, app/cbl/COTRN02C.cbl:397-400 |
| SOAA-BR-053 | Report bad format mask | legacy interaction | WHEN the date-conversion service reports a bad format mask (feedback X'000309D659C3C5C5'), THE Date Validation Utility SHALL set the result text in its returned message to 'Bad Pic String '; no current caller reads this text. | medium | app/cbl/CSUTLDTC.cbl:68, app/cbl/CSUTLDTC.cbl:141-142, app/cbl/CORPT00C.cbl:396-399 |
| SOAA-BR-054 | Report non-numeric date data | legacy interaction | WHEN the date-conversion service reports non-numeric date data (feedback X'000309D859C3C5C5'), THE Date Validation Utility SHALL set the result text in its returned message to 'Nonnumeric data'; no current caller reads this text. | medium | app/cbl/CSUTLDTC.cbl:69, app/cbl/CSUTLDTC.cbl:143-144, app/cbl/CORPT00C.cbl:396-399 |
| SOAA-BR-055 | Report zero year in era | legacy interaction | WHEN the date-conversion service reports a year-in-era of zero (feedback X'000309D959C3C5C5'), THE Date Validation Utility SHALL set the result text in its returned message to 'YearInEra is 0 '; no current caller reads this text. | medium | app/cbl/CSUTLDTC.cbl:70, app/cbl/CSUTLDTC.cbl:145-146, app/cbl/COTRN02C.cbl:397-400 |
| SOAA-BR-056 | Report date as generally invalid | business rule | WHEN the calendar service's feedback matches none of the recognised outcomes (valid, insufficient data, bad date value, invalid era, unsupported range, invalid month, bad mask, non-numeric data, year-in-era zero), THE Date Validation Service SHALL report the result text 'Date is invalid'. | medium | app/cbl/CSUTLDTC.cbl:60-70, app/cbl/CSUTLDTC.cbl:128-149 |

### Worked examples

- SOAA-BR-046: date = 2024-03-15; mask = YYYY-MM-DD → The caller receives a result message reading 'Date is valid' with severity '0000'.
- SOAA-BR-046: date = 2024-02-30; mask = YYYY-MM-DD → The caller receives a result message with a non-zero severity and 'Datevalue error'.
- SOAA-BR-048: date = 2024-03-15; mask = YYYY-MM-DD → Return code is 0.
- SOAA-BR-048: date = 2024-13-01; mask = YYYY-MM-DD → Return code is the non-zero severity the calendar service reported (for example 3).
- SOAA-BR-051: date conversion feedback = unsupported range (X'000309D159C3C5C5') → Result text is 'Unsupp. Range '; the calling screen checks only severity and message number 2513
- SOAA-BR-052: date = 2024-13-01; date conversion feedback = invalid month (X'000309D559C3C5C5') → Result text is 'Invalid month '
- SOAA-BR-054: date = 2024-AB-01; date conversion feedback = non-numeric data (X'000309D859C3C5C5') → Result text is 'Nonnumeric data'
- SOAA-BR-055: date conversion feedback = year in era is zero (X'000309D959C3C5C5') → Result text is 'YearInEra is 0 '
- SOAA-BR-056: calendar service feedback = any condition not in the recognised list → Result text is 'Date is invalid'.

## Decision tables

#### Calendar service feedback to result text

| Calendar service feedback | Result text | Rule |
|---|---|---|
| X'000309CB59C3C5C5' (2507, insufficient data) | 'Insufficient' | SOAA-BR-049 |
| X'000309CD59C3C5C5' (2509, invalid era) | 'Invalid Era ' | SOAA-BR-050 |
| X'000309D159C3C5C5' (2513, unsupported range) | 'Unsupp. Range ' | SOAA-BR-051 |
| X'000309D559C3C5C5' (invalid month) | 'Invalid month ' | SOAA-BR-052 |
| X'000309D659C3C5C5' (bad mask) | 'Bad Pic String ' | SOAA-BR-053 |
| X'000309D859C3C5C5' (non-numeric data) | 'Nonnumeric data' | SOAA-BR-054 |
| X'000309D959C3C5C5' (year-in-era zero) | 'YearInEra is 0 ' | SOAA-BR-055 |
| Any unrecognised feedback | 'Date is invalid' | SOAA-BR-056 |
| Valid date | **Gap:** R54 names 'valid' as a recognised outcome, but no rule gives the result text returned for a valid date. | |
| Bad date value | **Gap:** R54 names 'bad date value' as a recognised outcome, but no rule gives its feedback code or result text. | |


## Design notes

- SOAA-BR-046: A stateless date-validation function or library: given a date string and a format (for example 'YYYY-MM-DD'), it parses the date with the platform's calendar library and builds a new result on every call, keeping nothing between calls.
- SOAA-BR-048: Return the severity as a structured value next to the message, for example a valid flag or result code where zero means valid, so callers test that value instead of parsing the text.

## Open questions

None.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (13 in all).
