# Design: Run batch transaction type maintenance (TTRDM-C15)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

A scheduled job lets the operations team add, update and delete many transaction types at once from a file of requests, without using the online screen. It must read each request's action, type code and description exactly as given, and never apply a comment line as a change.

Runs as scheduled job.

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