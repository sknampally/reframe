# Requirements: Extract transaction types and categories to reference files (TTRDM-C16)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Transaction Type Reference Data Maintenance · runs as scheduled job · risk medium

## Introduction

A scheduled job for the operations team first keeps a backup of the previous transaction type and category reference files, then publishes fresh files of every transaction type and category from the database, for loading elsewhere. It must never replace a reference file before the previous one is safely backed up, and never leave a partial file behind when an extract fails.

**User story:** As an operations team member, I want the transaction type and category tables extracted to flat reference files after backing up the previous files, so that the latest reference data can be loaded elsewhere and the old version is kept.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C16-N-01**: The system shall keep the previous transaction type and transaction category reference files as new backup versions, keeping the last 5 of each, before replacing them. (restates TTRDM-REQ-F-142, TTRDM-REQ-F-143)
- **TTRDM-C16-N-02**: The system shall replace the previous reference files only after both backups have succeeded. (restates TTRDM-REQ-F-144)
- **TTRDM-C16-N-03**: The system shall publish a reference file with every transaction type, in type code order, and one with every transaction category, in type code and category order, from the current reference data. (restates TTRDM-REQ-F-145, TTRDM-REQ-F-147)
- **TTRDM-C16-N-04**: The system shall write each transaction type as its type code, its description padded to 50 characters and '00000000'. It shall write each transaction category as its type code, its category code, its description padded to 50 characters and '0000'. (restates TTRDM-REQ-F-146, TTRDM-REQ-F-148)
- **TTRDM-C16-N-05**: The system shall publish a reference file only when its extract completes, and discard the file when the extract fails. (restates TTRDM-REQ-F-149)

## Requirements

### Requirement 1: TTRDM-REQ-F-142 (design note)

**Business need (TTRDM-C16-N-01):** The system shall keep the previous transaction type and transaction category reference files as new backup versions, keeping the last 5 of each, before replacing them.

**As built today:** The system shall first copy the previous transaction type file AWS.M2.CARDDEMO.TRANTYPE.PS into a new cataloged generation of AWS.M2.CARDDEMO.TRANTYPE.BKUP, of fixed 60-byte records, which keeps the last 5 generations.

#### Acceptance criteria

1. The system shall first copy the previous transaction type file AWS.M2.CARDDEMO.TRANTYPE.PS into a new cataloged generation of AWS.M2.CARDDEMO.TRANTYPE.BKUP, of fixed 60-byte records, which keeps the last 5 generations. (rules TTRDM-BR-156)
2. GIVEN existing backup generations: 5 WHEN the transaction type reference extract processes these inputs THEN A sixth generation is created from TRANTYPE.PS and the oldest is scratched. (TTRDM-C16-AC-01; TTRDM-BR-156)

### Requirement 2: TTRDM-REQ-F-143 (design note)

**Business need (TTRDM-C16-N-01):** The system shall keep the previous transaction type and transaction category reference files as new backup versions, keeping the last 5 of each, before replacing them.

**As built today:** When the transaction type backup ended with return code 0, the system shall copy the previous transaction category file AWS.M2.CARDDEMO.TRANCATG.PS into a new cataloged generation of AWS.M2.CARDDEMO.TRANCATG.PS.BKUP, of fixed 60-byte records, which keeps the last 5 generations.

#### Acceptance criteria

1. When the transaction type backup ended with return code 0, the system shall copy the previous transaction category file AWS.M2.CARDDEMO.TRANCATG.PS into a new cataloged generation of AWS.M2.CARDDEMO.TRANCATG.PS.BKUP, of fixed 60-byte records, which keeps the last 5 generations. (rules TTRDM-BR-157)
2. GIVEN transaction type backup return code: 0 WHEN the transaction type reference extract processes these inputs THEN A new category backup generation is created. (TTRDM-C16-AC-02; TTRDM-BR-157)
3. GIVEN transaction type backup return code: 4 WHEN the transaction type reference extract processes these inputs THEN The category backup is skipped. (TTRDM-C16-AC-03; TTRDM-BR-157)

### Requirement 3: TTRDM-REQ-F-144 (design note)

**Business need (TTRDM-C16-N-02):** The system shall replace the previous reference files only after both backups have succeeded.

**As built today:** When both backups ended with return code 0, the system shall delete the previous run's files AWS.M2.CARDDEMO.TRANTYPE.PS and AWS.M2.CARDDEMO.TRANCATG.PS.

#### Acceptance criteria

1. When both backups ended with return code 0, the system shall delete the previous run's files AWS.M2.CARDDEMO.TRANTYPE.PS and AWS.M2.CARDDEMO.TRANCATG.PS. (rules TTRDM-BR-158)
2. GIVEN backup return codes: 0 and 0 WHEN the transaction type reference extract processes these inputs THEN Both previous reference files are deleted. (TTRDM-C16-AC-04; TTRDM-BR-158)

### Requirement 4: TTRDM-REQ-F-145 (business rule)

**Business need (TTRDM-C16-N-03):** The system shall publish a reference file with every transaction type, in type code order, and one with every transaction category, in type code and category order, from the current reference data.

**As built today:** When every earlier step, including that deletion, ended with return code 0, the system shall write every transaction type, ordered by type code, to a new file AWS.M2.CARDDEMO.TRANTYPE.PS.

#### Acceptance criteria

1. When every earlier step, including that deletion, ended with return code 0, the system shall write every transaction type, ordered by type code, to a new file AWS.M2.CARDDEMO.TRANTYPE.PS. (rules TTRDM-BR-159)
2. GIVEN earlier return codes: all 0 WHEN the transaction type extract processes these inputs THEN The transaction type file is rebuilt from the table. (TTRDM-C16-AC-05; TTRDM-BR-159)
3. GIVEN category backup return code: 4 WHEN the transaction type extract processes these inputs THEN The transaction type extract is skipped. (TTRDM-C16-AC-06; TTRDM-BR-159)

### Requirement 5: TTRDM-REQ-F-146 (design note)

**Business need (TTRDM-C16-N-04):** The system shall write each transaction type as its type code, its description padded to 50 characters and '00000000'. It shall write each transaction category as its type code, its category code, its description padded to 50 characters and '0000'.

**As built today:** The system shall write each transaction type as one 60-character record: type code, the description padded to 50 characters, and '00000000'.

#### Acceptance criteria

1. The system shall write each transaction type as one 60-character record: type code, the description padded to 50 characters, and '00000000'. (rules TTRDM-BR-160)
2. GIVEN transaction type '01' with description 'Purchase' WHEN the transaction type extract writes it THEN the file holds one 60-character record: '01', then 'Purchase' padded with spaces to 50 characters, then '00000000' (TTRDM-C16-AC-10; TTRDM-BR-160)

### Requirement 6: TTRDM-REQ-F-147 (business rule)

**Business need (TTRDM-C16-N-03):** The system shall publish a reference file with every transaction type, in type code order, and one with every transaction category, in type code and category order, from the current reference data.

**As built today:** When no earlier step of the reference extract ended with a return code above 4, the system shall write every row of the transaction type category table, ordered by type code and category, to a new file AWS.M2.CARDDEMO.TRANCATG.PS.

#### Acceptance criteria

1. When no earlier step of the reference extract ended with a return code above 4, the system shall write every row of the transaction type category table, ordered by type code and category, to a new file AWS.M2.CARDDEMO.TRANCATG.PS. (rules TTRDM-BR-161)
2. GIVEN highest earlier return code: 4 WHEN the transaction category extract processes these inputs THEN The category extract runs. (TTRDM-C16-AC-07; TTRDM-BR-161)
3. GIVEN highest earlier return code: 8 WHEN the transaction category extract processes these inputs THEN The category extract is skipped. (TTRDM-C16-AC-08; TTRDM-BR-161)

### Requirement 7: TTRDM-REQ-F-148 (design note)

**Business need (TTRDM-C16-N-04):** The system shall write each transaction type as its type code, its description padded to 50 characters and '00000000'. It shall write each transaction category as its type code, its category code, its description padded to 50 characters and '0000'.

**As built today:** The system shall write each transaction category as one 60-character record: type code, category code, the description padded to 50 characters, and '0000'.

#### Acceptance criteria

1. The system shall write each transaction category as one 60-character record: type code, category code, the description padded to 50 characters, and '0000'. (rules TTRDM-BR-162)
2. GIVEN transaction category '0001' of transaction type '01' with description 'Regular Sales Draft' WHEN the transaction category extract writes it THEN the file holds one 60-character record: '01', then '0001', then 'Regular Sales Draft' padded with spaces to 50 characters, then '0000' (TTRDM-C16-AC-11; TTRDM-BR-162)

### Requirement 8: TTRDM-REQ-F-149 (error handling)

**Business need (TTRDM-C16-N-05):** The system shall publish a reference file only when its extract completes, and discard the file when the extract fails.

**As built today:** If a transaction type or transaction category extract step abends, then the system shall delete the new file, and otherwise catalog it when the step ends normally.

#### Acceptance criteria

1. If a transaction type or transaction category extract step abends, then the system shall delete the new file, and otherwise catalog it when the step ends normally. (rules TTRDM-BR-163, TTRDM-BR-160)
2. GIVEN step outcome: abend WHEN the transaction category extract processes these inputs THEN AWS.M2.CARDDEMO.TRANCATG.PS is deleted. (TTRDM-C16-AC-09; TTRDM-BR-163)
