# Extract account master into account extract file (ADER-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds ADER-C02 Build account balance array record, ADER-C03 Write variable-length account status and balance records**, which only move or prepare data for this capability: their business needs are built here.

Account Administration · Account Data Extraction and Reporting · runs as scheduled job · risk high

## Introduction

A scheduled job that copies every account into a fresh account extract, so downstream reporting and analysis work from a full, current copy of the account data. It serves operations analysts and the reports built on the extract. It must include every account exactly once, carry each account's figures unchanged except where the rules say otherwise, and stop with a clear error rather than produce a partial extract when an account cannot be read or written.

**User story:** As an operations analyst, I want each account in the account master copied into a fixed-length account extract, so that downstream reporting and analysis can use the account data.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ADER-C01-N-01**: The system shall replace the previous account extract with a new, complete one each time the account extract job runs, and keep the new extract only if the job finishes successfully. (restates ADER-REQ-F-001, ADER-REQ-F-002)
- **ADER-C01-N-02**: The system shall produce extract output for every account in the account master, reading all accounts without changing them, and end normally once the last account has been processed. (restates ADER-REQ-F-002, ADER-REQ-F-003, ADER-REQ-F-004)
- **ADER-C01-N-03**: The system shall carry each account's ID, active status, current balance, credit limit, cash credit limit, open date, expiration date, current-cycle credit and group ID into the extract unchanged. (restates ADER-REQ-F-006)
- **ADER-C01-N-04**: The system shall give each account's reissue date in the extract as YYYYMMDD. (restates ADER-REQ-F-007)
- **ADER-C01-N-05**: The system shall set an account's current-cycle debit in the extract to 2525.00 when the account's current-cycle debit is zero, and shall not take the extract's current-cycle debit from the account otherwise. (restates ADER-REQ-F-008, ADER-REQ-F-009)
- **ADER-C01-N-06**: The system shall stop the extract with code 999 and report 'ERROR READING ACCOUNT FILE' with the file status when an account cannot be read, or 'ACCOUNT FILE WRITE STATUS IS:' with the status when an extract record cannot be written. (restates ADER-REQ-F-005, ADER-REQ-F-010)

## Requirements

### Requirement 1: ADER-REQ-F-001 (design note)

**Business need (ADER-C01-N-01):** The system shall replace the previous account extract with a new, complete one each time the account extract job runs, and keep the new extract only if the job finishes successfully.

**As built today:** When the account extract job runs, the system shall first delete any earlier account extracts (AWS.M2.CARDDEMO.ACCTDATA.PSCOMP, .ARRYPS and .VBPS) before creating new ones.

#### Acceptance criteria

1. When the account extract job runs, the system shall first delete any earlier account extracts (AWS.M2.CARDDEMO.ACCTDATA.PSCOMP, .ARRYPS and .VBPS) before creating new ones. (rules ADER-BR-001)
2. GIVEN existing extract: AWS.M2.CARDDEMO.ACCTDATA.PSCOMP from the last run WHEN the Account Master Extraction processes these inputs THEN The old extract is deleted and a fresh one is created by the run. (ADER-C01-AC-01; ADER-BR-001)

### Requirement 2: ADER-REQ-F-002 (design note)

**Business need (ADER-C01-N-01, ADER-C01-N-02):** The system shall replace the previous account extract with a new, complete one each time the account extract job runs, and keep the new extract only if the job finishes successfully. The system shall produce extract output for every account in the account master, reading all accounts without changing them, and end normally once the last account has been processed.

**As built today:** The system shall run the account master reading program (CBACT01C) with shared read access to the account master (AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS) and create three new extracts: fixed 107-byte records (PSCOMP), fixed 110-byte records (ARRYPS) and variable records of up to 84 bytes (VBPS), each kept on success and deleted if the step fails.

#### Acceptance criteria

1. The system shall run the account master reading program (CBACT01C) with shared read access to the account master (AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS) and create three new extracts: fixed 107-byte records (PSCOMP), fixed 110-byte records (ARRYPS) and variable records of up to 84 bytes (VBPS), each kept on success and deleted if the step fails. (rules ADER-BR-002)
2. GIVEN account master: 50 accounts; step result: completes normally WHEN the Account Master Extraction processes these inputs THEN Three new extract files are catalogued: PSCOMP (107-byte records), ARRYPS (110-byte records) and VBPS (variable, up to 84 bytes). (ADER-C01-AC-02; ADER-BR-002)
3. GIVEN step result: abends WHEN the Account Master Extraction processes these inputs THEN The three new extract files are deleted. (ADER-C01-AC-03; ADER-BR-002)

### Requirement 3: ADER-REQ-F-003 (business rule)

**Business need (ADER-C01-N-02):** The system shall produce extract output for every account in the account master, reading all accounts without changing them, and end normally once the last account has been processed.

**As built today:** When an account is read successfully from the account master (status '00'), the system shall write one extract record, one array record and two variable-length records for it, then read the next account.

#### Acceptance criteria

1. When an account is read successfully from the account master (status '00'), the system shall write one extract record, one array record and two variable-length records for it, then read the next account. (rules ADER-BR-003)
2. GIVEN accounts in master: 3 WHEN the account extract batch processes these inputs THEN 3 extract records, 3 array records and 6 variable-length records are written. (ADER-C01-AC-04; ADER-BR-003)

### Requirement 4: ADER-REQ-F-004 (design note)

**Business need (ADER-C01-N-02):** The system shall produce extract output for every account in the account master, reading all accounts without changing them, and end normally once the last account has been processed.

**As built today:** When reading the account master returns status '10' (end of file), the system shall stop reading, close the account master and end normally.

#### Acceptance criteria

1. When reading the account master returns status '10' (end of file), the system shall stop reading, close the account master and end normally. (rules ADER-BR-004)
2. GIVEN account master read status: 10 WHEN the account extract batch processes these inputs THEN The loop ends and 'END OF EXECUTION OF PROGRAM CBACT01C' is displayed. (ADER-C01-AC-05; ADER-BR-004)

### Requirement 5: ADER-REQ-F-005 (error handling)

**Business need (ADER-C01-N-06):** The system shall stop the extract with code 999 and report 'ERROR READING ACCOUNT FILE' with the file status when an account cannot be read, or 'ACCOUNT FILE WRITE STATUS IS:' with the status when an extract record cannot be written.

**As built today:** If reading the account master returns any status other than '00' or '10', then the system shall display 'ERROR READING ACCOUNT FILE' and the formatted file status, then abend with code 999.

#### Acceptance criteria

1. If reading the account master returns any status other than '00' or '10', then the system shall display 'ERROR READING ACCOUNT FILE' and the formatted file status, then abend with code 999. (rules ADER-BR-005)
2. GIVEN The account extract job is running and the next read of the account master returns status '23' (neither '00' nor '10') WHEN The job handles the read result THEN The job reports 'ERROR READING ACCOUNT FILE' with the formatted file status, writes no further extract records, and ends abnormally with code 999 (ADER-C01-AC-11; ADER-BR-005)

### Requirement 6: ADER-REQ-F-006 (design note)

**Business need (ADER-C01-N-03):** The system shall carry each account's ID, active status, current balance, credit limit, cash credit limit, open date, expiration date, current-cycle credit and group ID into the extract unchanged.

**As built today:** When an account is read from the account master, the system shall write one extract record carrying the account's ID, active status, current balance, credit limit, cash credit limit, open date, expiration date, current-cycle credit and group ID unchanged.

#### Acceptance criteria

1. When an account is read from the account master, the system shall write one extract record carrying the account's ID, active status, current balance, credit limit, cash credit limit, open date, expiration date, current-cycle credit and group ID unchanged. (rules ADER-BR-006)
2. GIVEN An account in the account master with ID 00000000001, active status 'Y', current balance 1500.00, credit limit 5000.00, cash credit limit 1000.00, open date 2020-01-10, expiration date 2027-01-31, current-cycle credit 200.00 and group ID 'GOLD' WHEN The account extract job extracts that account THEN Exactly one extract record is written for it, carrying ID 00000000001, active status 'Y', current balance 1500.00, credit limit 5000.00, cash credit limit 1000.00, open date 2020-01-10, expiration date 2027-01-31, current-cycle credit 200.00 and group ID 'GOLD', all unchanged (ADER-C01-AC-12; ADER-BR-006)

### Requirement 7: ADER-REQ-F-007 (design note)

**Business need (ADER-C01-N-04):** The system shall give each account's reissue date in the extract as YYYYMMDD.

**As built today:** When an account is extracted, the system shall convert the reissue date from YYYY-MM-DD to YYYYMMDD using the date-formatting routine (COBDATFT, input type '2', output type '2') and place the 8-character result at the start of the 10-character extract reissue date.

#### Acceptance criteria

1. When an account is extracted, the system shall convert the reissue date from YYYY-MM-DD to YYYYMMDD using the date-formatting routine (COBDATFT, input type '2', output type '2') and place the 8-character result at the start of the 10-character extract reissue date. (rules ADER-BR-007)
2. GIVEN An account whose reissue date is 2025-03-15 WHEN The account extract job extracts that account THEN The extract record's 10-character reissue date begins with the 8 characters '20250315' (ADER-C01-AC-13; ADER-BR-007)

### Requirement 8: ADER-REQ-F-008 (historical artifact)

**Business need (ADER-C01-N-05):** The system shall set an account's current-cycle debit in the extract to 2525.00 when the account's current-cycle debit is zero, and shall not take the extract's current-cycle debit from the account otherwise.

**As built today:** When the account's current-cycle debit is zero, the system shall set the extract's current-cycle debit to 2525.00.

#### Acceptance criteria

1. When the account's current-cycle debit is zero, the system shall set the extract's current-cycle debit to 2525.00. (rules ADER-BR-008, ADER-BR-009)
2. GIVEN ACCT-CURR-CYC-DEBIT: 0.00 WHEN the Account Output Builder processes these inputs THEN Output current-cycle debit is 2525.00 (ADER-C01-AC-06; ADER-BR-008)
3. GIVEN ACCT-CURR-CYC-DEBIT: 150.00 WHEN the Account Output Builder processes these inputs THEN The rule does not apply; the program does not move the account's debit to the output field, so it keeps whatever value it already held (ADER-C01-AC-07; ADER-BR-008)
4. GIVEN current-cycle debit: 0.00 WHEN the account extract batch processes these inputs THEN The extract's cycle debit is 2525.00. (ADER-C01-AC-08; ADER-BR-009)

### Requirement 9: ADER-REQ-F-009 (historical artifact)

**Business need (ADER-C01-N-05):** The system shall set an account's current-cycle debit in the extract to 2525.00 when the account's current-cycle debit is zero, and shall not take the extract's current-cycle debit from the account otherwise.

**As built today:** While the account's current-cycle debit is not zero, the system shall not copy the account's cycle debit into the extract.

#### Acceptance criteria

1. While the account's current-cycle debit is not zero, the system shall not copy the account's cycle debit into the extract. (rules ADER-BR-009)
2. GIVEN current-cycle debit: 300.00 WHEN the account extract batch processes these inputs THEN The extract's cycle debit is not set from the account (it is not 300.00 by design of the code). (ADER-C01-AC-09; ADER-BR-009)

### Requirement 10: ADER-REQ-F-010 (error handling)

**Business need (ADER-C01-N-06):** The system shall stop the extract with code 999 and report 'ERROR READING ACCOUNT FILE' with the file status when an account cannot be read, or 'ACCOUNT FILE WRITE STATUS IS:' with the status when an extract record cannot be written.

**As built today:** If writing an account extract record returns a file status other than '00' or '10', then the system shall display 'ACCOUNT FILE WRITE STATUS IS:' with the status and the formatted 'FILE STATUS IS: NNNN' line, then abend with code 999.

#### Acceptance criteria

1. If writing an account extract record returns a file status other than '00' or '10', then the system shall display 'ACCOUNT FILE WRITE STATUS IS:' with the status and the formatted 'FILE STATUS IS: NNNN' line, then abend with code 999. (rules ADER-BR-010)
2. GIVEN extract file write status: 10 WHEN the account extract batch processes these inputs THEN The batch carries on with the next step for the account. (ADER-C01-AC-10; ADER-BR-010)

## Screens and components

No screens: it runs as scheduled job.

## Data models

#### CVACT01Y

File record of CBACT01C. Source: `app/cpy/CVACT01Y.cpy`.

Record `ACCOUNT-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| ACCT-ACTIVE-STATUS |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| ACCT-CURR-BAL |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CASH-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-OPEN-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-EXPIRAION-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-REISSUE-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-CURR-CYC-CREDIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CURR-CYC-DEBIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-ADDR-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-GROUP-ID |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| FILLER |  | X(178) | text, 178 characters | string | VARCHAR(178) |  |

- CODATECN (working storage of CBACT01C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ADER-BR-001 | Extract account master into three files | design note | WHEN the account extract job runs, THE Account Master Extraction SHALL first delete any earlier account extracts (AWS.M2.CARDDEMO.ACCTDATA.PSCOMP, .ARRYPS and .VBPS) before creating new ones. | medium | app/jcl/READACCT.jcl:22-28, app/jcl/READACCT.jcl:32-50, app/cbl/CBACT01C.cbl:29-85 |
| ADER-BR-002 | Extract account master into three files | design note | THE Account Master Extraction SHALL run the account master reading program (CBACT01C) with shared read access to the account master (AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS) and create three new extracts: fixed 107-byte records (PSCOMP), fixed 110-byte records (ARRYPS) and variable records of up to 84 bytes (VBPS), each kept on success and deleted if the step fails. | medium | app/jcl/READACCT.jcl:22-28, app/jcl/READACCT.jcl:32-50, app/cbl/CBACT01C.cbl:29-85 |
| ADER-BR-003 | Extract successfully read account to outputs | business rule | WHEN an account is read successfully from the account master (status '00'), THE account extract batch SHALL write one extract record, one array record and two variable-length records for it, then read the next account. | high | app/cbl/CBACT01C.cbl:147-160, app/cbl/CBACT01C.cbl:165-198, app/cbl/CBACT01C.cbl:406-426 |
| ADER-BR-004 | Account master read loop: process on success, stop at end of file, abend on any other status | design note | WHEN reading the account master returns status '10' (end of file), THE account extract batch SHALL stop reading, close the account master and end normally. | high | app/cbl/CBACT01C.cbl:147-160, app/cbl/CBACT01C.cbl:165-198, app/cbl/CBACT01C.cbl:406-426 |
| ADER-BR-005 | Account master read loop: process on success, stop at end of file, abend on any other status | error handling | WHEN reading the account master returns any status other than '00' or '10', THE account extract batch SHALL display 'ERROR READING ACCOUNT FILE' and the formatted file status, then abend with code 999. | high | app/cbl/CBACT01C.cbl:147-160, app/cbl/CBACT01C.cbl:165-198, app/cbl/CBACT01C.cbl:406-426 |
| ADER-BR-006 | Copy account attributes to output record | design note | WHEN an account is read from the account master, THE account extract batch SHALL write one extract record carrying the account's ID, active status, current balance, credit limit, cash credit limit, open date, expiration date, current-cycle credit and group ID unchanged. | high | app/cbl/CBACT01C.cbl:215-240, app/cpy/CODATECN.cpy:17-52, app/asm/COBDATFT.asm:46-54, app/cbl/CBACT01C.cbl:56-69 |
| ADER-BR-007 | Reformat account reissue date | design note | WHEN an account is extracted, THE account extract batch SHALL convert the reissue date from YYYY-MM-DD to YYYYMMDD by passing it to the date-formatting routine (COBDATFT, input type '2', output type '2') and place the 8-character result at the start of the 10-character extract reissue date. | high | app/cbl/CBACT01C.cbl:215-240, app/cpy/CODATECN.cpy:17-52, app/asm/COBDATFT.asm:46-54, app/cbl/CBACT01C.cbl:56-69 |
| ADER-BR-008 | Default zero cycle debit to 2525.00 | design note | WHEN the account's current-cycle debit (`ACCT-CURR-CYC-DEBIT`) is zero, THE Account Output Builder SHALL set the output current-cycle debit to 2525.00 | medium | app/cbl/CBACT01C.cbl:236-238, app/cbl/CBACT01C.cbl:235-238 |
| ADER-BR-009 | Account extract is a field-for-field copy of the account master with the reissue date reformatted | historical artifact | WHEN the account's current-cycle debit is zero, THE account extract batch SHALL set the extract's current-cycle debit to 2525.00; otherwise it SHALL NOT copy the account's cycle debit into the extract. | high | app/cbl/CBACT01C.cbl:215-240, app/cpy/CODATECN.cpy:17-52, app/asm/COBDATFT.asm:46-54, app/cbl/CBACT01C.cbl:56-69 |
| ADER-BR-010 | Output write failures abend the batch, but status '10' is tolerated | error handling | WHEN writing an account extract record returns a file status other than '00' or '10', THE account extract batch SHALL display 'ACCOUNT FILE WRITE STATUS IS:' with the status and the formatted 'FILE STATUS IS: NNNN' line, then abend with code 999. | medium | app/cbl/CBACT01C.cbl:242-251, app/cbl/CBACT01C.cbl:406-426 |

### Worked examples

- ADER-BR-001: existing extract = AWS.M2.CARDDEMO.ACCTDATA.PSCOMP from the last run → The old extract is deleted and a fresh one is created by the run.
- ADER-BR-002: account master = 50 accounts; step result = completes normally → Three new extract files are catalogued: PSCOMP (107-byte records), ARRYPS (110-byte records) and VBPS (variable, up to 84 bytes).
- ADER-BR-002: step result = abends → The three new extract files are deleted.
- ADER-BR-003: accounts in master = 3 → 3 extract records, 3 array records and 6 variable-length records are written.
- ADER-BR-004: account master read status = 10 → The loop ends and 'END OF EXECUTION OF PROGRAM CBACT01C' is displayed.
- ADER-BR-008: ACCT-CURR-CYC-DEBIT = 0.00 → Output current-cycle debit is 2525.00
- ADER-BR-008: ACCT-CURR-CYC-DEBIT = 150.00 → The rule does not apply; the program does not move the account's debit to the output field, so it keeps whatever value it already held
- ADER-BR-009: current-cycle debit = 0.00 → The extract's cycle debit is 2525.00.
- ADER-BR-009: current-cycle debit = 300.00 → The extract's cycle debit is not set from the account (it is not 300.00 by design of the code).
- ADER-BR-010: extract file write status = 10 → The batch carries on with the next step for the account.

## Decision tables

#### Account master read outcome

| Account master read status | Batch action | Rule |
|---|---|---|
| '00' | Write one extract record, one array record and two variable-length records, then read the next account | ADER-BR-003 |
| '10' (end of file) | Stop reading, close the account master and end normally | ADER-BR-004 |
| any other status | Display 'ERROR READING ACCOUNT FILE' and the formatted file status, then abend with code 999 | ADER-BR-005 |


## Design notes

- ADER-BR-001: Each run replaces the previous extract outputs: clear or supersede the earlier extract before writing the new one, so consumers never see a mix of old and new data.
- ADER-BR-002: A scheduled batch job that reads all accounts read-only (without blocking online use) and writes three outputs: the account extract, the balance array extract and the status/balance extract. Write them atomically, e.g. to staging and publish on success, so a failed run leaves no partial outputs.
- ADER-BR-004: Iterate over all accounts in key order and finish normally when none remain; release the account source at the end.
- ADER-BR-006: Map each account's attributes field for field into the extract record, with no recalculation or rounding.
- ADER-BR-007: Format the reissue date as YYYYMMDD in the extract with an ordinary date formatter. No separate date-conversion service is needed; keep the field 10 characters wide if consumers expect that layout.
- ADER-BR-008: Agreed behaviour: when the account's current-cycle debit is zero, the extract's current-cycle debit is the constant 2525.00. Put it in a named, documented constant so it can be found and confirmed.

## Open questions

- SME-008: In the account extract, an account with no current-cycle debit gets a default debit of 2,525.00. Is that a real business default or test data? And when the account does have a cycle debit, should the extract carry that real value unchanged? (Business owner for account data) On ADER-BR-008, ADER-BR-002, ADER-BR-006, ADER-BR-007, ADER-BR-003.
- SME-009: The account array extract file (ARRYFILE) holds fixed cycle debits (1,005.00 and 1,525.00) and, in slot 3, a fixed balance of -1,025.00 and debit of -2,500.00. Does anything downstream use this file for a business purpose, or is it only test or demonstration data? If it is used, what should each of its 5 slots hold, and must these fixed values be kept? (Business owner for account data) On ADER-BR-008, ADER-BR-002, ADER-BR-006, ADER-BR-007, ADER-BR-003.
- SME-010: Which output file of the account extract gets the account record, and which gets the array record? Please confirm the mapping of each record type to the account extract file and the account array file. (Integration team) On ADER-BR-008, ADER-BR-002, ADER-BR-006, ADER-BR-007, ADER-BR-003.
- SME-011: When writing the variable-length account extract records, a write status of '10' (end of data) is treated as not a failure. Should the new system treat this status as a successful write? (Technical lead) On ADER-BR-008, ADER-BR-002, ADER-BR-006, ADER-BR-007, ADER-BR-003.
- DEF-008: Is this intended? The extract's current-cycle debit is never copied from the account: it is set to a hard-coded 2525.00 only when the account's debit is zero and left unset otherwise. The trailing two characters of the extract reissue date are also not set by the date routine. (Subject-matter expert) On ADER-BR-006, ADER-BR-007, ADER-BR-009.
- DEF-159: Confirm this is deliberate: Status '10' (end of file) is accepted as a successful write, though it is not a status a write returns; the same tolerance is copied to the array and variable-length writes. (Subject-matter expert) On ADER-BR-010.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (13 in all).
