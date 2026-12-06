# Design: Convert a date between compact and dashed formats (UP-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Converts a date between the compact form YYYYMMDD and the dashed form YYYY-MM-DD for other parts of the application. It serves programs that exchange dates in different formats. It must never convert a request whose date types are unknown or contradictory, and must not touch any part of the caller's output beyond the converted date.

Runs as scheduled job.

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