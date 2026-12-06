# Requirements: Reload disclosure group and category balance masters (DTPIP-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of DTPIP-C06 Calculate monthly interest per category balance.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

Transaction Processing · Daily Transaction Processing and Interest Posting · runs as scheduled job · risk high

## Introduction

Before interest is calculated, the interest rates for each disclosure group and the category balances are fully replaced from their latest source data, so the calculation reads current rates and balances. It must never leave a mix of old and new rates or balances.

**User story:** As a batch operations analyst, I want the disclosure group and transaction category balance keyed files recreated and loaded from their flat files, so that interest calculation reads current rates and balances.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **DTPIP-C09-N-01**: The system shall calculate interest from disclosure group rates fully replaced from their latest source before the run, looked up by group, transaction type and category. (restates DTPIP-REQ-F-050, DTPIP-REQ-F-051)
- **DTPIP-C09-N-02**: The system shall calculate interest from category balances fully replaced from their latest source before the run, looked up by account, transaction type and category. (restates DTPIP-REQ-F-052, DTPIP-REQ-F-053)

## Requirements

### Requirement 1: DTPIP-REQ-F-050 (design note)

**Business need (DTPIP-C09-N-01):** The system shall calculate interest from disclosure group rates fully replaced from their latest source before the run, looked up by group, transaction type and category.

**As built today:** The system shall delete any existing keyed disclosure group file, treating a missing file as success, and then define it again empty, keyed on the first 16 characters of each 50-character record.

#### Acceptance criteria

1. The system shall delete any existing keyed disclosure group file, treating a missing file as success, and then define it again empty, keyed on the first 16 characters of each 50-character record. (rules DTPIP-BR-055)
2. GIVEN Keyed disclosure group file: exists from last week's run WHEN the Disclosure Group Master Load processes these inputs THEN The old file is deleted and a new empty keyed file is defined before the load (DTPIP-C09-AC-01; DTPIP-BR-055)
3. GIVEN Keyed disclosure group file: does not exist WHEN the Disclosure Group Master Load processes these inputs THEN The delete fails quietly, the job carries on, and a new empty keyed file is defined (DTPIP-C09-AC-02; DTPIP-BR-055)

### Requirement 2: DTPIP-REQ-F-051 (design note)

**Business need (DTPIP-C09-N-01):** The system shall calculate interest from disclosure group rates fully replaced from their latest source before the run, looked up by group, transaction type and category.

**As built today:** The system shall copy every record from the disclosure group flat file, read under shared access, into the newly defined keyed disclosure group file, held for exclusive use during the copy.

#### Acceptance criteria

1. The system shall copy every record from the disclosure group flat file, read under shared access, into the newly defined keyed disclosure group file, held for exclusive use during the copy. (rules DTPIP-BR-056)
2. GIVEN Flat file records: 51 disclosure group records WHEN the Disclosure Group Master Load processes these inputs THEN The keyed disclosure group file holds the same 51 records, retrievable by their 16-character key (DTPIP-C09-AC-03; DTPIP-BR-056)

### Requirement 3: DTPIP-REQ-F-052 (design note)

**Business need (DTPIP-C09-N-02):** The system shall calculate interest from category balances fully replaced from their latest source before the run, looked up by account, transaction type and category.

**As built today:** The system shall delete any existing transaction category balance master, ignoring a 'not found' result when there is no master to delete, and recreate it empty, keyed on the first 17 bytes of 50-byte records.

#### Acceptance criteria

1. The system shall delete any existing transaction category balance master, ignoring a 'not found' result when there is no master to delete, and recreate it empty, keyed on the first 17 bytes of 50-byte records. (rules DTPIP-BR-057)
2. GIVEN existing master: present with 120 balance records WHEN the Transaction Category Balance Refresh job processes these inputs THEN The master is deleted and redefined empty before the load, so none of the 120 old records remain. (DTPIP-C09-AC-04; DTPIP-BR-057)
3. GIVEN existing master: absent WHEN the Transaction Category Balance Refresh job processes these inputs THEN The delete fails quietly (return code forced to 0) and the job goes on to define the master. (DTPIP-C09-AC-05; DTPIP-BR-057)

### Requirement 4: DTPIP-REQ-F-053 (design note)

**Business need (DTPIP-C09-N-02):** The system shall calculate interest from category balances fully replaced from their latest source before the run, looked up by account, transaction type and category.

**As built today:** The system shall copy every record of the flat category balance file, read in shared mode, into the newly defined keyed category balance master, held for exclusive use during the load.

#### Acceptance criteria

1. The system shall copy every record of the flat category balance file, read in shared mode, into the newly defined keyed category balance master, held for exclusive use during the load. (rules DTPIP-BR-058)
2. GIVEN flat file records: 50 category balance records WHEN the Transaction Category Balance Refresh job processes these inputs THEN The keyed master holds the same 50 records after the job, and they can be looked up by account, type and category key. (DTPIP-C09-AC-06; DTPIP-BR-058)
