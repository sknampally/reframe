# List the card master (UP-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Programs not in a business function · Unassigned-Programs · runs as scheduled job · risk high

## Introduction

Produces an operations listing of every card on the card master, in card-number order, showing each card's full details. It is for operations staff checking the content of the card master. It must never skip or repeat a card, and must stop with a clear error rather than produce a partial listing silently; because it prints the security code (CVV), its output must be treated as sensitive.

**User story:** As an operations user, I want a listing of every card record in card-number order, so that I can see the full content of the card master file.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C02-N-01**: The system shall let operations produce a listing of every card on file, each exactly once, in ascending card-number order, without changing any card. (restates UP-REQ-F-005, UP-REQ-F-007, UP-REQ-F-008)
- **UP-C02-N-02**: The system shall mark the start and end of each listing run with 'START OF EXECUTION OF PROGRAM CBACT02C' and 'END OF EXECUTION OF PROGRAM CBACT02C'. (restates UP-REQ-F-006)
- **UP-C02-N-03**: The system shall show each card in full in the listing: card number, account number, security code (CVV), embossed name, expiry date and active status. (restates UP-REQ-N-001)
- **UP-C02-N-04**: The system shall stop the listing with a failure (code 999) and report 'ERROR OPENING CARDFILE', 'ERROR READING CARDFILE' or 'ERROR CLOSING CARDFILE', the failing status and 'ABENDING PROGRAM' when the card master cannot be opened, read or closed, listing no further cards. (restates UP-REQ-F-009, UP-REQ-F-010)

## Requirements

### Requirement 1: UP-REQ-F-005 (design note)

**Business need (UP-C02-N-01):** The system shall let operations produce a listing of every card on file, each exactly once, in ascending card-number order, without changing any card.

**As built today:** The system shall run the card master reading program (CBACT02C) with no parameters against the card master (AWS.M2.CARDDEMO.CARDDATA.VSAM.KSDS), opened read-only and shared with other users, and send each card record it reads to the job's print output.

#### Acceptance criteria

1. The system shall run the card master reading program (CBACT02C) with no parameters against the card master (AWS.M2.CARDDEMO.CARDDATA.VSAM.KSDS), opened read-only and shared with other users, and send each card record it reads to the job's print output. (rules UP-BR-005)
2. GIVEN card master: 10 card records WHEN the Card Master Listing Run processes these inputs THEN The job output shows 'START OF EXECUTION OF PROGRAM CBACT02C', the 10 card records, and 'END OF EXECUTION OF PROGRAM CBACT02C'; the card master is unchanged. (UP-C02-AC-01; UP-BR-005)

### Requirement 2: UP-REQ-F-006 (formatting)

**Business need (UP-C02-N-02):** The system shall mark the start and end of each listing run with 'START OF EXECUTION OF PROGRAM CBACT02C' and 'END OF EXECUTION OF PROGRAM CBACT02C'.

**As built today:** The system shall print 'START OF EXECUTION OF PROGRAM CBACT02C' before reading the card file and 'END OF EXECUTION OF PROGRAM CBACT02C' after closing it.

#### Acceptance criteria

1. The system shall print 'START OF EXECUTION OF PROGRAM CBACT02C' before reading the card file and 'END OF EXECUTION OF PROGRAM CBACT02C' after closing it. (rules UP-BR-006)
2. GIVEN card file: opens and closes normally WHEN the card listing job (CBACT02C) processes these inputs THEN The job log starts with 'START OF EXECUTION OF PROGRAM CBACT02C' and ends with 'END OF EXECUTION OF PROGRAM CBACT02C'. (UP-C02-AC-02; UP-BR-006)

### Requirement 3: UP-REQ-F-007 (formatting)

**Business need (UP-C02-N-01):** The system shall let operations produce a listing of every card on file, each exactly once, in ascending card-number order, without changing any card.

**As built today:** The system shall read the card master file from start to end in ascending card-number order and print each card record exactly once.

#### Acceptance criteria

1. The system shall read the card master file from start to end in ascending card-number order and print each card record exactly once. (rules UP-BR-007)
2. GIVEN card numbers on file: 4000000000000003, 4000000000000001, 4000000000000002 WHEN the card listing job processes these inputs THEN Three records are printed, for 4000000000000001, 4000000000000002 and 4000000000000003 in that order. (UP-C02-AC-03; UP-BR-007)

### Requirement 4: UP-REQ-N-001 (business rule)

**Business need (UP-C02-N-03):** The system shall show each card in full in the listing: card number, account number, security code (CVV), embossed name, expiry date and active status.

**As built today:** The system shall print each card record in full, including the card number, account number, security code (CVV), embossed name, expiry date and active status, to the job output.

#### Acceptance criteria

1. The system shall print each card record in full, including the card number, account number, security code (CVV), embossed name, expiry date and active status, to the job output. (rules UP-BR-008)
2. GIVEN card number: 4000000000000001; CVV: 123; expiry date: 2027-05-31 WHEN the card listing job processes these inputs THEN The printed line contains 4000000000000001, 123 and 2027-05-31 in clear. (UP-C02-AC-05; UP-BR-008)

### Requirement 5: UP-REQ-F-008 (error handling)

**Business need (UP-C02-N-01):** The system shall let operations produce a listing of every card on file, each exactly once, in ascending card-number order, without changing any card.

**As built today:** When reading the card file returns status '10' (end of file), the system shall stop reading, close the file and end normally.

#### Acceptance criteria

1. When reading the card file returns status '10' (end of file), the system shall stop reading, close the file and end normally. (rules UP-BR-009, UP-BR-007)
2. GIVEN card master file: empty WHEN the card listing job processes these inputs THEN No card records are printed; only the start and end messages appear. (UP-C02-AC-04; UP-BR-007)
3. GIVEN card file read status: 10 WHEN the card listing job processes these inputs THEN Reading stops, the file is closed and 'END OF EXECUTION OF PROGRAM CBACT02C' is printed. (UP-C02-AC-06; UP-BR-009)

### Requirement 6: UP-REQ-F-009 (error handling)

**Business need (UP-C02-N-04):** The system shall stop the listing with a failure (code 999) and report 'ERROR OPENING CARDFILE', 'ERROR READING CARDFILE' or 'ERROR CLOSING CARDFILE', the failing status and 'ABENDING PROGRAM' when the card master cannot be opened, read or closed, listing no further cards.

**As built today:** If opening, reading or closing the card file returns any status other than '00' (and, for a read, other than '10'), then the system shall print 'ERROR OPENING CARDFILE', 'ERROR READING CARDFILE' or 'ERROR CLOSING CARDFILE', print the file status, print 'ABENDING PROGRAM' and abend with code 999, processing no further records.

#### Acceptance criteria

1. If opening, reading or closing the card file returns any status other than '00' (and, for a read, other than '10'), then the system shall print 'ERROR OPENING CARDFILE', 'ERROR READING CARDFILE' or 'ERROR CLOSING CARDFILE', print the file status, print 'ABENDING PROGRAM' and abend with code 999, processing no further records. (rules UP-BR-010)
2. GIVEN the card master cannot be opened and the open returns status '35' WHEN the card listing runs THEN 'ERROR OPENING CARDFILE', the file status and 'ABENDING PROGRAM' are printed, the run ends abnormally with code 999 and no card records are printed (UP-C02-AC-07; UP-BR-010)
3. GIVEN the card master holds three cards and reading the second returns status '30' WHEN the card listing runs THEN the first card is printed, then 'ERROR READING CARDFILE', the file status and 'ABENDING PROGRAM' are printed and the run ends abnormally with code 999 without printing any further card (UP-C02-AC-08; UP-BR-010)
4. GIVEN all cards are read and closing the card master returns a status other than '00' WHEN the card listing finishes reading THEN 'ERROR CLOSING CARDFILE', the file status and 'ABENDING PROGRAM' are printed and the run ends abnormally with code 999 (UP-C02-AC-09; UP-BR-010)

### Requirement 7: UP-REQ-F-010 (formatting)

**Business need (UP-C02-N-04):** The system shall stop the listing with a failure (code 999) and report 'ERROR OPENING CARDFILE', 'ERROR READING CARDFILE' or 'ERROR CLOSING CARDFILE', the failing status and 'ABENDING PROGRAM' when the card master cannot be opened, read or closed, listing no further cards.

**As built today:** When a failing file status is printed after 'FILE STATUS IS: NNNN', the system shall print it as four digits with two leading zeros if it is numeric and does not start with '9', and otherwise as the first status character followed by the second byte's binary value as three digits.

#### Acceptance criteria

1. When a failing file status is printed after 'FILE STATUS IS: NNNN', the system shall print it as four digits with two leading zeros if it is numeric and does not start with '9', and otherwise as the first status character followed by the second byte's binary value as three digits. (rules UP-BR-011)
2. GIVEN a card master operation fails with the numeric status '35' WHEN the failing status is printed THEN the line reads 'FILE STATUS IS: NNNN0035' (UP-C02-AC-10; UP-BR-011)
3. GIVEN a card master operation fails with a status whose first character is '9' WHEN the failing status is printed THEN the line reads 'FILE STATUS IS: NNNN' followed by '9' and the binary value of the status's second byte as three digits (UP-C02-AC-11; UP-BR-011)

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
