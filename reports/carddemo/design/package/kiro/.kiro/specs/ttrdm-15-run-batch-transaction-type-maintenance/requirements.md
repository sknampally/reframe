# Requirements: Run batch transaction type maintenance (TTRDM-C15)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Transaction Type Reference Data Maintenance · runs as scheduled job · risk medium

## Introduction

A scheduled job lets the operations team add, update and delete many transaction types at once from a file of requests, without using the online screen. It must read each request's action, type code and description exactly as given, and never apply a comment line as a change.

**User story:** As an operations team member, I want to apply add, update and delete requests for transaction types from a file in batch, so that many reference changes can be made without the online screen.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C15-N-01**: The system shall apply a batch of transaction type add, update and delete requests to the transaction type reference data, without stopping others from reading the request file. (restates TTRDM-REQ-F-140)
- **TTRDM-C15-N-02**: The system shall accept maintenance requests that each give an action ('A' add, 'D' delete, 'U' update, or '*' for a comment), a 2-digit numeric transaction type, and a transaction description of up to 50 characters. (restates TTRDM-REQ-F-141)

## Requirements

### Requirement 1: TTRDM-REQ-F-140 (design note)

**Business need (TTRDM-C15-N-01):** The system shall apply a batch of transaction type add, update and delete requests to the transaction type reference data, without stopping others from reading the request file.

**As built today:** The system shall run the transaction type maintenance program (COBTUPDT) against database subsystem DAZ1 under plan CARDDEMO, reading the maintenance requests file (INPFILE) with shared access.

#### Acceptance criteria

1. The system shall run the transaction type maintenance program (COBTUPDT) against database subsystem DAZ1 under plan CARDDEMO, reading the maintenance requests file (INPFILE) with shared access. (rules TTRDM-BR-154)
2. GIVEN job: MNTTRDB2 submitted WHEN the Transaction Type Maintenance job processes these inputs THEN COBTUPDT runs under DB2 subsystem DAZ1, plan CARDDEMO, reading INPFILE (TTRDM-C15-AC-01; TTRDM-BR-154)

### Requirement 2: TTRDM-REQ-F-141 (design note)

**Business need (TTRDM-C15-N-02):** The system shall accept maintenance requests that each give an action ('A' add, 'D' delete, 'U' update, or '*' for a comment), a 2-digit numeric transaction type, and a transaction description of up to 50 characters.

**As built today:** The system shall read, per the job's documentation, each maintenance request with a request code in column 1 ('A' add, 'D' delete, 'U' update, '*' comment), a numeric transaction type in columns 2-3 and a transaction description in columns 4-53.

#### Acceptance criteria

1. The system shall read, per the job's documentation, each maintenance request with a request code in column 1 ('A' add, 'D' delete, 'U' update, '*' comment), a numeric transaction type in columns 2-3 and a transaction description in columns 4-53. (rules TTRDM-BR-155)
2. GIVEN a maintenance request line 'A01Purchase', with 'A' in column 1, '01' in columns 2-3 and 'Purchase' starting in column 4 and padded to column 53 WHEN the batch transaction type maintenance reads the request THEN it is read as an add request for transaction type 01 with description 'Purchase' (TTRDM-C15-AC-02; TTRDM-BR-155)
3. GIVEN maintenance request lines 'U01Retail Purchase' and 'D07Adjustment' WHEN the batch transaction type maintenance reads them THEN the first is read as an update of transaction type 01 to description 'Retail Purchase', and the second as a delete of transaction type 07 (TTRDM-C15-AC-03; TTRDM-BR-155)
4. GIVEN a maintenance request line with '*' in column 1 WHEN the batch transaction type maintenance reads it THEN it is read as a comment and no transaction type is added, updated or deleted (TTRDM-C15-AC-04; TTRDM-BR-155)
