# List the card cross-reference (UP-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Programs not in a business function · Unassigned-Programs · runs as scheduled job · risk medium

## Introduction

Produces an operations listing of every card cross-reference entry, in card-number order, showing which account and customer each card belongs to. It is for operations staff checking card ownership links. It must list every entry unchanged and fail clearly, not silently, if the cross-reference cannot be read.

**User story:** As an operations user, I want a listing of every card cross-reference record in card-number order, so that I can see which account and customer each card belongs to.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C03-N-01**: The system shall let operations produce a listing of every card-to-account-and-customer link, in ascending card-number order, without filtering or changing any entry. (restates UP-REQ-F-011, UP-REQ-F-012)
- **UP-C03-N-02**: The system shall print each link in the listing twice, one line straight after the other, as the current listing does. (restates UP-REQ-F-013)
- **UP-C03-N-03**: The system shall mark the start and end of each listing run with 'START OF EXECUTION OF PROGRAM CBACT03C' and 'END OF EXECUTION OF PROGRAM CBACT03C'. (restates UP-REQ-F-014)
- **UP-C03-N-04**: The system shall stop the listing with a failure (code 999) and report 'ERROR OPENING XREFFILE', 'ERROR READING XREFFILE' or 'ERROR CLOSING XREFFILE' with the failing status and then 'ABENDING PROGRAM' when the cross-reference cannot be opened, read or closed. (restates UP-REQ-F-015)

## Requirements

### Requirement 1: UP-REQ-F-011 (design note)

**Business need (UP-C03-N-01):** The system shall let operations produce a listing of every card-to-account-and-customer link, in ascending card-number order, without filtering or changing any entry.

**As built today:** The system shall run the cross-reference listing program (CBACT03C) against the card cross-reference master file (AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS), shared with other jobs for reading only, and send the program's messages and printed output to the job's output listing.

#### Acceptance criteria

1. The system shall run the cross-reference listing program (CBACT03C) against the card cross-reference master file (AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS), shared with other jobs for reading only, and send the program's messages and printed output to the job's output listing. (rules UP-BR-012)
2. GIVEN job submitted: READXREF; cross-reference master: AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS WHEN the Card Cross-Reference Reading Run (job READXREF) processes these inputs THEN CBACT03C runs, reads the cross-reference master without locking out other readers, and its messages appear in the job's output listing (UP-C03-AC-01; UP-BR-012)

### Requirement 2: UP-REQ-F-012 (design note)

**Business need (UP-C03-N-01):** The system shall let operations produce a listing of every card-to-account-and-customer link, in ascending card-number order, without filtering or changing any entry.

**As built today:** When the cross-reference listing job runs, the system shall read every card cross-reference record in ascending card-number order, without filtering or changing any record, and stop at end of file.

#### Acceptance criteria

1. When the cross-reference listing job runs, the system shall read every card cross-reference record in ascending card-number order, without filtering or changing any record, and stop at end of file. (rules UP-BR-013)
2. GIVEN cross-reference records: cards 4222222222222222 and 4111111111111111 WHEN the Card Cross-Reference Listing processes these inputs THEN card 4111111111111111 is read first, then 4222222222222222, then the listing ends (UP-C03-AC-02; UP-BR-013)

### Requirement 3: UP-REQ-F-013 (formatting)

**Business need (UP-C03-N-02):** The system shall print each link in the listing twice, one line straight after the other, as the current listing does.

**As built today:** When a cross-reference record is read successfully, the system shall print the record twice, one line straight after the other.

#### Acceptance criteria

1. When a cross-reference record is read successfully, the system shall print the record twice, one line straight after the other. (rules UP-BR-014)
2. GIVEN records in file: 2 WHEN the Card Cross-Reference Listing processes these inputs THEN 4 record lines are printed, each record twice in a row (UP-C03-AC-03; UP-BR-014)
3. GIVEN records in file: 0 WHEN the Card Cross-Reference Listing processes these inputs THEN no record lines are printed (UP-C03-AC-04; UP-BR-014)

### Requirement 4: UP-REQ-F-014 (formatting)

**Business need (UP-C03-N-03):** The system shall mark the start and end of each listing run with 'START OF EXECUTION OF PROGRAM CBACT03C' and 'END OF EXECUTION OF PROGRAM CBACT03C'.

**As built today:** The system shall print 'START OF EXECUTION OF PROGRAM CBACT03C' before the records and 'END OF EXECUTION OF PROGRAM CBACT03C' after them.

#### Acceptance criteria

1. The system shall print 'START OF EXECUTION OF PROGRAM CBACT03C' before the records and 'END OF EXECUTION OF PROGRAM CBACT03C' after them. (rules UP-BR-015)
2. GIVEN records in file: 1 WHEN the Card Cross-Reference Listing processes these inputs THEN the output is 'START OF EXECUTION OF PROGRAM CBACT03C', the record twice, then 'END OF EXECUTION OF PROGRAM CBACT03C' (UP-C03-AC-05; UP-BR-015)

### Requirement 5: UP-REQ-F-015 (error handling)

**Business need (UP-C03-N-04):** The system shall stop the listing with a failure (code 999) and report 'ERROR OPENING XREFFILE', 'ERROR READING XREFFILE' or 'ERROR CLOSING XREFFILE' with the failing status and then 'ABENDING PROGRAM' when the cross-reference cannot be opened, read or closed.

**As built today:** If the cross-reference file cannot be opened, read (any status other than '00' or end of file '10') or closed, then the system shall print 'ERROR OPENING XREFFILE', 'ERROR READING XREFFILE' or 'ERROR CLOSING XREFFILE' with the file status, then 'ABENDING PROGRAM', and end abnormally with code 999.

#### Acceptance criteria

1. If the cross-reference file cannot be opened, read (any status other than '00' or end of file '10') or closed, then the system shall print 'ERROR OPENING XREFFILE', 'ERROR READING XREFFILE' or 'ERROR CLOSING XREFFILE' with the file status, then 'ABENDING PROGRAM', and end abnormally with code 999. (rules UP-BR-016)
2. GIVEN read file status: 10 WHEN the Card Cross-Reference Listing processes these inputs THEN normal end of file; no error (UP-C03-AC-06; UP-BR-016)

## Screens and components

No screens: it runs as scheduled job.

## Data models

#### CVACT03Y

File record of CBACT03C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |


## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-012 | Read the card cross-reference master | design note | THE Card Cross-Reference Reading Run (job READXREF) SHALL run the cross-reference listing program (CBACT03C) against the card cross-reference master file (AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS), shared with other jobs for reading only, and send the program's messages and printed output to the job's output listing. | medium | app/jcl/READXREF.jcl:22-28, app/cbl/CBACT03C.cbl:29-31, app/cbl/CBACT03C.cbl:72 |
| UP-BR-013 | List cross-reference records until end | design note | WHEN the cross-reference listing job runs, THE Card Cross-Reference Listing SHALL read every card cross-reference record in ascending card-number order, without filtering or changing any record, and stop at end of file. | high | app/cbl/CBACT03C.cbl:29-33, app/cbl/CBACT03C.cbl:70-87, app/cbl/CBACT03C.cbl:92-116, app/cbl/CBACT03C.cbl:118-152 |
| UP-BR-014 | List cross-reference records until end | formatting | WHEN a cross-reference record is read successfully, THE Card Cross-Reference Listing SHALL print the record twice, one line straight after the other (once when it is read and once more in the main loop). | high | app/cbl/CBACT03C.cbl:29-33, app/cbl/CBACT03C.cbl:70-87, app/cbl/CBACT03C.cbl:92-116, app/cbl/CBACT03C.cbl:118-152 |
| UP-BR-015 | List cross-reference records until end | formatting | THE Card Cross-Reference Listing SHALL print 'START OF EXECUTION OF PROGRAM CBACT03C' before the records and 'END OF EXECUTION OF PROGRAM CBACT03C' after them. | high | app/cbl/CBACT03C.cbl:29-33, app/cbl/CBACT03C.cbl:70-87, app/cbl/CBACT03C.cbl:92-116, app/cbl/CBACT03C.cbl:118-152 |
| UP-BR-016 | List cross-reference records until end | error handling | WHEN the cross-reference file cannot be opened, read (any status other than '00' or end of file '10') or closed, THE Card Cross-Reference Listing SHALL print 'ERROR OPENING XREFFILE', 'ERROR READING XREFFILE' or 'ERROR CLOSING XREFFILE' with the file status, then 'ABENDING PROGRAM', and end abnormally with code 999. | high | app/cbl/CBACT03C.cbl:29-33, app/cbl/CBACT03C.cbl:70-87, app/cbl/CBACT03C.cbl:92-116, app/cbl/CBACT03C.cbl:118-152 |

### Worked examples

- UP-BR-012: job submitted = READXREF; cross-reference master = AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS → CBACT03C runs, reads the cross-reference master without locking out other readers, and its messages appear in the job's output listing
- UP-BR-013: cross-reference records = cards 4222222222222222 and 4111111111111111 → card 4111111111111111 is read first, then 4222222222222222, then the listing ends
- UP-BR-014: records in file = 2 → 4 record lines are printed, each record twice in a row
- UP-BR-014: records in file = 0 → no record lines are printed
- UP-BR-015: records in file = 1 → the output is 'START OF EXECUTION OF PROGRAM CBACT03C', the record twice, then 'END OF EXECUTION OF PROGRAM CBACT03C'
- UP-BR-016: read file status = 10 → normal end of file; no error

## Decision tables

None.

## Design notes

- UP-BR-012: An on-demand or scheduled read-only report over the card cross-reference store that does not block other readers; messages and rows go to the job's report output.
- UP-BR-013: A full sequential scan of the cross-reference ordered by card number (an ordered query or keyed range read), with no filter and no updates.

## Open questions

- SME-013: The card cross-reference listing shows each record twice. Should the new listing show each record once? (Batch operations team) On UP-BR-016.
- DEF-099: Is this intended? Every record is printed twice: once inside the read routine and once in the main loop. This looks like a debugging print that was left in. (Subject-matter expert) On UP-BR-014, UP-BR-016.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (6 in all).
