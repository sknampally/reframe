# Feature specification: Write variable-length account status and balance records

**Feature:** ADER-C03 · Account Data Extraction and Reporting · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of ADER-C01 Extract account master into account extract file.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

## User scenarios and testing

### User story (ADER-C03)

As an operations analyst, I want a variable-length extract with a status record and a balance record per account, so that downstream reporting can read account status and balances separately.

Writes, for each extracted account, a short status record and a separate balance record, so downstream reporting can read account status and balances separately. It is part of the account extract run. It must pair each account's status and balance correctly, take the reissue year from the account's own reissue date, and stop with an error rather than leave the output incomplete.

**Acceptance scenarios:**

1. **Given** reissue date: 2025-03-15, **when** the account extract batch processes these inputs, **then** The reissue year '2025' is available for the balance record. (ADER-C03-AC-01)
2. **Given** account ID: 00000000001; current balance: 1250.00; credit limit: 5000.00; reissue date: 2025-03-15, **when** the account extract batch processes these inputs, **then** A 39-character record with ID 00000000001, balance 1250.00, limit 5000.00 and year '2025' is written. (ADER-C03-AC-02)
3. **Given** An account in the account master with ID 00000000001 and active status 'Y', **when** The account extract job extracts that account, **then** A 12-character status record holding account ID 00000000001 and active status 'Y' is written to the variable-length extract, before that account's balance record (ADER-C03-AC-03)
4. **Given** The account extract job is extracting an account and writing its status or balance record returns file status '37' (neither '00' nor '10'), **when** The job handles the write result, **then** The job reports 'ACCOUNT FILE WRITE STATUS IS:' with status '37' and the line 'FILE STATUS IS: NNNN', then ends abnormally with code 999 (ADER-C03-AC-04)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ADER-C03-N-01**: The system shall give downstream reporting, for each account, a status record holding the account ID and active status. (restates ADER-REQ-F-013)
- **ADER-C03-N-02**: The system shall give downstream reporting, for each account, a balance record holding the account ID, current balance, credit limit and the 4-digit year of the account's reissue date. (restates ADER-REQ-F-012, ADER-REQ-F-014)
- **ADER-C03-N-03**: The system shall stop the extract with code 999 and report 'ACCOUNT FILE WRITE STATUS IS:' with the status when a status or balance record cannot be written. (restates ADER-REQ-F-015)

## Requirements

### Functional requirements

- **ADER-REQ-F-012** (design note): The system shall give downstream reporting, for each account, a balance record holding the account ID, current balance, credit limit and the 4-digit year of the account's reissue date. *As built today:* When an account is extracted, the system shall keep the original reissue date so that its 4-digit year can be used in the variable-length balance record. Rules: ADER-BR-012.
- **ADER-REQ-F-013** (design note): The system shall give downstream reporting, for each account, a status record holding the account ID and active status. *As built today:* When an account is read from the account master, the system shall write a 12-character status record to the variable-length file holding the account ID and active status. Rules: ADER-BR-013.
- **ADER-REQ-F-014** (design note): The system shall give downstream reporting, for each account, a balance record holding the account ID, current balance, credit limit and the 4-digit year of the account's reissue date. *As built today:* When the status record has been written, the system shall write a 39-character balance record to the variable-length file holding the account ID, current balance, credit limit and the 4-digit reissue year. Rules: ADER-BR-014, ADER-BR-012.
- **ADER-REQ-F-015** (error handling): The system shall stop the extract with code 999 and report 'ACCOUNT FILE WRITE STATUS IS:' with the status when a status or balance record cannot be written. *As built today:* If writing either variable-length record returns a file status other than '00' or '10', then the system shall display 'ACCOUNT FILE WRITE STATUS IS:' with the status and the formatted 'FILE STATUS IS: NNNN' line, then abend with code 999. Rules: ADER-BR-015.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ADER-BR-012 | Stage account reissue date | design note | WHEN an account is extracted, THE account extract batch SHALL also keep the original reissue date (WS-REISSUE-DATE) so that its 4-digit year can be used in the variable-length balance record. | high | app/cbl/CBACT01C.cbl:215-240, app/cpy/CODATECN.cpy:17-52, app/asm/COBDATFT.asm:46-54, app/cbl/CBACT01C.cbl:56-69 |
| ADER-BR-013 | Populate account variable extract records | design note | WHEN an account is read from the account master, THE account extract batch SHALL write a 12-character status record to the variable-length file holding the account ID and active status. | high | app/cbl/CBACT01C.cbl:122-130, app/cbl/CBACT01C.cbl:276-315, app/cbl/CBACT01C.cbl:406-426 |
| ADER-BR-014 | Populate account variable extract records | design note | WHEN the status record has been written, THE account extract batch SHALL write a 39-character balance record to the variable-length file holding the account ID, current balance, credit limit and the 4-digit reissue year. | high | app/cbl/CBACT01C.cbl:122-130, app/cbl/CBACT01C.cbl:276-315, app/cbl/CBACT01C.cbl:406-426 |
| ADER-BR-015 | Write account status extract record | error handling | WHEN writing either variable-length record returns a file status other than '00' or '10', THE account extract batch SHALL display 'ACCOUNT FILE WRITE STATUS IS:' with the status and the formatted 'FILE STATUS IS: NNNN' line, then abend with code 999. | high | app/cbl/CBACT01C.cbl:122-130, app/cbl/CBACT01C.cbl:276-315, app/cbl/CBACT01C.cbl:406-426 |

### Key entities

- CVACT01Y (file record)
- CODATECN (working storage)

### Needs clarification

- SME-008: In the account extract, an account with no current-cycle debit gets a default debit of 2,525.00. Is that a real business default or test data? And when the account does have a cycle debit, should the extract carry that real value unchanged? (Business owner for account data) On ADER-BR-012, ADER-BR-014, ADER-BR-015.
- SME-009: The account array extract file (ARRYFILE) holds fixed cycle debits (1,005.00 and 1,525.00) and, in slot 3, a fixed balance of -1,025.00 and debit of -2,500.00. Does anything downstream use this file for a business purpose, or is it only test or demonstration data? If it is used, what should each of its 5 slots hold, and must these fixed values be kept? (Business owner for account data) On ADER-BR-012, ADER-BR-014, ADER-BR-015.
- SME-010: Which output file of the account extract gets the account record, and which gets the array record? Please confirm the mapping of each record type to the account extract file and the account array file. (Integration team) On ADER-BR-012, ADER-BR-014, ADER-BR-015.
- SME-011: When writing the variable-length account extract records, a write status of '10' (end of data) is treated as not a failure. Should the new system treat this status as a successful write? (Technical lead) On ADER-BR-012, ADER-BR-014, ADER-BR-015.
- DEF-008: Is this intended? The extract's current-cycle debit is never copied from the account: it is set to a hard-coded 2525.00 only when the account's debit is zero and left unset otherwise. The trailing two characters of the extract reissue date are also not set by the date routine. (Subject-matter expert) On ADER-BR-012.

### Decision table gaps

None.
