# Feature specification: List the card master

**Feature:** UP-C02 · Unassigned-Programs · Programs not in a business function

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (UP-C02)

As an operations user, I want a listing of every card record in card-number order, so that I can see the full content of the card master file.

Produces an operations listing of every card on the card master, in card-number order, showing each card's full details. It is for operations staff checking the content of the card master. It must never skip or repeat a card, and must stop with a clear error rather than produce a partial listing silently; because it prints the security code (CVV), its output must be treated as sensitive.

**Acceptance scenarios:**

1. **Given** card master: 10 card records, **when** the Card Master Listing Run processes these inputs, **then** The job output shows 'START OF EXECUTION OF PROGRAM CBACT02C', the 10 card records, and 'END OF EXECUTION OF PROGRAM CBACT02C'; the card master is unchanged. (UP-C02-AC-01)
2. **Given** card file: opens and closes normally, **when** the card listing job (CBACT02C) processes these inputs, **then** The job log starts with 'START OF EXECUTION OF PROGRAM CBACT02C' and ends with 'END OF EXECUTION OF PROGRAM CBACT02C'. (UP-C02-AC-02)
3. **Given** card numbers on file: 4000000000000003, 4000000000000001, 4000000000000002, **when** the card listing job processes these inputs, **then** Three records are printed, for 4000000000000001, 4000000000000002 and 4000000000000003 in that order. (UP-C02-AC-03)
4. **Given** card master file: empty, **when** the card listing job processes these inputs, **then** No card records are printed; only the start and end messages appear. (UP-C02-AC-04)
5. **Given** card number: 4000000000000001; CVV: 123; expiry date: 2027-05-31, **when** the card listing job processes these inputs, **then** The printed line contains 4000000000000001, 123 and 2027-05-31 in clear. (UP-C02-AC-05)
6. **Given** card file read status: 10, **when** the card listing job processes these inputs, **then** Reading stops, the file is closed and 'END OF EXECUTION OF PROGRAM CBACT02C' is printed. (UP-C02-AC-06)
7. **Given** the card master cannot be opened and the open returns status '35', **when** the card listing runs, **then** 'ERROR OPENING CARDFILE', the file status and 'ABENDING PROGRAM' are printed, the run ends abnormally with code 999 and no card records are printed (UP-C02-AC-07)
8. **Given** the card master holds three cards and reading the second returns status '30', **when** the card listing runs, **then** the first card is printed, then 'ERROR READING CARDFILE', the file status and 'ABENDING PROGRAM' are printed and the run ends abnormally with code 999 without printing any further card (UP-C02-AC-08)
9. **Given** all cards are read and closing the card master returns a status other than '00', **when** the card listing finishes reading, **then** 'ERROR CLOSING CARDFILE', the file status and 'ABENDING PROGRAM' are printed and the run ends abnormally with code 999 (UP-C02-AC-09)
10. **Given** a card master operation fails with the numeric status '35', **when** the failing status is printed, **then** the line reads 'FILE STATUS IS: NNNN0035' (UP-C02-AC-10)
11. **Given** a card master operation fails with a status whose first character is '9', **when** the failing status is printed, **then** the line reads 'FILE STATUS IS: NNNN' followed by '9' and the binary value of the status's second byte as three digits (UP-C02-AC-11)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C02-N-01**: The system shall let operations produce a listing of every card on file, each exactly once, in ascending card-number order, without changing any card. (restates UP-REQ-F-005, UP-REQ-F-007, UP-REQ-F-008)
- **UP-C02-N-02**: The system shall mark the start and end of each listing run with 'START OF EXECUTION OF PROGRAM CBACT02C' and 'END OF EXECUTION OF PROGRAM CBACT02C'. (restates UP-REQ-F-006)
- **UP-C02-N-03**: The system shall show each card in full in the listing: card number, account number, security code (CVV), embossed name, expiry date and active status. (restates UP-REQ-N-001)
- **UP-C02-N-04**: The system shall stop the listing with a failure (code 999) and report 'ERROR OPENING CARDFILE', 'ERROR READING CARDFILE' or 'ERROR CLOSING CARDFILE', the failing status and 'ABENDING PROGRAM' when the card master cannot be opened, read or closed, listing no further cards. (restates UP-REQ-F-009, UP-REQ-F-010)

## Requirements

### Functional requirements

- **UP-REQ-F-005** (design note): The system shall let operations produce a listing of every card on file, each exactly once, in ascending card-number order, without changing any card. *As built today:* The system shall run the card master reading program (CBACT02C) with no parameters against the card master (AWS.M2.CARDDEMO.CARDDATA.VSAM.KSDS), opened read-only and shared with other users, and send each card record it reads to the job's print output. Rules: UP-BR-005.
- **UP-REQ-F-006** (formatting): The system shall mark the start and end of each listing run with 'START OF EXECUTION OF PROGRAM CBACT02C' and 'END OF EXECUTION OF PROGRAM CBACT02C'. *As built today:* The system shall print 'START OF EXECUTION OF PROGRAM CBACT02C' before reading the card file and 'END OF EXECUTION OF PROGRAM CBACT02C' after closing it. Rules: UP-BR-006.
- **UP-REQ-F-007** (formatting): The system shall let operations produce a listing of every card on file, each exactly once, in ascending card-number order, without changing any card. *As built today:* The system shall read the card master file from start to end in ascending card-number order and print each card record exactly once. Rules: UP-BR-007.
- **UP-REQ-N-001** (business rule): The system shall show each card in full in the listing: card number, account number, security code (CVV), embossed name, expiry date and active status. *As built today:* The system shall print each card record in full, including the card number, account number, security code (CVV), embossed name, expiry date and active status, to the job output. Rules: UP-BR-008.
- **UP-REQ-F-008** (error handling): The system shall let operations produce a listing of every card on file, each exactly once, in ascending card-number order, without changing any card. *As built today:* When reading the card file returns status '10' (end of file), the system shall stop reading, close the file and end normally. Rules: UP-BR-009, UP-BR-007.
- **UP-REQ-F-009** (error handling): The system shall stop the listing with a failure (code 999) and report 'ERROR OPENING CARDFILE', 'ERROR READING CARDFILE' or 'ERROR CLOSING CARDFILE', the failing status and 'ABENDING PROGRAM' when the card master cannot be opened, read or closed, listing no further cards. *As built today:* If opening, reading or closing the card file returns any status other than '00' (and, for a read, other than '10'), then the system shall print 'ERROR OPENING CARDFILE', 'ERROR READING CARDFILE' or 'ERROR CLOSING CARDFILE', print the file status, print 'ABENDING PROGRAM' and abend with code 999, processing no further records. Rules: UP-BR-010.
- **UP-REQ-F-010** (formatting): The system shall stop the listing with a failure (code 999) and report 'ERROR OPENING CARDFILE', 'ERROR READING CARDFILE' or 'ERROR CLOSING CARDFILE', the failing status and 'ABENDING PROGRAM' when the card master cannot be opened, read or closed, listing no further cards. *As built today:* When a failing file status is printed after 'FILE STATUS IS: NNNN', the system shall print it as four digits with two leading zeros if it is numeric and does not start with '9', and otherwise as the first status character followed by the second byte's binary value as three digits. Rules: UP-BR-011.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-005 | Read the card master in shared mode | design note | THE Card Master Listing Run SHALL run the card master reading program (CBACT02C) with no parameters against the card master (AWS.M2.CARDDEMO.CARDDATA.VSAM.KSDS), opened read-only and shared with other users, and send each card record it reads to the job's print output. | medium | app/jcl/READCARD.jcl:22-28, app/cbl/CBACT02C.cbl:71-85, app/cbl/CBACT02C.cbl:118-120 |
| UP-BR-006 | Card master full-file listing in card-number order | formatting | THE card listing job (CBACT02C) SHALL print 'START OF EXECUTION OF PROGRAM CBACT02C' before reading the card file and 'END OF EXECUTION OF PROGRAM CBACT02C' after closing it. | high | app/cbl/CBACT02C.cbl:29-33, app/cbl/CBACT02C.cbl:70-87, app/cbl/CBACT02C.cbl:92-108, app/cpy/CVACT02Y.cpy:4-11 |
| UP-BR-007 | List every card record in sequence | formatting | THE card listing job SHALL read the card master file from start to end in ascending card-number order and print each card record exactly once, stopping when the end of the file is reached and then closing the file. | high | app/cbl/CBACT02C.cbl:29-33, app/cbl/CBACT02C.cbl:70-87, app/cbl/CBACT02C.cbl:92-108, app/cpy/CVACT02Y.cpy:4-11 |
| UP-BR-008 | List every card record in sequence | business rule | THE card listing job SHALL print each card record in full, including the card number, account number, security code (CVV), embossed name, expiry date and active status, to the job output. | high | app/cbl/CBACT02C.cbl:29-33, app/cbl/CBACT02C.cbl:70-87, app/cbl/CBACT02C.cbl:92-108, app/cpy/CVACT02Y.cpy:4-11 |
| UP-BR-009 | File status handling: end-of-file ends normally, any other I/O failure abends with code 999 | error handling | WHEN reading the card file returns status '10' (end of file), THE card listing job SHALL stop reading, close the file and end normally. | medium | app/cbl/CBACT02C.cbl:92-116, app/cbl/CBACT02C.cbl:118-152, app/cbl/CBACT02C.cbl:154-158, app/cbl/CBACT02C.cbl:161-174 |
| UP-BR-010 | File status handling: end-of-file ends normally, any other I/O failure abends with code 999 | error handling | WHEN opening, reading or closing the card file returns any status other than '00' (and, for a read, other than '10'), THE card listing job SHALL print 'ERROR OPENING CARDFILE', 'ERROR READING CARDFILE' or 'ERROR CLOSING CARDFILE', print the file status, print 'ABENDING PROGRAM' and abend with code 999, processing no further records. | medium | app/cbl/CBACT02C.cbl:92-116, app/cbl/CBACT02C.cbl:118-152, app/cbl/CBACT02C.cbl:154-158, app/cbl/CBACT02C.cbl:161-174 |
| UP-BR-011 | File status handling: end-of-file ends normally, any other I/O failure abends with code 999 | formatting | WHEN a failing file status is numeric and does not start with '9', THE card listing job SHALL print it after 'FILE STATUS IS: NNNN' as four digits with two leading zeros; otherwise it SHALL print the first status character followed by the second byte's binary value as three digits. | medium | app/cbl/CBACT02C.cbl:92-116, app/cbl/CBACT02C.cbl:118-152, app/cbl/CBACT02C.cbl:154-158, app/cbl/CBACT02C.cbl:161-174 |

### Key entities

- CVACT02Y (file record)

### Needs clarification

- SME-012: Please confirm the card listing behaviour: the job reads the card store from start to end and shows every card record (card number, account and cardholder details) until there are no more cards. (Business analyst) On UP-BR-008.
- DEF-090: Confirm this is deliberate: Every card's full number, CVV and expiry date are printed in clear to the job output, which conflicts with card-data handling rules; the program's stated purpose is to print the card file, so it appears intended. (Subject-matter expert) On UP-BR-008.

### Decision table gaps

None.
