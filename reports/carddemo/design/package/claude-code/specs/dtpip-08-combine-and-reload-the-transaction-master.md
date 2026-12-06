# Combine and reload the transaction master (DTPIP-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Daily Transaction Processing and Interest Posting · runs as scheduled job · risk medium

## Introduction

Posted transactions and the system-generated interest transactions are combined into one transaction history in transaction ID order, which can then be searched by transaction ID or by the time each was processed. Reports and customer service read this history, so it must never lose or duplicate a transaction, and a failed combine must leave no partial result.

**User story:** As a batch operations analyst, I want backed-up and system-generated transactions combined in transaction ID order and loaded into the keyed transaction master with a processed-time index, so that all transactions can be looked up by ID or processed time.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **DTPIP-C08-N-01**: The system shall keep one transaction history holding both the posted transactions and the system-generated transactions, in ascending transaction ID order. (restates DTPIP-REQ-F-044, DTPIP-REQ-F-046)
- **DTPIP-C08-N-02**: The system shall keep a combined history only when combining completes, and discard it when combining fails. (restates DTPIP-REQ-F-045)
- **DTPIP-C08-N-03**: The system shall still load the combined transactions into the history when combining completes with a warning rather than failing. (restates DTPIP-REQ-F-047)
- **DTPIP-C08-N-04**: The system shall be able to set up the transaction history from the initial daily transaction data. (restates DTPIP-REQ-F-048)
- **DTPIP-C08-N-05**: The system shall let transactions be found by the time they were processed, where several transactions may share the same time. (restates DTPIP-REQ-F-049)

## Requirements

### Requirement 1: DTPIP-REQ-F-044 (design note)

**Business need (DTPIP-C08-N-01):** The system shall keep one transaction history holding both the posted transactions and the system-generated transactions, in ascending transaction ID order.

**As built today:** The system shall merge the latest transaction backup and the latest system-generated transactions into a new generation of the combined transaction file, sorted by ascending transaction ID (first 16 characters).

#### Acceptance criteria

1. The system shall merge the latest transaction backup and the latest system-generated transactions into a new generation of the combined transaction file, sorted by ascending transaction ID (first 16 characters). (rules DTPIP-BR-049)
2. GIVEN backup transaction ID: 0000000000000005; system-generated transaction ID: 0000000000000003 WHEN the transaction combine job processes these inputs THEN The combined file lists 0000000000000003 before 0000000000000005. (DTPIP-C08-AC-01; DTPIP-BR-049)

### Requirement 2: DTPIP-REQ-F-045 (error handling)

**Business need (DTPIP-C08-N-02):** The system shall keep a combined history only when combining completes, and discard it when combining fails.

**As built today:** When the sort step completes, the system shall catalog the new combined file, and when the step abends it shall delete it.

#### Acceptance criteria

1. When the sort step completes, the system shall catalog the new combined file, and when the step abends it shall delete it. (rules DTPIP-BR-050)
2. GIVEN sort step: abends WHEN the transaction combine job processes these inputs THEN No new generation of the combined file is kept. (DTPIP-C08-AC-02; DTPIP-BR-050)

### Requirement 3: DTPIP-REQ-F-046 (design note)

**Business need (DTPIP-C08-N-01):** The system shall keep one transaction history holding both the posted transactions and the system-generated transactions, in ascending transaction ID order.

**As built today:** The system shall, after the sort step, copy every record of the new combined transaction file into the keyed transaction master.

#### Acceptance criteria

1. The system shall, after the sort step, copy every record of the new combined transaction file into the keyed transaction master. (rules DTPIP-BR-051)
2. GIVEN combined file: 1,200 transactions WHEN the transaction combine job processes these inputs THEN All 1,200 transactions are loaded into the transaction master. (DTPIP-C08-AC-03; DTPIP-BR-051)

### Requirement 4: DTPIP-REQ-F-047 (error handling)

**Business need (DTPIP-C08-N-03):** The system shall still load the combined transactions into the history when combining completes with a warning rather than failing.

**As built today:** When the sort step ends with a non-zero return code without abending, the system shall still run the load into the transaction master.

#### Acceptance criteria

1. When the sort step ends with a non-zero return code without abending, the system shall still run the load into the transaction master. (rules DTPIP-BR-052)
2. GIVEN sort step return code: 4 WHEN the transaction combine job processes these inputs THEN The load step still copies the combined file into the transaction master. (DTPIP-C08-AC-04; DTPIP-BR-052)

### Requirement 5: DTPIP-REQ-F-048 (design note)

**Business need (DTPIP-C08-N-04):** The system shall be able to set up the transaction history from the initial daily transaction data.

**As built today:** The system shall copy every record of the initial daily transaction file into the newly defined keyed transaction master, opening both files shared.

#### Acceptance criteria

1. The system shall copy every record of the initial daily transaction file into the newly defined keyed transaction master, opening both files shared. (rules DTPIP-BR-053)
2. GIVEN initial daily transaction file: 300 records WHEN the transaction master rebuild job processes these inputs THEN The transaction master holds the 300 transactions, keyed by the 16-character transaction ID. (DTPIP-C08-AC-05; DTPIP-BR-053)

### Requirement 6: DTPIP-REQ-F-049 (design note)

**Business need (DTPIP-C08-N-05):** The system shall let transactions be found by the time they were processed, where several transactions may share the same time.

**As built today:** The system shall, after loading the transaction master, build an alternate index keyed on the 26-character processed timestamp, allowing duplicate timestamps, so transactions can be found by processed time.

#### Acceptance criteria

1. The system shall, after loading the transaction master, build an alternate index keyed on the 26-character processed timestamp, allowing duplicate timestamps, so transactions can be found by processed time. (rules DTPIP-BR-054)
2. GIVEN transaction 1 processed timestamp: 2022-07-18 10:15:00.000000; transaction 2 processed timestamp: 2022-07-18 10:15:00.000000 WHEN the transaction master rebuild job processes these inputs THEN Both transactions are indexed under the same processed timestamp in the alternate index. (DTPIP-C08-AC-06; DTPIP-BR-054)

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
