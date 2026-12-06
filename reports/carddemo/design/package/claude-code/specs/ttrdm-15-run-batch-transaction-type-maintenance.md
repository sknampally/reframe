# Run batch transaction type maintenance (TTRDM-C15)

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

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-154 | Run batch transaction type maintenance | design note | THE Transaction Type Maintenance job SHALL run the transaction type maintenance program (COBTUPDT) against database subsystem DAZ1 under plan CARDDEMO, reading the maintenance requests file (INPFILE) with shared access. | medium | app/app-transaction-type-db2/jcl/MNTTRDB2.jcl:5-30 |
| TTRDM-BR-155 | Run batch transaction type maintenance | design note | THE maintenance requests file SHALL carry, per the job's documentation, a request code in column 1 ('A' add, 'D' delete, 'U' update, '*' comment), a numeric transaction type in columns 2-3 and a transaction description in columns 4-53. | medium | app/app-transaction-type-db2/jcl/MNTTRDB2.jcl:5-30 |

### Worked examples

- TTRDM-BR-154: job = MNTTRDB2 submitted → COBTUPDT runs under DB2 subsystem DAZ1, plan CARDDEMO, reading INPFILE

## Decision tables

None.

## Design notes

- TTRDM-BR-154: A scheduled or on-demand batch job reads the request file and applies each request to the transaction type table in the application's database. It opens the request file read-only and shared, so other jobs can still read it.
- TTRDM-BR-155: The job needs a parser for the request file layout: an action code in position 1 (A, D, U or *), a 2-digit numeric type code in positions 2-3, and a description in positions 4-53. The layout can be replaced by a structured import format, as long as each request still carries the same three fields.

## Open questions

- SME-091: In the batch transaction-type maintenance run, what should happen to comment records (lines starting with '*')? Should they just be skipped, or should they be logged or counted? (Business analyst) On TTRDM-BR-155.
- SME-092: When one request in the batch transaction-type maintenance run fails, what should happen to the run? Should the rest of the requests still be processed? Should changes already applied in the run be kept (partial apply, ending with completion code 4) or all rolled back (all-or-nothing)? (Operations) On TTRDM-BR-155.
- SME-093: When a transaction type is added successfully, should the run give any confirmation or counts? And what should happen when the type code being added already exists? (Business analyst) On TTRDM-BR-155.
- SME-094: The legacy batch maintenance run uses database subsystem DAZ1 and application plan CARDDEMO. What target environment and database access should the modernized system use in their place? (Infrastructure team) On TTRDM-BR-155.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (4 in all).
