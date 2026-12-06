# Load the pending authorization database (CAPAM-C18)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Card Authorization and Pending Authorization Management · runs as scheduled job · risk high

## Introduction

Operations administrators reload pending authorization summaries and their authorizations from extract files, to recover or rebuild the pending authorization data. Every authorization must be filed under its own account's summary. Records already present are left unchanged, and any failed insert stops the run with return code 16.

**User story:** As an operations administrator, I want to load pending authorization summaries and their details from extract files into the database, so that the database can be recovered or rebuilt.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C18-N-01**: The system shall rebuild the pending authorization data from a summary extract and a detail extract, loading all account summaries before any authorizations. (restates CAPAM-REQ-F-153, CAPAM-REQ-F-154, CAPAM-REQ-F-155)
- **CAPAM-C18-N-02**: The system shall stop the load with return code 16, showing 'ERROR IN OPENING INFILE1:' or 'ERROR IN OPENING INFILE2:' and 'IMS LOAD ABENDING ...', when an extract cannot be opened. (restates CAPAM-REQ-F-156)
- **CAPAM-C18-N-03**: The system shall add each account summary from the extract, confirming 'ROOT INSERT SUCCESS', leave an existing summary unchanged ('ROOT SEGMENT ALREADY IN DB'), and stop with return code 16 ('ROOT INSERT FAILED :', 'IMS LOAD ABENDING ...') on any other insert failure. (restates CAPAM-REQ-F-157, CAPAM-REQ-F-158, CAPAM-REQ-F-159)
- **CAPAM-C18-N-04**: The system shall file each authorization from the extract under its own account's summary, confirming 'CHILD SEGMENT INSERTED SUCCESS', and shall skip without a message any authorization whose account ID is not numeric or whose account has no summary. (restates CAPAM-REQ-F-161, CAPAM-REQ-F-162, CAPAM-REQ-F-163, CAPAM-REQ-F-164)
- **CAPAM-C18-N-05**: The system shall leave an authorization that already exists unchanged ('CHILD SEGMENT ALREADY IN DB'), and stop with return code 16 ('INSERT CALL FAIL FOR CHILD:', 'IMS LOAD ABENDING ...') on any other insert failure. (restates CAPAM-REQ-F-165, CAPAM-REQ-F-166)
- **CAPAM-C18-N-06**: The system shall report an unreadable extract record ('ERROR READING ROOT SEG INFILE' or 'ERROR READING CHILD SEG INFILE') and carry on with the next one until the end of each extract. (restates CAPAM-REQ-F-160, CAPAM-REQ-F-167)

## Requirements

### Requirement 1: CAPAM-REQ-F-153 (design note)

**Business need (CAPAM-C18-N-01):** The system shall rebuild the pending authorization data from a summary extract and a detail extract, loading all account summaries before any authorizations.

**As built today:** The system shall run the pending authorization load program as a batch message processing program in the online IMS system, using program specification PSBPAUTB.

#### Acceptance criteria

1. The system shall run the pending authorization load program as a batch message processing program in the online IMS system, using program specification PSBPAUTB. (rules CAPAM-BR-166)
2. GIVEN Job: LOADPADB submitted WHEN the pending authorization database load job processes these inputs THEN PAUDBLOD runs under IMS as a BMP with PSB PSBPAUTB. (CAPAM-C18-AC-01; CAPAM-BR-166)

### Requirement 2: CAPAM-REQ-F-154 (design note)

**Business need (CAPAM-C18-N-01):** The system shall rebuild the pending authorization data from a summary extract and a detail extract, loading all account summaries before any authorizations.

**As built today:** The system shall give the load program the shared root-segment extract (AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO) as its first input and the shared child-segment extract (AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO) as its second input.

#### Acceptance criteria

1. The system shall give the load program the shared root-segment extract (AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO) as its first input and the shared child-segment extract (AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO) as its second input. (rules CAPAM-BR-167)
2. GIVEN Root extract: AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO; Child extract: AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO WHEN the pending authorization database load job processes these inputs THEN PAUDBLOD reads pending authorization summaries from the root extract and details from the child extract. (CAPAM-C18-AC-02; CAPAM-BR-167)

### Requirement 3: CAPAM-REQ-F-155 (design note)

**Business need (CAPAM-C18-N-01):** The system shall rebuild the pending authorization data from a summary extract and a detail extract, loading all account summaries before any authorizations.

**As built today:** The system shall first load every pending authorization summary from the summary file until its end of file (status '10'), and only then load the pending authorization details from the detail file.

#### Acceptance criteria

1. The system shall first load every pending authorization summary from the summary file until its end of file (status '10'), and only then load the pending authorization details from the detail file. (rules CAPAM-BR-168)
2. GIVEN Summary file: accounts 00000012345 and 00000067890; Detail file: 3 details WHEN the Pending Authorization Load processes these inputs THEN Both summaries are processed before any of the 3 details is read. (CAPAM-C18-AC-03; CAPAM-BR-168)

### Requirement 4: CAPAM-REQ-F-156 (error handling)

**Business need (CAPAM-C18-N-02):** The system shall stop the load with return code 16, showing 'ERROR IN OPENING INFILE1:' or 'ERROR IN OPENING INFILE2:' and 'IMS LOAD ABENDING ...', when an extract cannot be opened.

**As built today:** If either input file cannot be opened (status other than blank or '00'), then the system shall display 'ERROR IN OPENING INFILE1:' or 'ERROR IN OPENING INFILE2:' with the status, display 'IMS LOAD ABENDING ...' and end with return code 16.

#### Acceptance criteria

1. If either input file cannot be opened (status other than blank or '00'), then the system shall display 'ERROR IN OPENING INFILE1:' or 'ERROR IN OPENING INFILE2:' with the status, display 'IMS LOAD ABENDING ...' and end with return code 16. (rules CAPAM-BR-169)
2. GIVEN Opening the summary extract returns status '35' WHEN The load starts THEN It displays 'ERROR IN OPENING INFILE1:' with '35', then 'IMS LOAD ABENDING ...', and ends with return code 16 (CAPAM-C18-AC-14; CAPAM-BR-169)
3. GIVEN The summary extract opens but opening the detail extract returns status '35' WHEN The load starts THEN It displays 'ERROR IN OPENING INFILE2:' with '35', then 'IMS LOAD ABENDING ...', and ends with return code 16 (CAPAM-C18-AC-15; CAPAM-BR-169)

### Requirement 5: CAPAM-REQ-F-157 (design note)

**Business need (CAPAM-C18-N-03):** The system shall add each account summary from the extract, confirming 'ROOT INSERT SUCCESS', leave an existing summary unchanged ('ROOT SEGMENT ALREADY IN DB'), and stop with return code 16 ('ROOT INSERT FAILED :', 'IMS LOAD ABENDING ...') on any other insert failure.

**As built today:** When a summary record is read, the system shall insert it as a root summary and, if the insert succeeds, display 'ROOT INSERT SUCCESS'.

#### Acceptance criteria

1. When a summary record is read, the system shall insert it as a root summary and, if the insert succeeds, display 'ROOT INSERT SUCCESS'. (rules CAPAM-BR-170)
2. GIVEN Summary account: 00000067890; Already in database: no WHEN the Pending Authorization Summary Load processes these inputs THEN The summary is inserted and 'ROOT INSERT SUCCESS' is displayed. (CAPAM-C18-AC-04; CAPAM-BR-170)

### Requirement 6: CAPAM-REQ-F-158 (error handling)

**Business need (CAPAM-C18-N-03):** The system shall add each account summary from the extract, confirming 'ROOT INSERT SUCCESS', leave an existing summary unchanged ('ROOT SEGMENT ALREADY IN DB'), and stop with return code 16 ('ROOT INSERT FAILED :', 'IMS LOAD ABENDING ...') on any other insert failure.

**As built today:** If a summary being inserted already exists (status 'II'), then the system shall display 'ROOT SEGMENT ALREADY IN DB', leave the existing summary unchanged and continue.

#### Acceptance criteria

1. If a summary being inserted already exists (status 'II'), then the system shall display 'ROOT SEGMENT ALREADY IN DB', leave the existing summary unchanged and continue. (rules CAPAM-BR-171)
2. GIVEN Summary account: 00000012345; Already in database: yes WHEN the Pending Authorization Summary Load processes these inputs THEN 'ROOT SEGMENT ALREADY IN DB' is displayed, the stored summary is not updated and the job continues. (CAPAM-C18-AC-05; CAPAM-BR-171)

### Requirement 7: CAPAM-REQ-F-159 (error handling)

**Business need (CAPAM-C18-N-03):** The system shall add each account summary from the extract, confirming 'ROOT INSERT SUCCESS', leave an existing summary unchanged ('ROOT SEGMENT ALREADY IN DB'), and stop with return code 16 ('ROOT INSERT FAILED :', 'IMS LOAD ABENDING ...') on any other insert failure.

**As built today:** If a summary insert returns any status other than blank or 'II', then the system shall display 'ROOT INSERT FAILED :' with the status, display 'IMS LOAD ABENDING ...' and end the run with return code 16.

#### Acceptance criteria

1. If a summary insert returns any status other than blank or 'II', then the system shall display 'ROOT INSERT FAILED :' with the status, display 'IMS LOAD ABENDING ...' and end the run with return code 16. (rules CAPAM-BR-172)
2. GIVEN Inserting a summary returns a status other than blank or 'II' WHEN The load handles that insert THEN It displays 'ROOT INSERT FAILED :' with the status, then 'IMS LOAD ABENDING ...', and ends the run with return code 16 without loading further records (CAPAM-C18-AC-16; CAPAM-BR-172)

### Requirement 8: CAPAM-REQ-F-160 (error handling)

**Business need (CAPAM-C18-N-06):** The system shall report an unreadable extract record ('ERROR READING ROOT SEG INFILE' or 'ERROR READING CHILD SEG INFILE') and carry on with the next one until the end of each extract.

**As built today:** If a summary file read returns a status other than success or end of file, then the system shall display 'ERROR READING ROOT SEG INFILE' and keep reading.

#### Acceptance criteria

1. If a summary file read returns a status other than success or end of file, then the system shall display 'ERROR READING ROOT SEG INFILE' and keep reading. (rules CAPAM-BR-173)
2. GIVEN Summary file read status: 30 WHEN the Pending Authorization Summary Load processes these inputs THEN 'ERROR READING ROOT SEG INFILE' is displayed and the program reads the summary file again. (CAPAM-C18-AC-06; CAPAM-BR-173)

### Requirement 9: CAPAM-REQ-F-161 (design note)

**Business need (CAPAM-C18-N-04):** The system shall file each authorization from the extract under its own account's summary, confirming 'CHILD SEGMENT INSERTED SUCCESS', and shall skip without a message any authorization whose account ID is not numeric or whose account has no summary.

**As built today:** When a pending authorization detail record is read from the detail file and its account key is numeric, the system shall look up the account's pending authorization summary by that account ID before inserting the detail.

#### Acceptance criteria

1. When a pending authorization detail record is read from the detail file and its account key is numeric, the system shall look up the account's pending authorization summary by that account ID before inserting the detail. (rules CAPAM-BR-174)
2. GIVEN Detail record account key: 00000012345; Summary for 00000012345 in database: yes WHEN the Pending Authorization Detail Load processes these inputs THEN The summary for account 00000012345 is found, 'GU CALL TO ROOT SEG SUCCESS' is displayed and the detail is inserted beneath it. (CAPAM-C18-AC-07; CAPAM-BR-174)

### Requirement 10: CAPAM-REQ-F-162 (business rule)

**Business need (CAPAM-C18-N-04):** The system shall file each authorization from the extract under its own account's summary, confirming 'CHILD SEGMENT INSERTED SUCCESS', and shall skip without a message any authorization whose account ID is not numeric or whose account has no summary.

**As built today:** If a detail record's account key is not numeric, then the system shall skip the record without a message and read the next one.

#### Acceptance criteria

1. If a detail record's account key is not numeric, then the system shall skip the record without a message and read the next one. (rules CAPAM-BR-175)
2. GIVEN Detail record account key: not a valid packed number WHEN the Pending Authorization Detail Load processes these inputs THEN The record is not loaded and no message is displayed. (CAPAM-C18-AC-08; CAPAM-BR-175)

### Requirement 11: CAPAM-REQ-F-163 (design note)

**Business need (CAPAM-C18-N-04):** The system shall file each authorization from the extract under its own account's summary, confirming 'CHILD SEGMENT INSERTED SUCCESS', and shall skip without a message any authorization whose account ID is not numeric or whose account has no summary.

**As built today:** When the account's summary is found, the system shall insert the detail as a child of that summary and display 'CHILD SEGMENT INSERTED SUCCESS'.

#### Acceptance criteria

1. When the account's summary is found, the system shall insert the detail as a child of that summary and display 'CHILD SEGMENT INSERTED SUCCESS'. (rules CAPAM-BR-176)
2. GIVEN Account key: 00000012345; Detail already in database: no WHEN the Pending Authorization Detail Load processes these inputs THEN The detail is stored under account 00000012345 and 'CHILD SEGMENT INSERTED SUCCESS' is displayed. (CAPAM-C18-AC-09; CAPAM-BR-176)

### Requirement 12: CAPAM-REQ-F-164 (error handling)

**Business need (CAPAM-C18-N-04):** The system shall file each authorization from the extract under its own account's summary, confirming 'CHILD SEGMENT INSERTED SUCCESS', and shall skip without a message any authorization whose account ID is not numeric or whose account has no summary.

**As built today:** If the account's summary is not found (or the lookup returns any status other than blank), then the system shall skip the detail without inserting it, without a failure message and without stopping the run.

#### Acceptance criteria

1. If the account's summary is not found (or the lookup returns any status other than blank), then the system shall skip the detail without inserting it, without a failure message and without stopping the run. (rules CAPAM-BR-177)
2. GIVEN Detail record account key: 00000099999; Summary for 00000099999 in database: no (status 'GE') WHEN the Pending Authorization Detail Load processes these inputs THEN The detail is not loaded, no 'ROOT GU CALL FAIL' message appears, and the load goes on to the next detail record. (CAPAM-C18-AC-10; CAPAM-BR-177)

### Requirement 13: CAPAM-REQ-F-165 (error handling)

**Business need (CAPAM-C18-N-05):** The system shall leave an authorization that already exists unchanged ('CHILD SEGMENT ALREADY IN DB'), and stop with return code 16 ('INSERT CALL FAIL FOR CHILD:', 'IMS LOAD ABENDING ...') on any other insert failure.

**As built today:** If the detail being inserted already exists in the database (status 'II'), then the system shall display 'CHILD SEGMENT ALREADY IN DB', leave the existing detail unchanged and continue with the next record.

#### Acceptance criteria

1. If the detail being inserted already exists in the database (status 'II'), then the system shall display 'CHILD SEGMENT ALREADY IN DB', leave the existing detail unchanged and continue with the next record. (rules CAPAM-BR-178)
2. GIVEN Account key: 00000012345; Same detail already in database: yes WHEN the Pending Authorization Detail Load processes these inputs THEN 'CHILD SEGMENT ALREADY IN DB' is displayed, nothing is changed and the load continues. (CAPAM-C18-AC-11; CAPAM-BR-178)

### Requirement 14: CAPAM-REQ-F-166 (error handling)

**Business need (CAPAM-C18-N-05):** The system shall leave an authorization that already exists unchanged ('CHILD SEGMENT ALREADY IN DB'), and stop with return code 16 ('INSERT CALL FAIL FOR CHILD:', 'IMS LOAD ABENDING ...') on any other insert failure.

**As built today:** If the detail insert returns any status other than blank or 'II', then the system shall display 'INSERT CALL FAIL FOR CHILD:' with the status and the key feedback area, display 'IMS LOAD ABENDING ...' and end the run with return code 16.

#### Acceptance criteria

1. If the detail insert returns any status other than blank or 'II', then the system shall display 'INSERT CALL FAIL FOR CHILD:' with the status and the key feedback area, display 'IMS LOAD ABENDING ...' and end the run with return code 16. (rules CAPAM-BR-179)
2. GIVEN An authorization with a numeric account ID whose summary exists, and its insert returns a status other than blank or 'II' WHEN The load handles that insert THEN It displays 'INSERT CALL FAIL FOR CHILD:' with the status and the key feedback area, then 'IMS LOAD ABENDING ...', and ends the run with return code 16 (CAPAM-C18-AC-17; CAPAM-BR-179)

### Requirement 15: CAPAM-REQ-F-167 (error handling)

**Business need (CAPAM-C18-N-06):** The system shall report an unreadable extract record ('ERROR READING ROOT SEG INFILE' or 'ERROR READING CHILD SEG INFILE') and carry on with the next one until the end of each extract.

**As built today:** When the detail file reaches end of file (status '10'), the system shall stop reading details, and when a detail read returns any other non-success status, it shall display 'ERROR READING CHILD SEG INFILE' and keep reading.

#### Acceptance criteria

1. When the detail file reaches end of file (status '10'), the system shall stop reading details, and when a detail read returns any other non-success status, it shall display 'ERROR READING CHILD SEG INFILE' and keep reading. (rules CAPAM-BR-180)
2. GIVEN Detail file read status: 10 WHEN the Pending Authorization Detail Load processes these inputs THEN The detail phase ends and the files are closed. (CAPAM-C18-AC-12; CAPAM-BR-180)
3. GIVEN Detail file read status: 30 WHEN the Pending Authorization Detail Load processes these inputs THEN 'ERROR READING CHILD SEG INFILE' is displayed and the program reads again. (CAPAM-C18-AC-13; CAPAM-BR-180)

## Screens and components

No screens: it runs as scheduled job.

## Data models

- CIPAUDTY (working storage of PAUDBLOD): see data-contracts.md.
- CIPAUSMY (working storage of PAUDBLOD): see data-contracts.md.
- IMSFUNCS (working storage of PAUDBLOD): see data-contracts.md.
- PAUTBPCB (working storage of PAUDBLOD): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CAPAM-BR-166 | Run pending authorization database program | design note | THE pending authorization database load job SHALL run the pending authorization load program (PAUDBLOD) as a batch message processing program in the online IMS system, using program specification PSBPAUTB (parameter 'BMP,PAUDBLOD,PSBPAUTB'). | medium | app/app-authorization-ims-db2-mq/jcl/LOADPADB.JCL:26-38, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:26-33, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:175-183 |
| CAPAM-BR-167 | Run pending authorization database program | design note | THE pending authorization database load job SHALL give the load program the shared root-segment extract (AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO) as its first input and the shared child-segment extract (AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO) as its second input. | medium | app/app-authorization-ims-db2-mq/jcl/LOADPADB.JCL:26-38, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:26-33, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:175-183 |
| CAPAM-BR-168 | Sequence summary load before detail load | design note | THE Pending Authorization Load SHALL first load every pending authorization summary from the summary file (INFILE1) until its end of file (status '10'), and only then load the pending authorization details from the detail file (INFILE2). | high | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:169-187, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:201-215, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:222-265, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:360-366 |
| CAPAM-BR-169 | Sequence summary load before detail load | error handling | WHEN either input file cannot be opened (status other than blank or '00'), THE Pending Authorization Load SHALL display 'ERROR IN OPENING INFILE1:' or 'ERROR IN OPENING INFILE2:' with the status, display 'IMS LOAD ABENDING ...' and end with return code 16. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:169-187, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:201-215, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:222-265, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:360-366 |
| CAPAM-BR-170 | Insert pending authorization summary root | design note | WHEN a summary record is read, THE Pending Authorization Summary Load SHALL insert it as a root summary (segment PAUTSUM0) and, if the insert succeeds, display 'ROOT INSERT SUCCESS'. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:169-187, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:201-215, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:222-265, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:360-366 |
| CAPAM-BR-171 | Insert pending authorization summary root | error handling | WHEN a summary being inserted already exists (status 'II'), THE Pending Authorization Summary Load SHALL display 'ROOT SEGMENT ALREADY IN DB', leave the existing summary unchanged and continue. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:169-187, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:201-215, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:222-265, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:360-366 |
| CAPAM-BR-172 | Insert pending authorization summary root | error handling | WHEN a summary insert returns any status other than blank or 'II', THE Pending Authorization Summary Load SHALL display 'ROOT INSERT FAILED :' with the status, display 'IMS LOAD ABENDING ...' and end the run with return code 16. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:169-187, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:201-215, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:222-265, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:360-366 |
| CAPAM-BR-173 | Reload inserts all account summaries first, tolerating ones that already exist | error handling | WHEN a summary file read returns a status other than success or end of file, THE Pending Authorization Summary Load SHALL display 'ERROR READING ROOT SEG INFILE' and keep reading. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:169-187, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:201-215, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:222-265, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:360-366 |
| CAPAM-BR-174 | Locate parent summary before detail insert | design note | WHEN a pending authorization detail record is read from the detail file (INFILE2) and its account key is numeric, THE Pending Authorization Detail Load SHALL look up the account's pending authorization summary by that account ID (GU on PAUTSUM0 where ACCNTID EQ the key) before inserting the detail. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:269-291, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:292-316, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:318-339, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:113-127 |
| CAPAM-BR-175 | Accept detail records with numeric account key | business rule | WHEN a detail record's account key is not numeric, THE Pending Authorization Detail Load SHALL skip the record without a message and read the next one. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:269-291, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:292-316, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:318-339, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:113-127 |
| CAPAM-BR-176 | Insert pending authorization detail child | design note | WHEN the account's summary is found, THE Pending Authorization Detail Load SHALL insert the detail as a child of that summary (segment PAUTDTL1) and display 'CHILD SEGMENT INSERTED SUCCESS'. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:269-291, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:292-316, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:318-339, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:113-127 |
| CAPAM-BR-177 | Locate parent summary before detail insert | error handling | WHEN the account's summary is not found (or the lookup returns any status other than blank), THE Pending Authorization Detail Load SHALL skip the detail without inserting it, without a failure message and without stopping the run. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:269-291, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:292-316, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:318-339, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:113-127 |
| CAPAM-BR-178 | Insert pending authorization detail child | error handling | WHEN the detail being inserted already exists in the database (status 'II'), THE Pending Authorization Detail Load SHALL display 'CHILD SEGMENT ALREADY IN DB', leave the existing detail unchanged and continue with the next record. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:269-291, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:292-316, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:318-339, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:113-127 |
| CAPAM-BR-179 | Insert pending authorization detail child | error handling | WHEN the detail insert returns any status other than blank or 'II', THE Pending Authorization Detail Load SHALL display 'INSERT CALL FAIL FOR CHILD:' with the status and the key feedback area, display 'IMS LOAD ABENDING ...' and end the run with return code 16. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:269-291, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:292-316, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:318-339, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:113-127 |
| CAPAM-BR-180 | Accept detail records with numeric account key | error handling | WHEN the detail file reaches end of file (status '10'), THE Pending Authorization Detail Load SHALL stop reading details; WHEN a read returns any other non-success status, it SHALL display 'ERROR READING CHILD SEG INFILE' and keep reading. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:269-291, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:292-316, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:318-339, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:113-127 |

### Worked examples

- CAPAM-BR-166: Job = LOADPADB submitted → PAUDBLOD runs under IMS as a BMP with PSB PSBPAUTB.
- CAPAM-BR-167: Root extract = AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO; Child extract = AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO → PAUDBLOD reads pending authorization summaries from the root extract and details from the child extract.
- CAPAM-BR-168: Summary file = accounts 00000012345 and 00000067890; Detail file = 3 details → Both summaries are processed before any of the 3 details is read.
- CAPAM-BR-170: Summary account = 00000067890; Already in database = no → The summary is inserted and 'ROOT INSERT SUCCESS' is displayed.
- CAPAM-BR-171: Summary account = 00000012345; Already in database = yes → 'ROOT SEGMENT ALREADY IN DB' is displayed, the stored summary is not updated and the job continues.
- CAPAM-BR-173: Summary file read status = 30 → 'ERROR READING ROOT SEG INFILE' is displayed and the program reads the summary file again.
- CAPAM-BR-174: Detail record account key = 00000012345; Summary for 00000012345 in database = yes → The summary for account 00000012345 is found, 'GU CALL TO ROOT SEG SUCCESS' is displayed and the detail is inserted beneath it.
- CAPAM-BR-175: Detail record account key = not a valid packed number → The record is not loaded and no message is displayed.
- CAPAM-BR-176: Account key = 00000012345; Detail already in database = no → The detail is stored under account 00000012345 and 'CHILD SEGMENT INSERTED SUCCESS' is displayed.
- CAPAM-BR-177: Detail record account key = 00000099999; Summary for 00000099999 in database = no (status 'GE') → The detail is not loaded, no 'ROOT GU CALL FAIL' message appears, and the load goes on to the next detail record.
- CAPAM-BR-178: Account key = 00000012345; Same detail already in database = yes → 'CHILD SEGMENT ALREADY IN DB' is displayed, nothing is changed and the load continues.
- CAPAM-BR-180: Detail file read status = 10 → The detail phase ends and the files are closed.
- CAPAM-BR-180: Detail file read status = 30 → 'ERROR READING CHILD SEG INFILE' is displayed and the program reads again.

## Decision tables

#### Loading a pending authorization detail record

| Account key numeric | Summary lookup status | Detail insert status | Load action | Rule |
|---|---|---|---|---|
| No | not looked up | not inserted | Skip record without a message | CAPAM-BR-175 |
| Yes | not blank (not found or other) | not inserted | Skip detail without message; run continues | CAPAM-BR-177 |
| Yes | blank (found) | blank | Insert as child; display 'CHILD SEGMENT INSERTED SUCCESS' | CAPAM-BR-176 |
| Yes | blank (found) | 'II' | Display 'CHILD SEGMENT ALREADY IN DB'; keep existing; continue | CAPAM-BR-178 |
| Yes | blank (found) | any other status | Display 'INSERT CALL FAIL FOR CHILD:' and 'IMS LOAD ABENDING ...'; end with return code 16 | CAPAM-BR-179 |

#### Loading a pending authorization summary record

| Summary insert status | Load action | Rule |
|---|---|---|
| blank | Display 'ROOT INSERT SUCCESS' | CAPAM-BR-170 |
| 'II' | Display 'ROOT SEGMENT ALREADY IN DB'; keep existing; continue | CAPAM-BR-171 |
| any other status | Display 'ROOT INSERT FAILED :' and 'IMS LOAD ABENDING ...'; end with return code 16 | CAPAM-BR-172 |


## Design notes

- CAPAM-BR-166: A batch load job that writes into the live pending authorization store while the online application keeps running. It uses the same data access as the online screens, so its inserts do not conflict with online updates.
- CAPAM-BR-167: The job takes two inputs: the summary extract and the authorization detail extract that the unload job produces, in that order. Their locations are job parameters.
- CAPAM-BR-168: Two ordered phases: load all summaries to the end of the summary extract, then load the authorizations. Authorizations depend on their summary already existing, for example through a foreign key from authorization to account summary.
- CAPAM-BR-170: Insert each summary keyed by account ID. A duplicate-key result is not an error: keep the existing row unchanged (insert-if-absent, not upsert).
- CAPAM-BR-174: Before inserting an authorization, do a keyed lookup of the account summary by the authorization's account ID. Skip the authorization if the account ID is not numeric or the summary is not found.
- CAPAM-BR-176: Insert the authorization as a child of the found summary, keyed by account ID plus authorization key. A duplicate key keeps the existing row unchanged (insert-if-absent).

## Open questions

- SME-260: When loading pending authorizations, a detail whose parent summary is missing is skipped without notice. Should such details be logged, counted, or sent to an exception output? (Authorization business owner) On CAPAM-BR-167, CAPAM-BR-179, CAPAM-BR-180, CAPAM-BR-169, CAPAM-BR-172.
- SME-261: When loading pending authorizations, detail records with a non-numeric account ID are skipped without notice. Should the new load report or reject them? (Authorization business owner) On CAPAM-BR-167, CAPAM-BR-179, CAPAM-BR-180, CAPAM-BR-169, CAPAM-BR-172.
- SME-262: When loading pending authorizations, a summary or detail that already exists is accepted without notice and without being updated. Is that intended, and should the new load keep this behavior? (Data migration team) On CAPAM-BR-167, CAPAM-BR-179, CAPAM-BR-180, CAPAM-BR-169, CAPAM-BR-172.
- SME-263: If the pending-authorization load stops on an unexpected status, what completion code should it give? Should records already inserted be kept or backed out, and how should the run be restarted? (Batch operations team) On CAPAM-BR-167, CAPAM-BR-179, CAPAM-BR-180, CAPAM-BR-169, CAPAM-BR-172.
- SME-264: What should happen when the pending-authorization load cannot open either of its input extracts? (Batch operations team) On CAPAM-BR-167, CAPAM-BR-179, CAPAM-BR-180, CAPAM-BR-169, CAPAM-BR-172.
- DEF-024: Is this intended? The check meant to report a failed parent lookup ('ROOT GU CALL FAIL:' and abend) is nested inside the IF that runs only when the lookup succeeded, because the first IF has no END-IF. As a result, a detail whose account summary is missing is dropped without any message or abend, and details with a non-numeric key are also dropped without any message. (Subject-matter expert) On CAPAM-BR-179, CAPAM-BR-180.
- DEF-062: Is this intended? A summary file read error other than end of file only displays 'ERROR READING ROOT SEG INFILE'. The loop does not stop, so the program keeps reading after a failed read instead of ending the run. The same happens for the detail file. (Subject-matter expert) On CAPAM-BR-169, CAPAM-BR-172, CAPAM-BR-173.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (17 in all).
