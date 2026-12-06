# Write variable-length account status and balance records (ADER-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of ADER-C01 Extract account master into account extract file.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

Account Administration · Account Data Extraction and Reporting · runs as scheduled job · risk high

## Introduction

Writes, for each extracted account, a short status record and a separate balance record, so downstream reporting can read account status and balances separately. It is part of the account extract run. It must pair each account's status and balance correctly, take the reissue year from the account's own reissue date, and stop with an error rather than leave the output incomplete.

**User story:** As an operations analyst, I want a variable-length extract with a status record and a balance record per account, so that downstream reporting can read account status and balances separately.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ADER-C03-N-01**: The system shall give downstream reporting, for each account, a status record holding the account ID and active status. (restates ADER-REQ-F-013)
- **ADER-C03-N-02**: The system shall give downstream reporting, for each account, a balance record holding the account ID, current balance, credit limit and the 4-digit year of the account's reissue date. (restates ADER-REQ-F-012, ADER-REQ-F-014)
- **ADER-C03-N-03**: The system shall stop the extract with code 999 and report 'ACCOUNT FILE WRITE STATUS IS:' with the status when a status or balance record cannot be written. (restates ADER-REQ-F-015)

## Requirements

### Requirement 1: ADER-REQ-F-012 (design note)

**Business need (ADER-C03-N-02):** The system shall give downstream reporting, for each account, a balance record holding the account ID, current balance, credit limit and the 4-digit year of the account's reissue date.

**As built today:** When an account is extracted, the system shall keep the original reissue date so that its 4-digit year can be used in the variable-length balance record.

#### Acceptance criteria

1. When an account is extracted, the system shall keep the original reissue date so that its 4-digit year can be used in the variable-length balance record. (rules ADER-BR-012)
2. GIVEN reissue date: 2025-03-15 WHEN the account extract batch processes these inputs THEN The reissue year '2025' is available for the balance record. (ADER-C03-AC-01; ADER-BR-012)

### Requirement 2: ADER-REQ-F-013 (design note)

**Business need (ADER-C03-N-01):** The system shall give downstream reporting, for each account, a status record holding the account ID and active status.

**As built today:** When an account is read from the account master, the system shall write a 12-character status record to the variable-length file holding the account ID and active status.

#### Acceptance criteria

1. When an account is read from the account master, the system shall write a 12-character status record to the variable-length file holding the account ID and active status. (rules ADER-BR-013)
2. GIVEN An account in the account master with ID 00000000001 and active status 'Y' WHEN The account extract job extracts that account THEN A 12-character status record holding account ID 00000000001 and active status 'Y' is written to the variable-length extract, before that account's balance record (ADER-C03-AC-03; ADER-BR-013)

### Requirement 3: ADER-REQ-F-014 (design note)

**Business need (ADER-C03-N-02):** The system shall give downstream reporting, for each account, a balance record holding the account ID, current balance, credit limit and the 4-digit year of the account's reissue date.

**As built today:** When the status record has been written, the system shall write a 39-character balance record to the variable-length file holding the account ID, current balance, credit limit and the 4-digit reissue year.

#### Acceptance criteria

1. When the status record has been written, the system shall write a 39-character balance record to the variable-length file holding the account ID, current balance, credit limit and the 4-digit reissue year. (rules ADER-BR-014, ADER-BR-012)
2. GIVEN account ID: 00000000001; current balance: 1250.00; credit limit: 5000.00; reissue date: 2025-03-15 WHEN the account extract batch processes these inputs THEN A 39-character record with ID 00000000001, balance 1250.00, limit 5000.00 and year '2025' is written. (ADER-C03-AC-02; ADER-BR-014)

### Requirement 4: ADER-REQ-F-015 (error handling)

**Business need (ADER-C03-N-03):** The system shall stop the extract with code 999 and report 'ACCOUNT FILE WRITE STATUS IS:' with the status when a status or balance record cannot be written.

**As built today:** If writing either variable-length record returns a file status other than '00' or '10', then the system shall display 'ACCOUNT FILE WRITE STATUS IS:' with the status and the formatted 'FILE STATUS IS: NNNN' line, then abend with code 999.

#### Acceptance criteria

1. If writing either variable-length record returns a file status other than '00' or '10', then the system shall display 'ACCOUNT FILE WRITE STATUS IS:' with the status and the formatted 'FILE STATUS IS: NNNN' line, then abend with code 999. (rules ADER-BR-015)
2. GIVEN The account extract job is extracting an account and writing its status or balance record returns file status '37' (neither '00' nor '10') WHEN The job handles the write result THEN The job reports 'ACCOUNT FILE WRITE STATUS IS:' with status '37' and the line 'FILE STATUS IS: NNNN', then ends abnormally with code 999 (ADER-C03-AC-04; ADER-BR-015)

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
| ADER-BR-012 | Stage account reissue date | design note | WHEN an account is extracted, THE account extract batch SHALL also keep the original reissue date (WS-REISSUE-DATE) so that its 4-digit year can be used in the variable-length balance record. | high | app/cbl/CBACT01C.cbl:215-240, app/cpy/CODATECN.cpy:17-52, app/asm/COBDATFT.asm:46-54, app/cbl/CBACT01C.cbl:56-69 |
| ADER-BR-013 | Populate account variable extract records | design note | WHEN an account is read from the account master, THE account extract batch SHALL write a 12-character status record to the variable-length file holding the account ID and active status. | high | app/cbl/CBACT01C.cbl:122-130, app/cbl/CBACT01C.cbl:276-315, app/cbl/CBACT01C.cbl:406-426 |
| ADER-BR-014 | Populate account variable extract records | design note | WHEN the status record has been written, THE account extract batch SHALL write a 39-character balance record to the variable-length file holding the account ID, current balance, credit limit and the 4-digit reissue year. | high | app/cbl/CBACT01C.cbl:122-130, app/cbl/CBACT01C.cbl:276-315, app/cbl/CBACT01C.cbl:406-426 |
| ADER-BR-015 | Write account status extract record | error handling | WHEN writing either variable-length record returns a file status other than '00' or '10', THE account extract batch SHALL display 'ACCOUNT FILE WRITE STATUS IS:' with the status and the formatted 'FILE STATUS IS: NNNN' line, then abend with code 999. | high | app/cbl/CBACT01C.cbl:122-130, app/cbl/CBACT01C.cbl:276-315, app/cbl/CBACT01C.cbl:406-426 |

### Worked examples

- ADER-BR-012: reissue date = 2025-03-15 → The reissue year '2025' is available for the balance record.
- ADER-BR-014: account ID = 00000000001; current balance = 1250.00; credit limit = 5000.00; reissue date = 2025-03-15 → A 39-character record with ID 00000000001, balance 1250.00, limit 5000.00 and year '2025' is written.

## Decision tables

None.

## Design notes

- ADER-BR-012: Keep the account's original reissue date available during extraction so the balance record can take its 4-digit year from it, separately from the reformatted date in the main extract.
- ADER-BR-013: Write a 12-character status record per account (account ID and active status) to the variable-length output, which allows records of different lengths.
- ADER-BR-014: After the status record, write a 39-character balance record per account (account ID, current balance, credit limit, reissue year) to the same output, so each account's two records stay adjacent and in order.

## Open questions

- SME-008: In the account extract, an account with no current-cycle debit gets a default debit of 2,525.00. Is that a real business default or test data? And when the account does have a cycle debit, should the extract carry that real value unchanged? (Business owner for account data) On ADER-BR-012, ADER-BR-014, ADER-BR-015.
- SME-009: The account array extract file (ARRYFILE) holds fixed cycle debits (1,005.00 and 1,525.00) and, in slot 3, a fixed balance of -1,025.00 and debit of -2,500.00. Does anything downstream use this file for a business purpose, or is it only test or demonstration data? If it is used, what should each of its 5 slots hold, and must these fixed values be kept? (Business owner for account data) On ADER-BR-012, ADER-BR-014, ADER-BR-015.
- SME-010: Which output file of the account extract gets the account record, and which gets the array record? Please confirm the mapping of each record type to the account extract file and the account array file. (Integration team) On ADER-BR-012, ADER-BR-014, ADER-BR-015.
- SME-011: When writing the variable-length account extract records, a write status of '10' (end of data) is treated as not a failure. Should the new system treat this status as a successful write? (Technical lead) On ADER-BR-012, ADER-BR-014, ADER-BR-015.
- DEF-008: Is this intended? The extract's current-cycle debit is never copied from the account: it is set to a hard-coded 2525.00 only when the account's debit is zero and left unset otherwise. The trailing two characters of the extract reissue date are also not set by the date routine. (Subject-matter expert) On ADER-BR-012.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (4 in all).
