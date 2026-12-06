# Requirements: Extract pending authorizations to summary and detail files (CAPAM-C17)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds CAPAM-C21 Run the pending authorization GSAM unload job**, which only move or prepare data for this capability: their business needs are built here.

Transaction Processing · Card Authorization and Pending Authorization Management · runs as scheduled job · risk high

## Introduction

A scheduled job extracts every pending authorization summary, each followed by its authorizations, to a summary file and a detail file, so the data can be reloaded or used elsewhere. It must never write a partial extract silently: any read, open or write failure stops the run with return code 16.

**User story:** As an operations administrator, I want pending authorization summaries and their details extracted to separate files, so that the data can be reloaded or used elsewhere.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C17-N-01**: The system shall extract every account's pending authorization summary and all of its authorizations, regardless of age, into a summary extract and a detail extract. (restates CAPAM-REQ-F-145, CAPAM-REQ-F-146, CAPAM-REQ-F-152)
- **CAPAM-C17-N-02**: The system shall leave out of the extract any summary whose account ID is not numeric, together with its authorizations, and carry on with the rest. (restates CAPAM-REQ-F-147)
- **CAPAM-C17-N-03**: The system shall stop the extract with return code 16 and report the failing step ('AUTH SUM GN FAILED :', 'GNP CALL FAILED :', 'GSAM PARENT FAIL :', 'ERROR IN OPENING OPFILE1:' or 'ERROR IN OPENING OPFILE2:') whenever reading the data, opening an extract file or writing to one fails. (restates CAPAM-REQ-F-148, CAPAM-REQ-F-149, CAPAM-REQ-F-150, CAPAM-REQ-F-151)
- **CAPAM-C17-N-04**: The system shall run the extract without keeping run counts that are never reported. (restates CAPAM-REQ-N-007)

## Requirements

### Requirement 1: CAPAM-REQ-F-145 (design note)

**Business need (CAPAM-C17-N-01):** The system shall extract every account's pending authorization summary and all of its authorizations, regardless of age, into a summary extract and a detail extract.

**As built today:** The system shall read every authorization summary in the pending authorization database in order until the end of the database (status 'GB').

#### Acceptance criteria

1. The system shall read every authorization summary in the pending authorization database in order until the end of the database (status 'GB'). (rules CAPAM-BR-157)
2. GIVEN summaries in database: 2 WHEN the pending-authorization unload job processes these inputs THEN Both summaries are read, then the job closes and ends (CAPAM-C17-AC-01; CAPAM-BR-157)

### Requirement 2: CAPAM-REQ-F-146 (business rule)

**Business need (CAPAM-C17-N-01):** The system shall extract every account's pending authorization summary and all of its authorizations, regardless of age, into a summary extract and a detail extract.

**As built today:** When a summary is read successfully and its account ID is numeric, the system shall write the summary to the summary output file and then write each of its authorization details, read one by one under that summary until none remain (status 'GE'), to the detail output file.

#### Acceptance criteria

1. When a summary is read successfully and its account ID is numeric, the system shall write the summary to the summary output file and then write each of its authorization details, read one by one under that summary until none remain (status 'GE'), to the detail output file. (rules CAPAM-BR-158)
2. GIVEN account ID: 00000012345; details under summary: 3 WHEN the unload job processes these inputs THEN 1 summary record and 3 detail records are written (CAPAM-C17-AC-02; CAPAM-BR-158)

### Requirement 3: CAPAM-REQ-F-147 (business rule)

**Business need (CAPAM-C17-N-02):** The system shall leave out of the extract any summary whose account ID is not numeric, together with its authorizations, and carry on with the rest.

**As built today:** If a summary's account ID is not numeric, then the system shall write neither that summary nor any of its details, and continue with the next summary.

#### Acceptance criteria

1. If a summary's account ID is not numeric, then the system shall write neither that summary nor any of its details, and continue with the next summary. (rules CAPAM-BR-159)
2. GIVEN account ID: not a valid number; details under summary: 2 WHEN the unload job processes these inputs THEN Nothing is written for this summary; no message is given; the job continues (CAPAM-C17-AC-03; CAPAM-BR-159)

### Requirement 4: CAPAM-REQ-F-148 (error handling)

**Business need (CAPAM-C17-N-03):** The system shall stop the extract with return code 16 and report the failing step ('AUTH SUM GN FAILED :', 'GNP CALL FAILED :', 'GSAM PARENT FAIL :', 'ERROR IN OPENING OPFILE1:' or 'ERROR IN OPENING OPFILE2:') whenever reading the data, opening an extract file or writing to one fails.

**As built today:** If reading the next summary returns any status other than blank or 'GB', then the system shall display 'AUTH SUM GN FAILED :' with the status and the key feedback, then stop with return code 16.

#### Acceptance criteria

1. If reading the next summary returns any status other than blank or 'GB', then the system shall display 'AUTH SUM GN FAILED :' with the status and the key feedback, then stop with return code 16. (rules CAPAM-BR-160)
2. GIVEN The extract is running and reading the next summary returns a status other than blank or 'GB' WHEN The job handles that read THEN It displays 'AUTH SUM GN FAILED :' with the status and the key feedback, and stops with return code 16 (CAPAM-C17-AC-07; CAPAM-BR-160)

### Requirement 5: CAPAM-REQ-F-149 (error handling)

**Business need (CAPAM-C17-N-03):** The system shall stop the extract with return code 16 and report the failing step ('AUTH SUM GN FAILED :', 'GNP CALL FAILED :', 'GSAM PARENT FAIL :', 'ERROR IN OPENING OPFILE1:' or 'ERROR IN OPENING OPFILE2:') whenever reading the data, opening an extract file or writing to one fails.

**As built today:** If reading the next detail returns any status other than blank or 'GE', then the system shall display 'GNP CALL FAILED :' with the status and the key feedback, then stop with return code 16.

#### Acceptance criteria

1. If reading the next detail returns any status other than blank or 'GE', then the system shall display 'GNP CALL FAILED :' with the status and the key feedback, then stop with return code 16. (rules CAPAM-BR-161)
2. GIVEN The extract is writing the authorizations of a summary with a numeric account ID, and reading the next one returns a status other than blank or 'GE' WHEN The job handles that read THEN It displays 'GNP CALL FAILED :' with the status and the key feedback, and stops with return code 16 (CAPAM-C17-AC-08; CAPAM-BR-161)

### Requirement 6: CAPAM-REQ-F-150 (error handling)

**Business need (CAPAM-C17-N-03):** The system shall stop the extract with return code 16 and report the failing step ('AUTH SUM GN FAILED :', 'GNP CALL FAILED :', 'GSAM PARENT FAIL :', 'ERROR IN OPENING OPFILE1:' or 'ERROR IN OPENING OPFILE2:') whenever reading the data, opening an extract file or writing to one fails.

**As built today:** If writing a summary or a detail to its output file returns any non-blank status, then the system shall display 'GSAM PARENT FAIL :' with the status and key feedback (the same text for both files), then stop with return code 16 without retrying or skipping.

#### Acceptance criteria

1. If writing a summary or a detail to its output file returns any non-blank status, then the system shall display 'GSAM PARENT FAIL :' with the status and key feedback (the same text for both files), then stop with return code 16 without retrying or skipping. (rules CAPAM-BR-162)
2. GIVEN Writing a summary to the summary extract returns a non-blank status WHEN The job handles that write THEN It displays 'GSAM PARENT FAIL :' with the status and key feedback, and stops with return code 16 without retrying or skipping the record (CAPAM-C17-AC-09; CAPAM-BR-162)
3. GIVEN Writing an authorization to the detail extract returns a non-blank status WHEN The job handles that write THEN It displays the same 'GSAM PARENT FAIL :' message with the status and key feedback, and stops with return code 16 without retrying or skipping the record (CAPAM-C17-AC-10; CAPAM-BR-162)

### Requirement 7: CAPAM-REQ-F-151 (error handling)

**Business need (CAPAM-C17-N-03):** The system shall stop the extract with return code 16 and report the failing step ('AUTH SUM GN FAILED :', 'GNP CALL FAILED :', 'GSAM PARENT FAIL :', 'ERROR IN OPENING OPFILE1:' or 'ERROR IN OPENING OPFILE2:') whenever reading the data, opening an extract file or writing to one fails.

**As built today:** If opening the summary extract file or the detail extract file returns a status other than blank or '00', then the system shall display 'ERROR IN OPENING OPFILE1:' or 'ERROR IN OPENING OPFILE2:' with the status, display 'IMSUNLOD ABENDING ...' and end at once with return code 16.

#### Acceptance criteria

1. If opening the summary extract file or the detail extract file returns a status other than blank or '00', then the system shall display 'ERROR IN OPENING OPFILE1:' or 'ERROR IN OPENING OPFILE2:' with the status, display 'IMSUNLOD ABENDING ...' and end at once with return code 16. (rules CAPAM-BR-163)
2. GIVEN Opening the summary extract file returns status '35' WHEN The job starts THEN It displays 'ERROR IN OPENING OPFILE1:' with '35', then 'IMSUNLOD ABENDING ...', and ends at once with return code 16 (CAPAM-C17-AC-11; CAPAM-BR-163)
3. GIVEN The summary extract opens but opening the detail extract file returns status '35' WHEN The job starts THEN It displays 'ERROR IN OPENING OPFILE2:' with '35', then 'IMSUNLOD ABENDING ...', and ends at once with return code 16 (CAPAM-C17-AC-12; CAPAM-BR-163)

### Requirement 8: CAPAM-REQ-F-152 (historical artifact)

**Business need (CAPAM-C17-N-01):** The system shall extract every account's pending authorization summary and all of its authorizations, regardless of age, into a summary extract and a detail extract.

**As built today:** The system shall extract every pending authorization regardless of age, without reading the declared expiry-days, checkpoint-frequency and debug run parameters and without applying any expiry filter, checkpoint or delete.

#### Acceptance criteria

1. The system shall extract every pending authorization regardless of age, without reading the declared expiry-days, checkpoint-frequency and debug run parameters and without applying any expiry filter, checkpoint or delete. (rules CAPAM-BR-164)
2. GIVEN authorization age: 1 day WHEN the Pending Authorization Unload processes these inputs THEN Extracted. (CAPAM-C17-AC-04; CAPAM-BR-164)
3. GIVEN authorization age: 30 days WHEN the Pending Authorization Unload processes these inputs THEN Extracted as well; nothing is deleted or checkpointed. (CAPAM-C17-AC-05; CAPAM-BR-164)

### Requirement 9: CAPAM-REQ-N-007 (historical artifact)

**Business need (CAPAM-C17-N-04):** The system shall run the extract without keeping run counts that are never reported.

**As built today:** The system shall add 1 to the unload job's summary-read and summary-processed counters for every summary read and also for every detail read, leaving the detail-read counter at 0, and shall not show or use these counters afterwards.

#### Acceptance criteria

1. The system shall add 1 to the unload job's summary-read and summary-processed counters for every summary read and also for every detail read, leaving the detail-read counter at 0, and shall not show or use these counters afterwards. (rules CAPAM-BR-165)
2. GIVEN summaries: 2, each with a numeric account ID; details per summary: 3 WHEN the unload job processes these inputs THEN Summary-read and summary-processed counters end at 8; detail-read counter stays 0; nothing is reported (CAPAM-C17-AC-06; CAPAM-BR-165)
