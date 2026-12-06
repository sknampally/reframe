# Design: List the customer master (UP-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Produces an operations listing of every customer on the customer master, in customer-id order. It is for operations staff checking the content of customer records. It must list every customer unchanged and fail clearly, not silently, if the customer master cannot be read.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

#### CVCUS01Y

File record of CBCUS01C. Source: `app/cpy/CVCUS01Y.cpy`.

Record `CUSTOMER-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| CUST-FIRST-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-MIDDLE-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-LAST-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-ADDR-LINE-1 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-LINE-2 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-LINE-3 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-STATE-CD |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| CUST-ADDR-COUNTRY-CD |  | X(03) | text, 3 characters | string | VARCHAR(3) |  |
| CUST-ADDR-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-PHONE-NUM-1 |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| CUST-PHONE-NUM-2 |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| CUST-SSN |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| CUST-GOVT-ISSUED-ID |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |
| CUST-DOB-YYYY-MM-DD |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-EFT-ACCOUNT-ID |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-PRI-CARD-HOLDER-IND |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| CUST-FICO-CREDIT-SCORE |  | 9(03) | unsigned integer, 3 digits (zoned decimal) | int | INTEGER |  |
| FILLER |  | X(168) | text, 168 characters | string | VARCHAR(168) |  |


## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-017 | Run the customer master reader | design note | THE Customer Master Reading Run (job READCUST) SHALL run the customer listing program (CBCUS01C) against the customer master file (AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS), shared with other jobs for reading only, and send the program's messages and listed records to the job's output listing. | medium | app/jcl/READCUST.jcl:21-27, app/cbl/CBCUS01C.cbl:29-31, app/cbl/CBCUS01C.cbl:70-87, app/cbl/CBCUS01C.cbl:118-120 |
| UP-BR-018 | List every customer record until end | formatting | WHEN the customer listing job runs, THE Customer File Listing SHALL read every customer record in ascending customer-id order and print each successfully read record twice, one line straight after the other, stopping at end of file. | medium | app/cbl/CBCUS01C.cbl:70-87, app/cbl/CBCUS01C.cbl:92-116, app/cbl/CBCUS01C.cbl:118-158 |
| UP-BR-019 | Customer master listing prints each record twice | formatting | WHEN the customer listing job runs, THE Customer Master Listing SHALL print every customer record twice, one line straight after the other, in ascending customer-id order, without filtering or changing any record. | medium | app/cbl/CBCUS01C.cbl:29-40, app/cbl/CBCUS01C.cbl:74-81, app/cbl/CBCUS01C.cbl:92-96 |
| UP-BR-020 | List every customer record until end | error handling | WHEN the customer file cannot be opened, read (any status other than '00' or end of file '10') or closed, THE Customer File Listing SHALL print 'ERROR OPENING CUSTFILE', 'ERROR READING CUSTOMER FILE' or 'ERROR CLOSING CUSTOMER FILE' with the file status, then 'ABENDING PROGRAM', and end abnormally with code 999. | medium | app/cbl/CBCUS01C.cbl:70-87, app/cbl/CBCUS01C.cbl:92-116, app/cbl/CBCUS01C.cbl:118-158 |

### Worked examples

- UP-BR-017: job submitted = READCUST; customer master = AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS with 50 customers → CBCUS01C runs, reads the customer master without locking out other readers, and the job listing shows 'START OF EXECUTION OF PROGRAM CBCUS01C', the customer records and 'END OF EXECUTION OF PROGRAM CBCUS01C'
- UP-BR-018: customers in file = 000000001, 000000002 → 4 lines: customer 000000001 twice, then customer 000000002 twice
- UP-BR-019: customers in file = 2 → 4 customer record lines are printed, each customer twice in a row
- UP-BR-019: customers in file = 0 → no customer record lines are printed

## Decision tables

None.

## Design notes

- UP-BR-017: An on-demand or scheduled read-only report over the customer store that does not block other readers; messages and rows go to the job's report output.

## Open questions

- SME-022: The customer listing shows each customer record twice. Should the new listing show each record once? (Batch operations team) On UP-BR-020.
- DEF-152: Is this intended? The job card's notify parameter names the symbol &SYUID instead of &SYSUID, the one the other jobs use. That symbol is undefined, so the job may fail JCL checking or never notify the person who submitted it. (Subject-matter expert) On UP-BR-017.
- DEF-155: Is this intended? Every customer record is printed twice: once inside the read routine and once in the main loop. This looks like a debugging print that was left in. (Subject-matter expert) On UP-BR-020.
- DEF-179: Is this intended? Every customer record is printed twice: once inside the read routine and once in the main loop. This looks like a debugging print that was left in. (Subject-matter expert) On UP-BR-019.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (7 in all).