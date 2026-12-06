# Design: List the card master (UP-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Produces an operations listing of every card on the card master, in card-number order, showing each card's full details. It is for operations staff checking the content of the card master. It must never skip or repeat a card, and must stop with a clear error rather than produce a partial listing silently; because it prints the security code (CVV), its output must be treated as sensitive.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

#### CVACT02Y

File record of CBACT02C. Source: `app/cpy/CVACT02Y.cpy`.

Record `CARD-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| CARD-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| CARD-CVV-CD |  | 9(03) | unsigned integer, 3 digits (zoned decimal) | int | INTEGER |  |
| CARD-EMBOSSED-NAME |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CARD-EXPIRAION-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CARD-ACTIVE-STATUS |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| FILLER |  | X(59) | text, 59 characters | string | VARCHAR(59) |  |


## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-005 | Read the card master in shared mode | design note | THE Card Master Listing Run SHALL run the card master reading program (CBACT02C) with no parameters against the card master (AWS.M2.CARDDEMO.CARDDATA.VSAM.KSDS), opened read-only and shared with other users, and send each card record it reads to the job's print output. | medium | app/jcl/READCARD.jcl:22-28, app/cbl/CBACT02C.cbl:71-85, app/cbl/CBACT02C.cbl:118-120 |
| UP-BR-006 | Card master full-file listing in card-number order | formatting | THE card listing job (CBACT02C) SHALL print 'START OF EXECUTION OF PROGRAM CBACT02C' before reading the card file and 'END OF EXECUTION OF PROGRAM CBACT02C' after closing it. | high | app/cbl/CBACT02C.cbl:29-33, app/cbl/CBACT02C.cbl:70-87, app/cbl/CBACT02C.cbl:92-108, app/cpy/CVACT02Y.cpy:4-11 |
| UP-BR-007 | List every card record in sequence | formatting | THE card listing job SHALL read the card master file from start to end in ascending card-number order and print each card record exactly once, stopping when the end of the file is reached and then closing the file. | high | app/cbl/CBACT02C.cbl:29-33, app/cbl/CBACT02C.cbl:70-87, app/cbl/CBACT02C.cbl:92-108, app/cpy/CVACT02Y.cpy:4-11 |
| UP-BR-008 | List every card record in sequence | business rule | THE card listing job SHALL print each card record in full, including the card number, account number, security code (CVV), embossed name, expiry date and active status, to the job output. | high | app/cbl/CBACT02C.cbl:29-33, app/cbl/CBACT02C.cbl:70-87, app/cbl/CBACT02C.cbl:92-108, app/cpy/CVACT02Y.cpy:4-11 |
| UP-BR-009 | File status handling: end-of-file ends normally, any other I/O failure abends with code 999 | error handling | WHEN reading the card file returns status '10' (end of file), THE card listing job SHALL stop reading, close the file and end normally. | medium | app/cbl/CBACT02C.cbl:92-116, app/cbl/CBACT02C.cbl:118-152, app/cbl/CBACT02C.cbl:154-158, app/cbl/CBACT02C.cbl:161-174 |
| UP-BR-010 | File status handling: end-of-file ends normally, any other I/O failure abends with code 999 | error handling | WHEN opening, reading or closing the card file returns any status other than '00' (and, for a read, other than '10'), THE card listing job SHALL print 'ERROR OPENING CARDFILE', 'ERROR READING CARDFILE' or 'ERROR CLOSING CARDFILE', print the file status, print 'ABENDING PROGRAM' and abend with code 999, processing no further records. | medium | app/cbl/CBACT02C.cbl:92-116, app/cbl/CBACT02C.cbl:118-152, app/cbl/CBACT02C.cbl:154-158, app/cbl/CBACT02C.cbl:161-174 |
| UP-BR-011 | File status handling: end-of-file ends normally, any other I/O failure abends with code 999 | formatting | WHEN a failing file status is numeric and does not start with '9', THE card listing job SHALL print it after 'FILE STATUS IS: NNNN' as four digits with two leading zeros; otherwise it SHALL print the first status character followed by the second byte's binary value as three digits. | medium | app/cbl/CBACT02C.cbl:92-116, app/cbl/CBACT02C.cbl:118-152, app/cbl/CBACT02C.cbl:154-158, app/cbl/CBACT02C.cbl:161-174 |

### Worked examples

- UP-BR-005: card master = 10 card records → The job output shows 'START OF EXECUTION OF PROGRAM CBACT02C', the 10 card records, and 'END OF EXECUTION OF PROGRAM CBACT02C'; the card master is unchanged.
- UP-BR-006: card file = opens and closes normally → The job log starts with 'START OF EXECUTION OF PROGRAM CBACT02C' and ends with 'END OF EXECUTION OF PROGRAM CBACT02C'.
- UP-BR-007: card numbers on file = 4000000000000003, 4000000000000001, 4000000000000002 → Three records are printed, for 4000000000000001, 4000000000000002 and 4000000000000003 in that order.
- UP-BR-007: card master file = empty → No card records are printed; only the start and end messages appear.
- UP-BR-008: card number = 4000000000000001; CVV = 123; expiry date = 2027-05-31 → The printed line contains 4000000000000001, 123 and 2027-05-31 in clear.
- UP-BR-009: card file read status = 10 → Reading stops, the file is closed and 'END OF EXECUTION OF PROGRAM CBACT02C' is printed.

## Decision tables

#### Card file status handling

| File operation | File status | Job action | Rule |
|---|---|---|---|
| Read | '10' (end of file) | Stop reading, close the file and end normally | UP-BR-009 |
| Open | Other than '00' | Print 'ERROR OPENING CARDFILE', the file status and 'ABENDING PROGRAM'; abend with code 999 | UP-BR-010 |
| Read | Other than '00' or '10' | Print 'ERROR READING CARDFILE', the file status and 'ABENDING PROGRAM'; abend with code 999 | UP-BR-010 |
| Close | Other than '00' | Print 'ERROR CLOSING CARDFILE', the file status and 'ABENDING PROGRAM'; abend with code 999 | UP-BR-010 |


## Design notes

- UP-BR-005: An on-demand or scheduled read-only report over the card store, run without parameters; it must not lock cards against online use, and its output (which includes CVVs) goes to a restricted report destination.

## Open questions

- SME-012: Please confirm the card listing behaviour: the job reads the card store from start to end and shows every card record (card number, account and cardholder details) until there are no more cards. (Business analyst) On UP-BR-008.
- DEF-090: Confirm this is deliberate: Every card's full number, CVV and expiry date are printed in clear to the job output, which conflicts with card-data handling rules; the program's stated purpose is to print the card file, so it appears intended. (Subject-matter expert) On UP-BR-008.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (11 in all).