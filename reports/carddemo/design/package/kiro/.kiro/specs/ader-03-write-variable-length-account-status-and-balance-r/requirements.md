# Requirements: Write variable-length account status and balance records (ADER-C03)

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
