# Feature specification: Reload the account master from the account flat file

**Feature:** MDLBM-C01 · Master Data Loading and Branch Migration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (MDLBM-C01)

As a data administrator, I want the keyed account master rebuilt from the account flat file, so that the core account store holds exactly the accounts supplied in the source file.

Rebuilds the account store from a supplied account file so that it holds exactly the accounts in that file. It is a back-office job run by data administrators to refresh or seed account data. It must never leave old accounts behind or drop any account that the file supplies.

**Acceptance scenarios:**

1. **Given** existing keyed account master: present with old data, **when** the Account Master Load job processes these inputs, **then** The old file is deleted and replaced by a new empty one before loading (MDLBM-C01-AC-01)
2. **Given** flat file records: 50 account records, **when** the Account Master Load job processes these inputs, **then** The keyed account master holds the same 50 accounts, found by account number (MDLBM-C01-AC-02)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **MDLBM-C01-N-01**: The system shall be able to replace the whole account store with exactly the accounts in a supplied account file, starting from an empty store whether or not one existed before, with each account found by its 11-character account number. (restates MDLBM-REQ-F-001, MDLBM-REQ-F-002)

## Requirements

### Functional requirements

- **MDLBM-REQ-F-001** (design note): The system shall be able to replace the whole account store with exactly the accounts in a supplied account file, starting from an empty store whether or not one existed before, with each account found by its 11-character account number. *As built today:* The system shall delete any existing keyed account master (AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS), ignoring a failure because it does not exist, and define a new empty keyed account master with an 11-character account number key and 300-byte records. Rules: MDLBM-BR-001.
- **MDLBM-REQ-F-002** (design note): The system shall be able to replace the whole account store with exactly the accounts in a supplied account file, starting from an empty store whether or not one existed before, with each account found by its 11-character account number. *As built today:* The system shall copy every account record from the account flat file (AWS.M2.CARDDEMO.ACCTDATA.PS) into the newly defined keyed account master, opening both datasets in shared mode. Rules: MDLBM-BR-002.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| MDLBM-BR-001 | Load account master from flat file | design note | THE Account Master Load job SHALL delete any existing keyed account master, ignoring a failure because it does not exist, and define a new empty keyed account master (AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS) with an 11-character account number key and 300-byte records. | medium | app/jcl/ACCTFILE.jcl:22-27, app/jcl/ACCTFILE.jcl:33-49, app/jcl/ACCTFILE.jcl:54-61 |
| MDLBM-BR-002 | Load account master from flat file | design note | THE Account Master Load job SHALL copy every account record from the account flat file (AWS.M2.CARDDEMO.ACCTDATA.PS) into the newly defined keyed account master (AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS), opening both datasets in shared mode. | medium | app/jcl/ACCTFILE.jcl:22-27, app/jcl/ACCTFILE.jcl:33-49, app/jcl/ACCTFILE.jcl:54-61 |

### Key entities

None found in the source.

### Needs clarification

- SME-001: When the account master load runs and the account master store does not exist yet, what should the new system do: stop with an error, create the store, or do something else? (Data migration team) On MDLBM-BR-002.
- SME-002: When an incoming account record has the same account key as a record already in the account master store, should the load replace the stored record, reject the incoming one, or report it? (Data migration team) On MDLBM-BR-002.
- SME-003: Other jobs can read or update the account master store while it is being loaded. Is that intended, or should the new load keep other jobs out until the load finishes? (Batch operations team) On MDLBM-BR-002.

### Decision table gaps

None.
