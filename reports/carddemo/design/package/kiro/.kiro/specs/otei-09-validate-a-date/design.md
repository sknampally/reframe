# Design: Validate a date (OTEI-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

A shared date check used when adding a transaction: given a date and a date format, it says whether the date is a real calendar date and, if not, why. It returns a result code and a readable message naming the reason. It must never report an impossible date as valid.

Runs as online. Journeys: J15.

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