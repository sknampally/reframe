# Reload the account master from the account flat file (MDLBM-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Master Data Loading and Branch Migration · runs as scheduled job · risk medium

## Introduction

Rebuilds the account store from a supplied account file so that it holds exactly the accounts in that file. It is a back-office job run by data administrators to refresh or seed account data. It must never leave old accounts behind or drop any account that the file supplies.

**User story:** As a data administrator, I want the keyed account master rebuilt from the account flat file, so that the core account store holds exactly the accounts supplied in the source file.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **MDLBM-C01-N-01**: The system shall be able to replace the whole account store with exactly the accounts in a supplied account file, starting from an empty store whether or not one existed before, with each account found by its 11-character account number. (restates MDLBM-REQ-F-001, MDLBM-REQ-F-002)

## Requirements

### Requirement 1: MDLBM-REQ-F-001 (design note)

**Business need (MDLBM-C01-N-01):** The system shall be able to replace the whole account store with exactly the accounts in a supplied account file, starting from an empty store whether or not one existed before, with each account found by its 11-character account number.

**As built today:** The system shall delete any existing keyed account master (AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS), ignoring a failure because it does not exist, and define a new empty keyed account master with an 11-character account number key and 300-byte records.

#### Acceptance criteria

1. The system shall delete any existing keyed account master (AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS), ignoring a failure because it does not exist, and define a new empty keyed account master with an 11-character account number key and 300-byte records. (rules MDLBM-BR-001)
2. GIVEN existing keyed account master: present with old data WHEN the Account Master Load job processes these inputs THEN The old file is deleted and replaced by a new empty one before loading (MDLBM-C01-AC-01; MDLBM-BR-001)

### Requirement 2: MDLBM-REQ-F-002 (design note)

**Business need (MDLBM-C01-N-01):** The system shall be able to replace the whole account store with exactly the accounts in a supplied account file, starting from an empty store whether or not one existed before, with each account found by its 11-character account number.

**As built today:** The system shall copy every account record from the account flat file (AWS.M2.CARDDEMO.ACCTDATA.PS) into the newly defined keyed account master, opening both datasets in shared mode.

#### Acceptance criteria

1. The system shall copy every account record from the account flat file (AWS.M2.CARDDEMO.ACCTDATA.PS) into the newly defined keyed account master, opening both datasets in shared mode. (rules MDLBM-BR-002)
2. GIVEN flat file records: 50 account records WHEN the Account Master Load job processes these inputs THEN The keyed account master holds the same 50 accounts, found by account number (MDLBM-C01-AC-02; MDLBM-BR-002)

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| MDLBM-BR-001 | Load account master from flat file | design note | THE Account Master Load job SHALL delete any existing keyed account master, ignoring a failure because it does not exist, and define a new empty keyed account master (AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS) with an 11-character account number key and 300-byte records. | medium | app/jcl/ACCTFILE.jcl:22-27, app/jcl/ACCTFILE.jcl:33-49, app/jcl/ACCTFILE.jcl:54-61 |
| MDLBM-BR-002 | Load account master from flat file | design note | THE Account Master Load job SHALL copy every account record from the account flat file (AWS.M2.CARDDEMO.ACCTDATA.PS) into the newly defined keyed account master (AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS), opening both datasets in shared mode. | medium | app/jcl/ACCTFILE.jcl:22-27, app/jcl/ACCTFILE.jcl:33-49, app/jcl/ACCTFILE.jcl:54-61 |

### Worked examples

- MDLBM-BR-001: existing keyed account master = present with old data → The old file is deleted and replaced by a new empty one before loading
- MDLBM-BR-002: flat file records = 50 account records → The keyed account master holds the same 50 accounts, found by account number

## Decision tables

None.

## Design notes

- MDLBM-BR-001: A scheduled reload job first empties or recreates the account table, keyed on the 11-character account number. If no previous table or data exists, the job carries on without treating that as an error.
- MDLBM-BR-002: Bulk-insert every record of the account source file into the emptied account table, without blocking other readers of the source file.

## Open questions

- SME-001: When the account master load runs and the account master store does not exist yet, what should the new system do: stop with an error, create the store, or do something else? (Data migration team) On MDLBM-BR-002.
- SME-002: When an incoming account record has the same account key as a record already in the account master store, should the load replace the stored record, reject the incoming one, or report it? (Data migration team) On MDLBM-BR-002.
- SME-003: Other jobs can read or update the account master store while it is being loaded. Is that intended, or should the new load keep other jobs out until the load finishes? (Batch operations team) On MDLBM-BR-002.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (2 in all).
