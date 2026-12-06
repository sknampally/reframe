# Design: Combine and reload the transaction master (DTPIP-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Posted transactions and the system-generated interest transactions are combined into one transaction history in transaction ID order, which can then be searched by transaction ID or by the time each was processed. Reports and customer service read this history, so it must never lose or duplicate a transaction, and a failed combine must leave no partial result.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| DTPIP-BR-049 | Combine and order transactions by ID | design note | THE transaction combine job SHALL merge the latest transaction backup (AWS.M2.CARDDEMO.TRANSACT.BKUP) and the latest system-generated transactions (AWS.M2.CARDDEMO.SYSTRAN) into a new generation of the combined transaction file (AWS.M2.CARDDEMO.TRANSACT.COMBINED), sorted by ascending transaction ID (first 16 characters). | medium | app/jcl/COMBTRAN.jcl:22-37 |
| DTPIP-BR-050 | Combine and order transactions by ID | error handling | WHEN the sort step completes, THE transaction combine job SHALL catalog the new combined file, and WHEN the step abends it SHALL delete it. | medium | app/jcl/COMBTRAN.jcl:22-37 |
| DTPIP-BR-051 | Load combined transactions into master | design note | AFTER the sort step, THE transaction combine job SHALL copy every record of the new combined transaction file (AWS.M2.CARDDEMO.TRANSACT.COMBINED) into the keyed transaction master (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS). | medium | app/jcl/COMBTRAN.jcl:41-48 |
| DTPIP-BR-052 | Load combined transactions into master | error handling | WHEN the sort step ends with a non-zero return code without abending, THE transaction combine job SHALL still run the load, because the load step has no condition on the sort's result. | medium | app/jcl/COMBTRAN.jcl:41-48 |
| DTPIP-BR-053 | Load transaction master from daily file | design note | THE transaction master rebuild job SHALL copy every record of the initial daily transaction file (AWS.M2.CARDDEMO.DALYTRAN.PS.INIT) into the newly defined keyed transaction master file (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS), opening both files shared. | medium | app/jcl/TRANFILE.jcl:46-62, app/jcl/TRANFILE.jcl:67-74 |
| DTPIP-BR-054 | Build transaction alternate key index | design note | THE transaction master rebuild job SHALL, after loading the transaction master, build the alternate index (AWS.M2.CARDDEMO.TRANSACT.VSAM.AIX) from the transaction master (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS), keyed on the 26-character processed timestamp and allowing duplicate timestamps, so transactions can be found by processed time. | medium | app/jcl/TRANFILE.jcl:77-91, app/jcl/TRANFILE.jcl:106-111, app/cpy/CVTRA05Y.cpy:16-17 |

### Worked examples

- DTPIP-BR-049: backup transaction ID = 0000000000000005; system-generated transaction ID = 0000000000000003 → The combined file lists 0000000000000003 before 0000000000000005.
- DTPIP-BR-050: sort step = abends → No new generation of the combined file is kept.
- DTPIP-BR-051: combined file = 1,200 transactions → All 1,200 transactions are loaded into the transaction master.
- DTPIP-BR-052: sort step return code = 4 → The load step still copies the combined file into the transaction master.
- DTPIP-BR-053: initial daily transaction file = 300 records → The transaction master holds the 300 transactions, keyed by the 16-character transaction ID.
- DTPIP-BR-054: transaction 1 processed timestamp = 2022-07-18 10:15:00.000000; transaction 2 processed timestamp = 2022-07-18 10:15:00.000000 → Both transactions are indexed under the same processed timestamp in the alternate index.

## Decision tables

None.

## Design notes

- DTPIP-BR-049: A scheduled step that takes the latest backup of posted transactions and the latest system-generated (interest) transactions and merges them in transaction ID order. In a database this is an insert of the system transactions into the transaction table keyed by transaction ID.
- DTPIP-BR-051: Load every combined transaction into the transaction store keyed by transaction ID, as one transactional bulk load.
- DTPIP-BR-053: A one-off initial load (data migration) of the transaction store from the initial daily transaction data, keyed by transaction ID.
- DTPIP-BR-054: A non-unique secondary index on the transaction's processed timestamp, kept up to date by the database rather than rebuilt after each load.

## Open questions

- SME-127: In the nightly transaction batch, the step that loads the combined transaction file into the transaction store runs even if the earlier step that combines and sorts the transactions failed. Should the load be skipped when the combine step fails, so it never runs against a missing or out-of-date file? (Batch operations / business owner) On DTPIP-BR-050, DTPIP-BR-052.
- SME-128: When the combined transaction file is loaded into the transaction store, what should happen to transactions already there: clear the store first, replace records that have the same transaction ID, or reject them as duplicates? (Data owner for transactions) On DTPIP-BR-050, DTPIP-BR-052.
- SME-287: While the transaction store is being loaded, other users can still use it and may see it half-loaded. Should the new system allow this, or keep the store closed to others until the load finishes? (Batch operations / data architecture) On DTPIP-BR-054, DTPIP-BR-053.
- SME-288: When daily transactions are loaded into the transaction store, what should happen to records already in the store? Should they be replaced or kept, or should the load fail? (Business analyst (daily transaction processing)) On DTPIP-BR-054, DTPIP-BR-053.
- SME-289: Which transaction field is the alternate key used to look up transactions, and may two transactions have the same value in it? (Data architecture) On DTPIP-BR-054, DTPIP-BR-053.
- SME-290: If the transaction load fails or finishes only partly, should the alternate-key index still be built? Must the load be restartable? (Batch operations) On DTPIP-BR-054, DTPIP-BR-053.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (6 in all).