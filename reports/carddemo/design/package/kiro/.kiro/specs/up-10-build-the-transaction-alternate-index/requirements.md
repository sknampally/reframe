# Requirements: Build the transaction alternate index (UP-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Programs not in a business function · Unassigned-Programs · runs as scheduled job · risk low

## Introduction

Lets transactions be found by the time they were processed, alongside the usual lookup by transaction ID. It serves processing and reporting that work through transactions in processed-time order. It must cover every transaction, allow many transactions to share one processed time, and stay current as transactions change.

**User story:** As a system administrator, I want an alternate index on the transaction master by processed timestamp, so that programs can read transactions by when they were processed.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C10-N-01**: The system shall let transactions be read by their processed timestamp, covering every transaction, allowing many transactions to share a timestamp and staying current as transactions are added or changed. (restates UP-REQ-F-051, UP-REQ-F-052, UP-REQ-F-053)

## Requirements

### Requirement 1: UP-REQ-F-051 (design note)

**Business need (UP-C10-N-01):** The system shall let transactions be read by their processed timestamp, covering every transaction, allowing many transactions to share a timestamp and staying current as transactions are added or changed.

**As built today:** The system shall define an alternate index on the transaction master keyed on the transaction processed timestamp (26 characters starting at position 305), allowing many transactions to share a timestamp and kept up to date automatically when the master changes.

#### Acceptance criteria

1. The system shall define an alternate index on the transaction master keyed on the transaction processed timestamp (26 characters starting at position 305), allowing many transactions to share a timestamp and kept up to date automatically when the master changes. (rules UP-BR-057)
2. GIVEN transaction processed timestamp (TRAN-PROC-TS): 2022-07-18-10.15.30.000000; other transactions with same timestamp: 2 WHEN the Transaction Alternate Index Build processes these inputs THEN All three transactions are listed under that one timestamp in the alternate index AWS.M2.CARDDEMO.TRANSACT.VSAM.AIX. (UP-C10-AC-01; UP-BR-057)

### Requirement 2: UP-REQ-F-052 (design note)

**Business need (UP-C10-N-01):** The system shall let transactions be read by their processed timestamp, covering every transaction, allowing many transactions to share a timestamp and staying current as transactions are added or changed.

**As built today:** The system shall define a path (AWS.M2.CARDDEMO.TRANSACT.VSAM.AIX.PATH) relating the alternate index to the transaction master, so programs can read transactions by processed timestamp.

#### Acceptance criteria

1. The system shall define a path (AWS.M2.CARDDEMO.TRANSACT.VSAM.AIX.PATH) relating the alternate index to the transaction master, so programs can read transactions by processed timestamp. (rules UP-BR-058)
2. GIVEN alternate index: defined WHEN the Transaction Alternate Index Build processes these inputs THEN The path AWS.M2.CARDDEMO.TRANSACT.VSAM.AIX.PATH is created over it. (UP-C10-AC-02; UP-BR-058)

### Requirement 3: UP-REQ-F-053 (design note)

**Business need (UP-C10-N-01):** The system shall let transactions be read by their processed timestamp, covering every transaction, allowing many transactions to share a timestamp and staying current as transactions are added or changed.

**As built today:** The system shall populate the alternate index from all records currently in the transaction master (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS) and report the outcome in the job's printed output.

#### Acceptance criteria

1. The system shall populate the alternate index from all records currently in the transaction master (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS) and report the outcome in the job's printed output. (rules UP-BR-059)
2. GIVEN transaction master records: 300 WHEN the Transaction Alternate Index Build processes these inputs THEN The alternate index holds an entry for each of the 300 transactions by processed timestamp, and the build messages appear in the job output. (UP-C10-AC-03; UP-BR-059)
