# Convert a date between compact and dashed formats (UP-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Programs not in a business function · Unassigned-Programs · runs as scheduled job · risk low

## Introduction

Converts a date between the compact form YYYYMMDD and the dashed form YYYY-MM-DD for other parts of the application. It serves programs that exchange dates in different formats. It must never convert a request whose date types are unknown or contradictory, and must not touch any part of the caller's output beyond the converted date.

**User story:** As a calling program, I want to convert a date between YYYYMMDD and YYYY-MM-DD, so that dates can be passed in the format each part of the system expects.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C06-N-01**: The system shall convert a date from YYYYMMDD to YYYY-MM-DD, and from YYYY-MM-DD to YYYYMMDD, when asked with input type '1' or '2' respectively. (restates UP-REQ-F-032, UP-REQ-F-033)
- **UP-C06-N-02**: The system shall change only the converted date (10 characters for YYYY-MM-DD, 8 for YYYYMMDD) in the caller's 20-character output, leaving the rest as the caller set it. (restates UP-REQ-F-034)
- **UP-C06-N-03**: The system shall reject with 'INVALID INPUT', leaving the output unchanged and still returning normally (return code 0), any request whose input type is not '1' or '2', or whose output type contradicts its input type ('1' with output '2', '2' with output '1'). (restates UP-REQ-F-035, UP-REQ-F-036, UP-REQ-F-037)
- **UP-C06-N-04**: The system shall convert a date by character position only, without checking its separators, so a wrongly formatted input gives a wrongly formatted output rather than a rejection, as the current routine does. (restates UP-REQ-F-038, UP-REQ-F-039)

## Requirements

### Requirement 1: UP-REQ-F-032 (legacy interaction)

**Business need (UP-C06-N-01):** The system shall convert a date from YYYYMMDD to YYYY-MM-DD, and from YYYY-MM-DD to YYYYMMDD, when asked with input type '1' or '2' respectively.

**As built today:** When the input date type is '1' and the request passes validation, the system shall write the YYYYMMDD input date as YYYY-MM-DD in the first 10 characters of the output date (input characters 1-4, '-', 5-6, '-', 7-8) and return to the caller.

#### Acceptance criteria

1. When the input date type is '1' and the request passes validation, the system shall write the YYYYMMDD input date as YYYY-MM-DD in the first 10 characters of the output date (input characters 1-4, '-', 5-6, '-', 7-8) and return to the caller. (rules UP-BR-035)
2. GIVEN input type '1', output type '1' and input date '20261206' WHEN the conversion is requested THEN the first 10 characters of the output date are '2026-12-06' and control returns to the caller (UP-C06-AC-03; UP-BR-035)

### Requirement 2: UP-REQ-F-033 (legacy interaction)

**Business need (UP-C06-N-01):** The system shall convert a date from YYYYMMDD to YYYY-MM-DD, and from YYYY-MM-DD to YYYYMMDD, when asked with input type '1' or '2' respectively.

**As built today:** When the input date type is '2' and the request passes validation, the system shall write the YYYY-MM-DD input date as YYYYMMDD in the first 8 characters of the output date (input characters 1-4, 6-7, 9-10, dropping the separators) and return to the caller.

#### Acceptance criteria

1. When the input date type is '2' and the request passes validation, the system shall write the YYYY-MM-DD input date as YYYYMMDD in the first 8 characters of the output date (input characters 1-4, 6-7, 9-10, dropping the separators) and return to the caller. (rules UP-BR-036)
2. GIVEN input type '2', output type '2' and input date '2026-12-06' WHEN the conversion is requested THEN the first 8 characters of the output date are '20261206' and control returns to the caller (UP-C06-AC-04; UP-BR-036)

### Requirement 3: UP-REQ-F-034 (design note)

**Business need (UP-C06-N-02):** The system shall change only the converted date (10 characters for YYYY-MM-DD, 8 for YYYYMMDD) in the caller's 20-character output, leaving the rest as the caller set it.

**As built today:** The system shall leave the rest of the 20-character output date beyond the converted 10 (type '1') or 8 (type '2') characters as the caller set it.

#### Acceptance criteria

1. The system shall leave the rest of the 20-character output date beyond the converted 10 (type '1') or 8 (type '2') characters as the caller set it. (rules UP-BR-037)
2. GIVEN the caller's 20-character output date set to 20 'X' characters, input type '1', output type '1' and input date '20261206' WHEN the conversion is requested THEN the output date is '2026-12-06XXXXXXXXXX' (UP-C06-AC-05; UP-BR-037)
3. GIVEN the caller's 20-character output date set to 20 'X' characters, input type '2', output type '2' and input date '2026-12-06' WHEN the conversion is requested THEN the output date is '20261206XXXXXXXXXXXX' (UP-C06-AC-06; UP-BR-037)

### Requirement 4: UP-REQ-F-035 (legacy interaction)

**Business need (UP-C06-N-03):** The system shall reject with 'INVALID INPUT', leaving the output unchanged and still returning normally (return code 0), any request whose input type is not '1' or '2', or whose output type contradicts its input type ('1' with output '2', '2' with output '1').

**As built today:** If the input date type is anything other than '1' (YYYYMMDD) or '2' (YYYY-MM-DD), then the system shall reject the request with the error message 'INVALID INPUT', leave the output date unchanged and return to the caller normally (return code 0).

#### Acceptance criteria

1. If the input date type is anything other than '1' (YYYYMMDD) or '2' (YYYY-MM-DD), then the system shall reject the request with the error message 'INVALID INPUT', leave the output date unchanged and return to the caller normally (return code 0). (rules UP-BR-038)
2. GIVEN input type '3' and an output date set by the caller WHEN the conversion is requested THEN the error message is 'INVALID INPUT', the output date is unchanged and the routine returns with return code 0 (UP-C06-AC-07; UP-BR-038)

### Requirement 5: UP-REQ-F-036 (business rule)

**Business need (UP-C06-N-03):** The system shall reject with 'INVALID INPUT', leaving the output unchanged and still returning normally (return code 0), any request whose input type is not '1' or '2', or whose output type contradicts its input type ('1' with output '2', '2' with output '1').

**As built today:** If the input date type is '1' (YYYYMMDD) and the output type is '2', then the system shall reject the request with 'INVALID INPUT' and not write the output date.

#### Acceptance criteria

1. If the input date type is '1' (YYYYMMDD) and the output type is '2', then the system shall reject the request with 'INVALID INPUT' and not write the output date. (rules UP-BR-039)
2. GIVEN input date type: '1'; output type: '2' WHEN the date conversion routine processes these inputs THEN Error message 'INVALID INPUT'; output date not written (UP-C06-AC-01; UP-BR-039)

### Requirement 6: UP-REQ-F-037 (business rule)

**Business need (UP-C06-N-03):** The system shall reject with 'INVALID INPUT', leaving the output unchanged and still returning normally (return code 0), any request whose input type is not '1' or '2', or whose output type contradicts its input type ('1' with output '2', '2' with output '1').

**As built today:** If the input date type is '2' (YYYY-MM-DD) and the output type is '1', then the system shall reject the request with 'INVALID INPUT' and not write the output date.

#### Acceptance criteria

1. If the input date type is '2' (YYYY-MM-DD) and the output type is '1', then the system shall reject the request with 'INVALID INPUT' and not write the output date. (rules UP-BR-040)
2. GIVEN input date type: '2'; output type: '1' WHEN the date conversion routine processes these inputs THEN Error message 'INVALID INPUT'; output date not written (UP-C06-AC-02; UP-BR-040)

### Requirement 7: UP-REQ-F-038 (business rule)

**Business need (UP-C06-N-04):** The system shall convert a date by character position only, without checking its separators, so a wrongly formatted input gives a wrongly formatted output rather than a rejection, as the current routine does.

**As built today:** When the input date type is '1' and the input date has a dash in position 5, the system shall still convert it rather than reject it, giving a malformed output date.

#### Acceptance criteria

1. When the input date type is '1' and the input date has a dash in position 5, the system shall still convert it rather than reject it, giving a malformed output date. (rules UP-BR-041)
2. GIVEN input type '1', output type '1' and input date '2026-12-06' WHEN the conversion is requested THEN the request is not rejected and the first 10 characters of the output date are '2026--1-2-' (UP-C06-AC-08; UP-BR-041)

### Requirement 8: UP-REQ-F-039 (business rule)

**Business need (UP-C06-N-04):** The system shall convert a date by character position only, without checking its separators, so a wrongly formatted input gives a wrongly formatted output rather than a rejection, as the current routine does.

**As built today:** When the input date type is '2', the system shall convert whatever characters are in the input date without checking that it has dashes in positions 5 and 8.

#### Acceptance criteria

1. When the input date type is '2', the system shall convert whatever characters are in the input date without checking that it has dashes in positions 5 and 8. (rules UP-BR-042)
2. GIVEN input type '2', output type '2' and input date '2026/12/06' WHEN the conversion is requested THEN the request is not rejected and the first 8 characters of the output date are '20261206' (UP-C06-AC-09; UP-BR-042)

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-035 | Convert compact date to dashed format | legacy interaction | WHEN the input date type is '1' and the request passes validation, THE date conversion routine SHALL write the YYYYMMDD input date as YYYY-MM-DD in the first 10 characters of the output date (input characters 1-4, '-', 5-6, '-', 7-8) and return to the caller. | high | app/asm/COBDATFT.asm:40-45, app/asm/COBDATFT.asm:51-54, app/maclib/COCDATFT.mac:20-22, app/cbl/CBACT01C.cbl:223-233 |
| UP-BR-036 | Convert dashed date to compact format | legacy interaction | WHEN the input date type is '2' and the request passes validation, THE date conversion routine SHALL write the YYYY-MM-DD input date as YYYYMMDD in the first 8 characters of the output date (input characters 1-4, 6-7, 9-10, dropping the separators) and return to the caller. | high | app/asm/COBDATFT.asm:40-45, app/asm/COBDATFT.asm:51-54, app/maclib/COCDATFT.mac:20-22, app/cbl/CBACT01C.cbl:223-233 |
| UP-BR-037 | Date format conversion between YYYYMMDD and YYYY-MM-DD | design note | THE date conversion routine SHALL leave the rest of the 20-character output date beyond the converted 10 (type '1') or 8 (type '2') characters as the caller set it. | high | app/asm/COBDATFT.asm:40-45, app/asm/COBDATFT.asm:51-54, app/maclib/COCDATFT.mac:20-22, app/cbl/CBACT01C.cbl:223-233 |
| UP-BR-038 | Route request by input date format | legacy interaction | WHEN the input date type is anything other than '1' (YYYYMMDD) or '2' (YYYY-MM-DD), THE date conversion routine SHALL reject the request with the error message 'INVALID INPUT', leave the output date unchanged and return to the caller normally (return code 0). | high | app/asm/COBDATFT.asm:30-39, app/asm/COBDATFT.asm:46-50, app/asm/COBDATFT.asm:55-62, app/maclib/COCDATFT.mac:17-23 |
| UP-BR-039 | Validate compact date conversion request | business rule | WHEN the input date type is '1' (YYYYMMDD) and the output type is '2', THE date conversion routine SHALL reject the request with 'INVALID INPUT' and not write the output date; any other output type is accepted. | high | app/asm/COBDATFT.asm:30-39, app/asm/COBDATFT.asm:46-50, app/asm/COBDATFT.asm:55-62, app/maclib/COCDATFT.mac:17-23 |
| UP-BR-040 | Validate dashed date conversion request | business rule | WHEN the input date type is '2' (YYYY-MM-DD) and the output type is '1', THE date conversion routine SHALL reject the request with 'INVALID INPUT' and not write the output date; any other output type is accepted. | high | app/asm/COBDATFT.asm:30-39, app/asm/COBDATFT.asm:46-50, app/asm/COBDATFT.asm:55-62, app/maclib/COCDATFT.mac:17-23 |
| UP-BR-041 | Validate compact date conversion request | business rule | WHEN the input date type is '1' and the input date has a dash in position 5, THE date conversion routine SHALL still convert it rather than reject it, because its dash check compares 20 characters against a one-character '-' and never matches, giving a malformed output date. | high | app/asm/COBDATFT.asm:30-39, app/asm/COBDATFT.asm:46-50, app/asm/COBDATFT.asm:55-62, app/maclib/COCDATFT.mac:17-23 |
| UP-BR-042 | Validate dashed date conversion request | business rule | WHEN the input date type is '2', THE date conversion routine SHALL NOT check that the input date has dashes in positions 5 and 8 (that check is commented out), and converts whatever characters are there. | high | app/asm/COBDATFT.asm:30-39, app/asm/COBDATFT.asm:46-50, app/asm/COBDATFT.asm:55-62, app/maclib/COCDATFT.mac:17-23 |

### Worked examples

- UP-BR-038: input date type = ' ' (blank) → Error message 'INVALID INPUT'; output date not written
- UP-BR-039: input date type = '1'; output type = '2' → Error message 'INVALID INPUT'; output date not written
- UP-BR-040: input date type = '2'; output type = '1' → Error message 'INVALID INPUT'; output date not written

## Decision tables

#### Date conversion request routing

| Input date type | Output type | Routine result | Rule |
|---|---|---|---|
| '1' (YYYYMMDD) | '2' | Reject with 'INVALID INPUT'; output date not written | UP-BR-039 |
| '1' (YYYYMMDD) | Any other than '2' | Write YYYY-MM-DD in first 10 characters of output date | UP-BR-035 |
| '2' (YYYY-MM-DD) | '1' | Reject with 'INVALID INPUT'; output date not written | UP-BR-040 |
| '2' (YYYY-MM-DD) | Any other than '1' | Write YYYYMMDD in first 8 characters of output date | UP-BR-036 |
| Anything other than '1' or '2' | Any | Reject with 'INVALID INPUT'; output date unchanged; return code 0 | UP-BR-038 |


## Design notes

- UP-BR-037: Expose the conversion as a pure function returning only the converted date; where a fixed 20-character field must be kept for compatibility, write only its leading 10 or 8 characters.

## Open questions

- SME-084: Should the date conversion service reject malformed or impossible dates, such as a YYYY-MM-DD date without dashes in the right places, or a date like '20231399', instead of converting them as they are? (Business analyst / product owner, account data) On UP-BR-035, UP-BR-036, UP-BR-037, UP-BR-038, UP-BR-040, UP-BR-041, UP-BR-042.
- SME-085: What do the date conversion type codes '1' and '2' mean? Should the output type have to match the target format, and should a compact (YYYYMMDD) input that contains a dash be rejected? (Business analyst / product owner, account data) On UP-BR-040.
- DEF-031: Is this intended? The type '1' dash check (CLC COINPDT+4,=C'-') takes its length from COINPDT (20 bytes), so it compares 20 bytes with a 1-byte literal and effectively never matches: dashed dates are accepted under type '1' and produce malformed output. The error MVC likewise copies 38 bytes from the 13-byte literal 'INVALID INPUT', so the message carries trailing literal-pool bytes. The type '2' dash check is commented out on purpose. (Subject-matter expert) On UP-BR-038, UP-BR-040, UP-BR-041, UP-BR-042.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (9 in all).
