# Feature specification: List the card cross-reference

**Feature:** UP-C03 · Unassigned-Programs · Programs not in a business function

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (UP-C03)

As an operations user, I want a listing of every card cross-reference record in card-number order, so that I can see which account and customer each card belongs to.

Produces an operations listing of every card cross-reference entry, in card-number order, showing which account and customer each card belongs to. It is for operations staff checking card ownership links. It must list every entry unchanged and fail clearly, not silently, if the cross-reference cannot be read.

**Acceptance scenarios:**

1. **Given** job submitted: READXREF; cross-reference master: AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS, **when** the Card Cross-Reference Reading Run (job READXREF) processes these inputs, **then** CBACT03C runs, reads the cross-reference master without locking out other readers, and its messages appear in the job's output listing (UP-C03-AC-01)
2. **Given** cross-reference records: cards 4222222222222222 and 4111111111111111, **when** the Card Cross-Reference Listing processes these inputs, **then** card 4111111111111111 is read first, then 4222222222222222, then the listing ends (UP-C03-AC-02)
3. **Given** records in file: 2, **when** the Card Cross-Reference Listing processes these inputs, **then** 4 record lines are printed, each record twice in a row (UP-C03-AC-03)
4. **Given** records in file: 0, **when** the Card Cross-Reference Listing processes these inputs, **then** no record lines are printed (UP-C03-AC-04)
5. **Given** records in file: 1, **when** the Card Cross-Reference Listing processes these inputs, **then** the output is 'START OF EXECUTION OF PROGRAM CBACT03C', the record twice, then 'END OF EXECUTION OF PROGRAM CBACT03C' (UP-C03-AC-05)
6. **Given** read file status: 10, **when** the Card Cross-Reference Listing processes these inputs, **then** normal end of file; no error (UP-C03-AC-06)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C03-N-01**: The system shall let operations produce a listing of every card-to-account-and-customer link, in ascending card-number order, without filtering or changing any entry. (restates UP-REQ-F-011, UP-REQ-F-012)
- **UP-C03-N-02**: The system shall print each link in the listing twice, one line straight after the other, as the current listing does. (restates UP-REQ-F-013)
- **UP-C03-N-03**: The system shall mark the start and end of each listing run with 'START OF EXECUTION OF PROGRAM CBACT03C' and 'END OF EXECUTION OF PROGRAM CBACT03C'. (restates UP-REQ-F-014)
- **UP-C03-N-04**: The system shall stop the listing with a failure (code 999) and report 'ERROR OPENING XREFFILE', 'ERROR READING XREFFILE' or 'ERROR CLOSING XREFFILE' with the failing status and then 'ABENDING PROGRAM' when the cross-reference cannot be opened, read or closed. (restates UP-REQ-F-015)

## Requirements

### Functional requirements

- **UP-REQ-F-011** (design note): The system shall let operations produce a listing of every card-to-account-and-customer link, in ascending card-number order, without filtering or changing any entry. *As built today:* The system shall run the cross-reference listing program (CBACT03C) against the card cross-reference master file (AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS), shared with other jobs for reading only, and send the program's messages and printed output to the job's output listing. Rules: UP-BR-012.
- **UP-REQ-F-012** (design note): The system shall let operations produce a listing of every card-to-account-and-customer link, in ascending card-number order, without filtering or changing any entry. *As built today:* When the cross-reference listing job runs, the system shall read every card cross-reference record in ascending card-number order, without filtering or changing any record, and stop at end of file. Rules: UP-BR-013.
- **UP-REQ-F-013** (formatting): The system shall print each link in the listing twice, one line straight after the other, as the current listing does. *As built today:* When a cross-reference record is read successfully, the system shall print the record twice, one line straight after the other. Rules: UP-BR-014.
- **UP-REQ-F-014** (formatting): The system shall mark the start and end of each listing run with 'START OF EXECUTION OF PROGRAM CBACT03C' and 'END OF EXECUTION OF PROGRAM CBACT03C'. *As built today:* The system shall print 'START OF EXECUTION OF PROGRAM CBACT03C' before the records and 'END OF EXECUTION OF PROGRAM CBACT03C' after them. Rules: UP-BR-015.
- **UP-REQ-F-015** (error handling): The system shall stop the listing with a failure (code 999) and report 'ERROR OPENING XREFFILE', 'ERROR READING XREFFILE' or 'ERROR CLOSING XREFFILE' with the failing status and then 'ABENDING PROGRAM' when the cross-reference cannot be opened, read or closed. *As built today:* If the cross-reference file cannot be opened, read (any status other than '00' or end of file '10') or closed, then the system shall print 'ERROR OPENING XREFFILE', 'ERROR READING XREFFILE' or 'ERROR CLOSING XREFFILE' with the file status, then 'ABENDING PROGRAM', and end abnormally with code 999. Rules: UP-BR-016.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-012 | Read the card cross-reference master | design note | THE Card Cross-Reference Reading Run (job READXREF) SHALL run the cross-reference listing program (CBACT03C) against the card cross-reference master file (AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS), shared with other jobs for reading only, and send the program's messages and printed output to the job's output listing. | medium | app/jcl/READXREF.jcl:22-28, app/cbl/CBACT03C.cbl:29-31, app/cbl/CBACT03C.cbl:72 |
| UP-BR-013 | List cross-reference records until end | design note | WHEN the cross-reference listing job runs, THE Card Cross-Reference Listing SHALL read every card cross-reference record in ascending card-number order, without filtering or changing any record, and stop at end of file. | high | app/cbl/CBACT03C.cbl:29-33, app/cbl/CBACT03C.cbl:70-87, app/cbl/CBACT03C.cbl:92-116, app/cbl/CBACT03C.cbl:118-152 |
| UP-BR-014 | List cross-reference records until end | formatting | WHEN a cross-reference record is read successfully, THE Card Cross-Reference Listing SHALL print the record twice, one line straight after the other (once when it is read and once more in the main loop). | high | app/cbl/CBACT03C.cbl:29-33, app/cbl/CBACT03C.cbl:70-87, app/cbl/CBACT03C.cbl:92-116, app/cbl/CBACT03C.cbl:118-152 |
| UP-BR-015 | List cross-reference records until end | formatting | THE Card Cross-Reference Listing SHALL print 'START OF EXECUTION OF PROGRAM CBACT03C' before the records and 'END OF EXECUTION OF PROGRAM CBACT03C' after them. | high | app/cbl/CBACT03C.cbl:29-33, app/cbl/CBACT03C.cbl:70-87, app/cbl/CBACT03C.cbl:92-116, app/cbl/CBACT03C.cbl:118-152 |
| UP-BR-016 | List cross-reference records until end | error handling | WHEN the cross-reference file cannot be opened, read (any status other than '00' or end of file '10') or closed, THE Card Cross-Reference Listing SHALL print 'ERROR OPENING XREFFILE', 'ERROR READING XREFFILE' or 'ERROR CLOSING XREFFILE' with the file status, then 'ABENDING PROGRAM', and end abnormally with code 999. | high | app/cbl/CBACT03C.cbl:29-33, app/cbl/CBACT03C.cbl:70-87, app/cbl/CBACT03C.cbl:92-116, app/cbl/CBACT03C.cbl:118-152 |

### Key entities

- CVACT03Y (file record)

### Needs clarification

- SME-013: The card cross-reference listing shows each record twice. Should the new listing show each record once? (Batch operations team) On UP-BR-016.
- DEF-099: Is this intended? Every record is printed twice: once inside the read routine and once in the main loop. This looks like a debugging print that was left in. (Subject-matter expert) On UP-BR-014, UP-BR-016.

### Decision table gaps

None.
