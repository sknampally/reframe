# Requirements: Set up reference data backup generations (TTRDM-C14)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Transaction Type Reference Data Maintenance · runs as scheduled job · risk medium

## Introduction

A scheduled job for the operations team takes a new backup version of the disclosure group, transaction category and transaction type reference data, so earlier versions can be recovered. It must never take a backup after an earlier step of the job has failed.

**User story:** As an operations team member, I want a job that copies the disclosure group, transaction category and transaction type files into new backup generations, so that earlier versions of the reference data are kept.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C14-N-01**: The system shall keep a new backup version of the disclosure group, transaction category and transaction type reference data each time the backup job runs, keeping up to 5 versions of the transaction types. It shall take no backup when an earlier step of the job did not succeed. (restates TTRDM-REQ-F-137, TTRDM-REQ-F-138, TTRDM-REQ-F-139)

## Requirements

### Requirement 1: TTRDM-REQ-F-137 (design note)

**Business need (TTRDM-C14-N-01):** The system shall keep a new backup version of the disclosure group, transaction category and transaction type reference data each time the backup job runs, keeping up to 5 versions of the transaction types. It shall take no backup when an earlier step of the job did not succeed.

**As built today:** When every earlier step of the backup setup job ended with return code 0, the system shall copy the disclosure group file (AWS.M2.CARDDEMO.DISCGRP.PS) into a new generation of the disclosure group backup (AWS.M2.CARDDEMO.DISCGRP.BKUP) of fixed 50-byte records and catalog it, and otherwise skip the copy.

#### Acceptance criteria

1. When every earlier step of the backup setup job ended with return code 0, the system shall copy the disclosure group file (AWS.M2.CARDDEMO.DISCGRP.PS) into a new generation of the disclosure group backup (AWS.M2.CARDDEMO.DISCGRP.BKUP) of fixed 50-byte records and catalog it, and otherwise skip the copy. (rules TTRDM-BR-151)
2. GIVEN earlier steps return codes: all 0 WHEN the Transaction Reference History Setup processes these inputs THEN The first backup generation of the disclosure groups is created and cataloged. (TTRDM-C14-AC-01; TTRDM-BR-151)
3. GIVEN transaction category group definition return code: 12; disclosure group definition return code: 0 WHEN the Transaction Reference History Setup processes these inputs THEN No disclosure group backup is created. (TTRDM-C14-AC-02; TTRDM-BR-151)

### Requirement 2: TTRDM-REQ-F-138 (design note)

**Business need (TTRDM-C14-N-01):** The system shall keep a new backup version of the disclosure group, transaction category and transaction type reference data each time the backup job runs, keeping up to 5 versions of the transaction types. It shall take no backup when an earlier step of the job did not succeed.

**As built today:** When every earlier step of the backup setup job ended with return code 0, the system shall copy the transaction category file (AWS.M2.CARDDEMO.TRANCATG.PS) into a new generation of the transaction category backup (AWS.M2.CARDDEMO.TRANCATG.PS.BKUP) of fixed 60-byte records and catalog it, and otherwise skip the copy.

#### Acceptance criteria

1. When every earlier step of the backup setup job ended with return code 0, the system shall copy the transaction category file (AWS.M2.CARDDEMO.TRANCATG.PS) into a new generation of the transaction category backup (AWS.M2.CARDDEMO.TRANCATG.PS.BKUP) of fixed 60-byte records and catalog it, and otherwise skip the copy. (rules TTRDM-BR-152)
2. GIVEN earlier steps return codes: all 0 WHEN the Transaction Reference History Setup processes these inputs THEN The first backup generation of the transaction categories is created and cataloged. (TTRDM-C14-AC-03; TTRDM-BR-152)
3. GIVEN transaction type group definition return code: 12 WHEN the Transaction Reference History Setup processes these inputs THEN No transaction category backup is created. (TTRDM-C14-AC-04; TTRDM-BR-152)

### Requirement 3: TTRDM-REQ-F-139 (design note)

**Business need (TTRDM-C14-N-01):** The system shall keep a new backup version of the disclosure group, transaction category and transaction type reference data each time the backup job runs, keeping up to 5 versions of the transaction types. It shall take no backup when an earlier step of the job did not succeed.

**As built today:** When the step that defines the transaction type backup group (up to 5 generations) ended with return code 0, the system shall copy the transaction type file (AWS.M2.CARDDEMO.TRANTYPE.PS) into a new generation of the transaction type backup (AWS.M2.CARDDEMO.TRANTYPE.BKUP) of fixed 60-byte records and catalog it, and otherwise skip the copy.

#### Acceptance criteria

1. When the step that defines the transaction type backup group (up to 5 generations) ended with return code 0, the system shall copy the transaction type file (AWS.M2.CARDDEMO.TRANTYPE.PS) into a new generation of the transaction type backup (AWS.M2.CARDDEMO.TRANTYPE.BKUP) of fixed 60-byte records and catalog it, and otherwise skip the copy. (rules TTRDM-BR-153)
2. GIVEN backup group definition return code: 0 WHEN the Transaction Reference Data Backup Setup processes these inputs THEN The first backup generation of the transaction types is created and cataloged. (TTRDM-C14-AC-05; TTRDM-BR-153)
3. GIVEN backup group definition return code: 12 (group already exists) WHEN the Transaction Reference Data Backup Setup processes these inputs THEN No backup generation is created. (TTRDM-C14-AC-06; TTRDM-BR-153)
