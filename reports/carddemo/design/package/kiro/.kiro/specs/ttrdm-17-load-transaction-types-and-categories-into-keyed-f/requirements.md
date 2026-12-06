# Requirements: Load transaction types and categories into keyed files (TTRDM-C17)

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
