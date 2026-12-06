# Requirements: Back up and replicate the FTP test file (SOAA-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Technical · System Operations and Application Administration · runs as scheduled job · risk low

## Introduction

A scheduled job copies all of the FTP test data into its backup, then copies the backup into a second copy kept for the internal-reader job. No record may be lost in either copy. Other jobs must still be able to use the files while the copies run.

**User story:** As a system operator, I want the FTP test file copied into its backup and the backup copied into the internal-reader copy, so that copies of the FTP test data are kept while other jobs can still use the files.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **SOAA-C06-N-01**: The system shall keep a backup holding every record of the FTP test data, taken without stopping other jobs from using the data or the backup during the copy. (restates SOAA-REQ-F-059, SOAA-REQ-N-003)
- **SOAA-C06-N-02**: The system shall copy every record of the FTP test backup into the internal-reader copy, without stopping other jobs from using either during the copy. (restates SOAA-REQ-F-060, SOAA-REQ-N-004)

## Requirements

### Requirement 1: SOAA-REQ-F-059 (design note)

**Business need (SOAA-C06-N-01):** The system shall keep a backup holding every record of the FTP test data, taken without stopping other jobs from using the data or the backup during the copy.

**As built today:** The system shall copy every record of the FTP test file (AWS.M2.CARDEMO.FTP.TEST) into the existing backup file (AWS.M2.CARDEMO.FTP.TEST.BKUP).

#### Acceptance criteria

1. The system shall copy every record of the FTP test file (AWS.M2.CARDEMO.FTP.TEST) into the existing backup file (AWS.M2.CARDEMO.FTP.TEST.BKUP). (rules SOAA-BR-061)
2. GIVEN FTP test file: 120 records; backup file: already exists WHEN the FTP test file backup step processes these inputs THEN The 120 records are copied into AWS.M2.CARDEMO.FTP.TEST.BKUP. (SOAA-C06-AC-01; SOAA-BR-061)

### Requirement 2: SOAA-REQ-N-003 (design note)

**Business need (SOAA-C06-N-01):** The system shall keep a backup holding every record of the FTP test data, taken without stopping other jobs from using the data or the backup during the copy.

**As built today:** The system shall open both the FTP test file and its backup file shared during the backup copy so that other jobs can use them during the copy.

#### Acceptance criteria

1. The system shall open both the FTP test file and its backup file shared during the backup copy so that other jobs can use them during the copy. (rules SOAA-BR-061)
2. GIVEN Another job is reading the FTP test file AWS.M2.CARDEMO.FTP.TEST and its backup AWS.M2.CARDEMO.FTP.TEST.BKUP WHEN The backup copy runs THEN The copy completes without waiting for the other job, and the other job keeps its access to both files during the copy (SOAA-C06-AC-03; SOAA-BR-061)

### Requirement 3: SOAA-REQ-F-060 (design note)

**Business need (SOAA-C06-N-02):** The system shall copy every record of the FTP test backup into the internal-reader copy, without stopping other jobs from using either during the copy.

**As built today:** The system shall copy every record of the FTP test backup data set (AWS.M2.CARDEMO.FTP.TEST.BKUP) into the existing internal-reader copy data set (AWS.M2.CARDEMO.FTP.TEST.BKUP.INTRDR).

#### Acceptance criteria

1. The system shall copy every record of the FTP test backup data set (AWS.M2.CARDEMO.FTP.TEST.BKUP) into the existing internal-reader copy data set (AWS.M2.CARDEMO.FTP.TEST.BKUP.INTRDR). (rules SOAA-BR-062)
2. GIVEN FTP test backup records: 250; Internal-reader copy: already catalogued WHEN the FTP test backup replication job processes these inputs THEN The 250 records are copied into AWS.M2.CARDEMO.FTP.TEST.BKUP.INTRDR. (SOAA-C06-AC-02; SOAA-BR-062)

### Requirement 4: SOAA-REQ-N-004 (design note)

**Business need (SOAA-C06-N-02):** The system shall copy every record of the FTP test backup into the internal-reader copy, without stopping other jobs from using either during the copy.

**As built today:** The system shall open both the FTP test backup data set and the internal-reader copy data set in shared mode during the replication copy.

#### Acceptance criteria

1. The system shall open both the FTP test backup data set and the internal-reader copy data set in shared mode during the replication copy. (rules SOAA-BR-062)
2. GIVEN Another job is reading the FTP test backup AWS.M2.CARDEMO.FTP.TEST.BKUP and the internal-reader copy AWS.M2.CARDEMO.FTP.TEST.BKUP.INTRDR WHEN The replication copy runs THEN The copy completes without waiting for the other job, and the other job keeps its access to both data sets during the copy (SOAA-C06-AC-04; SOAA-BR-062)
