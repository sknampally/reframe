# Requirements: Reload the account master from the account flat file (MDLBM-C01)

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
