# Requirements: Extract account master into account extract file (ADER-C01)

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
