# Design: Build the transaction alternate index (UP-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Lets transactions be found by the time they were processed, alongside the usual lookup by transaction ID. It serves processing and reporting that work through transactions in processed-time order. It must cover every transaction, allow many transactions to share one processed time, and stay current as transactions change.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-057 | Build transaction alternate index | design note | THE Transaction Alternate Index Build SHALL define an alternate index on the transaction master keyed on the transaction processed timestamp (26 characters starting at position 305), allowing many transactions to share a timestamp and kept up to date automatically when the master changes. | medium | app/jcl/TRANIDX.jcl:19-35, app/jcl/TRANIDX.jcl:39-45, app/jcl/TRANIDX.jcl:49-55, app/cpy/CVTRA05Y.cpy:4-18 |
| UP-BR-058 | Build transaction alternate index | design note | THE Transaction Alternate Index Build SHALL define a path (AWS.M2.CARDDEMO.TRANSACT.VSAM.AIX.PATH) relating the alternate index to the transaction master, so programs can read transactions by processed timestamp. | medium | app/jcl/TRANIDX.jcl:19-35, app/jcl/TRANIDX.jcl:39-45, app/jcl/TRANIDX.jcl:49-55, app/cpy/CVTRA05Y.cpy:4-18 |
| UP-BR-059 | Build transaction alternate index | design note | THE Transaction Alternate Index Build SHALL populate the alternate index from all records currently in the transaction master (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS) and report the outcome in the job's printed output. | medium | app/jcl/TRANIDX.jcl:19-35, app/jcl/TRANIDX.jcl:39-45, app/jcl/TRANIDX.jcl:49-55, app/cpy/CVTRA05Y.cpy:4-18 |

### Worked examples

- UP-BR-057: transaction processed timestamp (TRAN-PROC-TS) = 2022-07-18-10.15.30.000000; other transactions with same timestamp = 2 → All three transactions are listed under that one timestamp in the alternate index AWS.M2.CARDDEMO.TRANSACT.VSAM.AIX.
- UP-BR-058: alternate index = defined → The path AWS.M2.CARDDEMO.TRANSACT.VSAM.AIX.PATH is created over it.
- UP-BR-059: transaction master records = 300 → The alternate index holds an entry for each of the 300 transactions by processed timestamp, and the build messages appear in the job output.

## Decision tables

None.

## Design notes

- UP-BR-057: A non-unique database index on the transaction processed-timestamp column, maintained automatically on insert and update.
- UP-BR-058: Programs query transactions through that index (ordered or ranged by processed timestamp); no separate access object is needed.
- UP-BR-059: Build the index over all existing transactions as part of the schema migration and record the outcome in the migration log.

## Open questions

None.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (3 in all).