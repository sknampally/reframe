# Feature specification: Build the transaction alternate index

**Feature:** UP-C10 · Unassigned-Programs · Programs not in a business function

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (UP-C10)

As a system administrator, I want an alternate index on the transaction master by processed timestamp, so that programs can read transactions by when they were processed.

Lets transactions be found by the time they were processed, alongside the usual lookup by transaction ID. It serves processing and reporting that work through transactions in processed-time order. It must cover every transaction, allow many transactions to share one processed time, and stay current as transactions change.

**Acceptance scenarios:**

1. **Given** transaction processed timestamp (TRAN-PROC-TS): 2022-07-18-10.15.30.000000; other transactions with same timestamp: 2, **when** the Transaction Alternate Index Build processes these inputs, **then** All three transactions are listed under that one timestamp in the alternate index AWS.M2.CARDDEMO.TRANSACT.VSAM.AIX. (UP-C10-AC-01)
2. **Given** alternate index: defined, **when** the Transaction Alternate Index Build processes these inputs, **then** The path AWS.M2.CARDDEMO.TRANSACT.VSAM.AIX.PATH is created over it. (UP-C10-AC-02)
3. **Given** transaction master records: 300, **when** the Transaction Alternate Index Build processes these inputs, **then** The alternate index holds an entry for each of the 300 transactions by processed timestamp, and the build messages appear in the job output. (UP-C10-AC-03)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C10-N-01**: The system shall let transactions be read by their processed timestamp, covering every transaction, allowing many transactions to share a timestamp and staying current as transactions are added or changed. (restates UP-REQ-F-051, UP-REQ-F-052, UP-REQ-F-053)

## Requirements

### Functional requirements

- **UP-REQ-F-051** (design note): The system shall let transactions be read by their processed timestamp, covering every transaction, allowing many transactions to share a timestamp and staying current as transactions are added or changed. *As built today:* The system shall define an alternate index on the transaction master keyed on the transaction processed timestamp (26 characters starting at position 305), allowing many transactions to share a timestamp and kept up to date automatically when the master changes. Rules: UP-BR-057.
- **UP-REQ-F-052** (design note): The system shall let transactions be read by their processed timestamp, covering every transaction, allowing many transactions to share a timestamp and staying current as transactions are added or changed. *As built today:* The system shall define a path (AWS.M2.CARDDEMO.TRANSACT.VSAM.AIX.PATH) relating the alternate index to the transaction master, so programs can read transactions by processed timestamp. Rules: UP-BR-058.
- **UP-REQ-F-053** (design note): The system shall let transactions be read by their processed timestamp, covering every transaction, allowing many transactions to share a timestamp and staying current as transactions are added or changed. *As built today:* The system shall populate the alternate index from all records currently in the transaction master (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS) and report the outcome in the job's printed output. Rules: UP-BR-059.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-057 | Build transaction alternate index | design note | THE Transaction Alternate Index Build SHALL define an alternate index on the transaction master keyed on the transaction processed timestamp (26 characters starting at position 305), allowing many transactions to share a timestamp and kept up to date automatically when the master changes. | medium | app/jcl/TRANIDX.jcl:19-35, app/jcl/TRANIDX.jcl:39-45, app/jcl/TRANIDX.jcl:49-55, app/cpy/CVTRA05Y.cpy:4-18 |
| UP-BR-058 | Build transaction alternate index | design note | THE Transaction Alternate Index Build SHALL define a path (AWS.M2.CARDDEMO.TRANSACT.VSAM.AIX.PATH) relating the alternate index to the transaction master, so programs can read transactions by processed timestamp. | medium | app/jcl/TRANIDX.jcl:19-35, app/jcl/TRANIDX.jcl:39-45, app/jcl/TRANIDX.jcl:49-55, app/cpy/CVTRA05Y.cpy:4-18 |
| UP-BR-059 | Build transaction alternate index | design note | THE Transaction Alternate Index Build SHALL populate the alternate index from all records currently in the transaction master (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS) and report the outcome in the job's printed output. | medium | app/jcl/TRANIDX.jcl:19-35, app/jcl/TRANIDX.jcl:39-45, app/jcl/TRANIDX.jcl:49-55, app/cpy/CVTRA05Y.cpy:4-18 |

### Key entities

None found in the source.

### Needs clarification

None.

### Decision table gaps

None.
