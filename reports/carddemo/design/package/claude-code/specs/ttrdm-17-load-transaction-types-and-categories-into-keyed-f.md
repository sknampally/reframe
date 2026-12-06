# Load transaction types and categories into keyed files (TTRDM-C17)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Transaction Type Reference Data Maintenance · runs as scheduled job · risk medium

## Introduction

A scheduled job for the operations team rebuilds the transaction type and transaction category lookups from the latest reference files, so the application can look up a type by its code and a category by its type and category code. It must load every record from the files and leave nothing from the previous version behind.

**User story:** As an operations team member, I want the transaction type and category flat files loaded into freshly defined keyed files, so that the application can read the reference data by key.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C17-N-01**: The system shall make every transaction type in the latest reference file available for lookup by its type code, rebuilt from that file with nothing kept from the previous version. (restates TTRDM-REQ-F-150, TTRDM-REQ-F-151)
- **TTRDM-C17-N-02**: The system shall make every transaction category in the latest reference file available for lookup by its type code and category code, rebuilt from that file with nothing kept from the previous version. (restates TTRDM-REQ-F-152, TTRDM-REQ-F-153)

## Requirements

### Requirement 1: TTRDM-REQ-F-150 (design note)

**Business need (TTRDM-C17-N-01):** The system shall make every transaction type in the latest reference file available for lookup by its type code, rebuilt from that file with nothing kept from the previous version.

**As built today:** The system shall first delete any existing keyed transaction type file and define a new empty one keyed on the first 2 characters (transaction type code) of each 60-character record, treating the absence of an old file as normal.

#### Acceptance criteria

1. The system shall first delete any existing keyed transaction type file and define a new empty one keyed on the first 2 characters (transaction type code) of each 60-character record, treating the absence of an old file as normal. (rules TTRDM-BR-164)
2. GIVEN existing keyed type file: none WHEN the Transaction Type Reference Load processes these inputs THEN The delete step fails quietly (return code forced to 0) and a new empty keyed file AWS.M2.CARDDEMO.TRANTYPE.VSAM.KSDS is defined. (TTRDM-C17-AC-01; TTRDM-BR-164)

### Requirement 2: TTRDM-REQ-F-151 (design note)

**Business need (TTRDM-C17-N-01):** The system shall make every transaction type in the latest reference file available for lookup by its type code, rebuilt from that file with nothing kept from the previous version.

**As built today:** The system shall copy every record of the transaction type flat file (AWS.M2.CARDDEMO.TRANTYPE.PS, read with shared access) into the newly defined keyed transaction type file, held for exclusive use during the load.

#### Acceptance criteria

1. The system shall copy every record of the transaction type flat file (AWS.M2.CARDDEMO.TRANTYPE.PS, read with shared access) into the newly defined keyed transaction type file, held for exclusive use during the load. (rules TTRDM-BR-165)
2. GIVEN a transaction type reference file holding 7 records, for type codes '01' to '07' WHEN the transaction type reference load runs THEN the newly built transaction type lookup holds exactly those 7 records, each unchanged, and the reference file is left unchanged (TTRDM-C17-AC-04; TTRDM-BR-165)

### Requirement 3: TTRDM-REQ-F-152 (design note)

**Business need (TTRDM-C17-N-02):** The system shall make every transaction category in the latest reference file available for lookup by its type code and category code, rebuilt from that file with nothing kept from the previous version.

**As built today:** The system shall first delete any existing keyed transaction category file and define a new empty one keyed on the first 6 characters of each 60-character record (transaction type code and category code), treating the absence of an old file as normal.

#### Acceptance criteria

1. The system shall first delete any existing keyed transaction category file and define a new empty one keyed on the first 6 characters of each 60-character record (transaction type code and category code), treating the absence of an old file as normal. (rules TTRDM-BR-166)
2. GIVEN existing keyed category file: none WHEN the Transaction Category Reference Load processes these inputs THEN The delete step fails quietly (return code forced to 0) and a new empty keyed file AWS.M2.CARDDEMO.TRANCATG.VSAM.KSDS is defined. (TTRDM-C17-AC-02; TTRDM-BR-166)
3. GIVEN existing keyed category file: present with old categories WHEN the Transaction Category Reference Load processes these inputs THEN The old file is deleted and replaced by a new empty one before loading. (TTRDM-C17-AC-03; TTRDM-BR-166)

### Requirement 4: TTRDM-REQ-F-153 (design note)

**Business need (TTRDM-C17-N-02):** The system shall make every transaction category in the latest reference file available for lookup by its type code and category code, rebuilt from that file with nothing kept from the previous version.

**As built today:** The system shall copy every record of the transaction category flat file (AWS.M2.CARDDEMO.TRANCATG.PS, read with shared access) into the newly defined keyed transaction category file, held for exclusive use during the load.

#### Acceptance criteria

1. The system shall copy every record of the transaction category flat file (AWS.M2.CARDDEMO.TRANCATG.PS, read with shared access) into the newly defined keyed transaction category file, held for exclusive use during the load. (rules TTRDM-BR-167)
2. GIVEN a transaction category reference file holding 18 records WHEN the transaction category reference load runs THEN the newly built transaction category lookup holds exactly those 18 records, each unchanged, and the reference file is left unchanged (TTRDM-C17-AC-05; TTRDM-BR-167)

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-164 | Load transaction type master from flat file | design note | THE Transaction Type Reference Load SHALL first delete any existing keyed transaction type file and define a new empty one keyed on the first 2 characters (transaction type code) of each 60-character record, treating the absence of an old file as normal. | medium | app/jcl/TRANTYPE.jcl:22-28, app/jcl/TRANTYPE.jcl:33-50, app/jcl/TRANTYPE.jcl:54-62 |
| TTRDM-BR-165 | Load transaction type master from flat file | design note | THE Transaction Type Reference Load SHALL copy every record of the transaction type flat file (AWS.M2.CARDDEMO.TRANTYPE.PS, read with shared access) into the newly defined keyed transaction type file, held for exclusive use during the load. | medium | app/jcl/TRANTYPE.jcl:22-28, app/jcl/TRANTYPE.jcl:33-50, app/jcl/TRANTYPE.jcl:54-62 |
| TTRDM-BR-166 | Load transaction categories into keyed file | design note | THE Transaction Category Reference Load SHALL first delete any existing keyed transaction category file and define a new empty one keyed on the first 6 characters of each 60-character record (transaction type code and category code), treating the absence of an old file as normal. | medium | app/jcl/TRANCATG.jcl:22-28, app/jcl/TRANCATG.jcl:33-50, app/jcl/TRANCATG.jcl:54-62 |
| TTRDM-BR-167 | Load transaction categories into keyed file | design note | THE Transaction Category Reference Load SHALL copy every record of the transaction category flat file (AWS.M2.CARDDEMO.TRANCATG.PS, read with shared access) into the newly defined keyed transaction category file, held for exclusive use during the load. | medium | app/jcl/TRANCATG.jcl:22-28, app/jcl/TRANCATG.jcl:33-50, app/jcl/TRANCATG.jcl:54-62 |

### Worked examples

- TTRDM-BR-164: existing keyed type file = none → The delete step fails quietly (return code forced to 0) and a new empty keyed file AWS.M2.CARDDEMO.TRANTYPE.VSAM.KSDS is defined.
- TTRDM-BR-166: existing keyed category file = none → The delete step fails quietly (return code forced to 0) and a new empty keyed file AWS.M2.CARDDEMO.TRANCATG.VSAM.KSDS is defined.
- TTRDM-BR-166: existing keyed category file = present with old categories → The old file is deleted and replaced by a new empty one before loading.

## Decision tables

None.

## Design notes

- TTRDM-BR-164: Before loading, the job clears or recreates the transaction type lookup, keyed on the 2-character type code. It treats a missing lookup as normal rather than as an error.
- TTRDM-BR-165: A bulk load copies every record of the transaction type reference file into the keyed lookup. It reads the file without locking others out and blocks other use of the lookup until the load finishes, for example inside one transaction or by swapping in a new table.
- TTRDM-BR-166: Before loading, the job clears or recreates the transaction category lookup, keyed on the type code plus category code (the first 6 characters). It treats a missing lookup as normal rather than as an error.
- TTRDM-BR-167: A bulk load copies every record of the transaction category reference file into the keyed lookup. It reads the file without locking others out and blocks other use of the lookup until the load finishes.

## Open questions

- SME-282: When transaction categories are loaded into the transaction category store, should the store be emptied first? Or should the loaded records be added to, or replace, what is already there? (Reference data owner) On TTRDM-BR-167.
- SME-283: What should happen if the transaction category load fails partway through, or finds a category whose key is already in the store? Can the load safely be run again? (Batch operations) On TTRDM-BR-167.
- SME-291: When transaction types are loaded into the existing transaction type store, what should happen when a type's key is already in the store? Should the record be replaced or kept, or should the load fail? (Reference data owner) On TTRDM-BR-165.
- SME-292: If the transaction type store does not exist, or is in use by someone else when the load starts, should the load fail, wait, or create the store? (Batch operations) On TTRDM-BR-165.
- SME-293: The flat source file and the keyed master store are both called "Transaction type file". What name should each have in the new system? (Data architecture) On TTRDM-BR-165.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (5 in all).
