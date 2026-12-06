# Unload pending authorization summaries and details to extract files (CAPAM-C19)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds CAPAM-C20 Run the pending authorization database unload job**, which only move or prepare data for this capability: their business needs are built here.

Transaction Processing · Card Authorization and Pending Authorization Management · runs as scheduled job · risk medium

## Introduction

A scheduled job copies every pending authorization summary with a valid numeric account number, and all of that summary's authorizations, to a summary extract and a detail extract that the load job can reload. Each authorization must carry its own account number in the extract. Any read failure stops the run with return code 16.

**User story:** As an operations analyst, I want every pending authorization summary and its authorization details copied from the pending authorization database to extract files, so that the pending authorizations can be backed up and recovered.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C19-N-01**: The system shall copy every pending authorization summary, each followed by all of its authorizations, to a summary extract and a detail extract in one run that ends normally when all summaries are done. (restates CAPAM-REQ-F-168, CAPAM-REQ-F-169, CAPAM-REQ-F-171, CAPAM-REQ-F-173)
- **CAPAM-C19-N-02**: The system shall leave out, without a message, any summary whose account number is not a valid number, together with its authorizations. (restates CAPAM-REQ-F-170)
- **CAPAM-C19-N-03**: The system shall record each extracted authorization with its account number, so that it can be reloaded under the right account. (restates CAPAM-REQ-F-172)
- **CAPAM-C19-N-04**: The system shall stop the extract with return code 16 when reading a summary or an authorization fails, showing 'AUTH SUM GN FAILED :' or 'GNP CALL FAILED :' with the status and key, then 'IMSUNLOD ABENDING ...'. (restates CAPAM-REQ-N-008, CAPAM-REQ-N-009)
- **CAPAM-C19-N-05**: The system shall report a failure to close an extract ('ERROR IN CLOSING 1ST FILE:' or 'ERROR IN CLOSING 2ND FILE:') without failing the run. (restates CAPAM-REQ-N-010)

## Requirements

### Requirement 1: CAPAM-REQ-F-168 (design note)

**Business need (CAPAM-C19-N-01):** The system shall copy every pending authorization summary, each followed by all of its authorizations, to a summary extract and a detail extract in one run that ends normally when all summaries are done.

**As built today:** The system shall open the summary and detail extract files once, then read the pending authorization summaries one after another until the database reports end of data (status 'GB'), and then close both files and end normally.

#### Acceptance criteria

1. The system shall open the summary and detail extract files once, then read the pending authorization summaries one after another until the database reports end of data (status 'GB'), and then close both files and end normally. (rules CAPAM-BR-181)
2. GIVEN summaries in database: 3; status after third summary: 'GB' WHEN the Pending Authorization Unload processes these inputs THEN All 3 summaries are processed, the display 'CLOSING THE FILE' appears, both files are closed and the job ends normally. (CAPAM-C19-AC-01; CAPAM-BR-181)

### Requirement 2: CAPAM-REQ-F-169 (business rule)

**Business need (CAPAM-C19-N-01):** The system shall copy every pending authorization summary, each followed by all of its authorizations, to a summary extract and a detail extract in one run that ends normally when all summaries are done.

**As built today:** When a summary is read successfully and its account number (PA-ACCT-ID) is a valid number, the system shall write the whole 100-byte summary to the summary extract file (OUTFIL1) and then unload all of that summary's authorization details.

#### Acceptance criteria

1. When a summary is read successfully and its account number (PA-ACCT-ID) is a valid number, the system shall write the whole 100-byte summary to the summary extract file (OUTFIL1) and then unload all of that summary's authorization details. (rules CAPAM-BR-182)
2. GIVEN read status: blank; account number: 00000012345 WHEN the Pending Authorization Unload processes these inputs THEN The summary is written to OUTFIL1 and its details are read next. (CAPAM-C19-AC-02; CAPAM-BR-182)

### Requirement 3: CAPAM-REQ-F-170 (business rule)

**Business need (CAPAM-C19-N-02):** The system shall leave out, without a message, any summary whose account number is not a valid number, together with its authorizations.

**As built today:** When a summary is read successfully but its account number (PA-ACCT-ID) is not a valid number, the system shall skip that summary and its details, reading no details, writing nothing and giving no message, and go on to the next summary.

#### Acceptance criteria

1. When a summary is read successfully but its account number (PA-ACCT-ID) is not a valid number, the system shall skip that summary and its details, reading no details, writing nothing and giving no message, and go on to the next summary. (rules CAPAM-BR-183, CAPAM-BR-184)
2. GIVEN read status: blank; account number: corrupted, not a valid packed number WHEN the Pending Authorization Unload processes these inputs THEN Nothing is written for this summary or its details; no message is shown; the next summary is read. (CAPAM-C19-AC-03; CAPAM-BR-183)
3. GIVEN account number: not a valid number; details under summary: 3 WHEN the Pending Authorization Unload processes these inputs THEN No details are read or written for this summary. (CAPAM-C19-AC-05; CAPAM-BR-184)

### Requirement 4: CAPAM-REQ-F-171 (business rule)

**Business need (CAPAM-C19-N-01):** The system shall copy every pending authorization summary, each followed by all of its authorizations, to a summary extract and a detail extract in one run that ends normally when all summaries are done.

**As built today:** When a summary has a valid numeric account number (PA-ACCT-ID), the system shall read every authorization detail stored under that summary, one after another, until there are no more.

#### Acceptance criteria

1. When a summary has a valid numeric account number (PA-ACCT-ID), the system shall read every authorization detail stored under that summary, one after another, until there are no more. (rules CAPAM-BR-184)
2. GIVEN account number: 00000012345; details under summary: 3 WHEN the Pending Authorization Unload processes these inputs THEN All 3 details are read and written. (CAPAM-C19-AC-04; CAPAM-BR-184)

### Requirement 5: CAPAM-REQ-F-172 (design note)

**Business need (CAPAM-C19-N-03):** The system shall record each extracted authorization with its account number, so that it can be reloaded under the right account.

**As built today:** When an authorization detail is read successfully, the system shall write one 206-byte record to the detail extract file (OUTFIL2) holding the parent summary's account number as a packed 11-digit number followed by the 200-byte detail.

#### Acceptance criteria

1. When an authorization detail is read successfully, the system shall write one 206-byte record to the detail extract file (OUTFIL2) holding the parent summary's account number as a packed 11-digit number followed by the 200-byte detail. (rules CAPAM-BR-185)
2. GIVEN parent account number: 00000012345; detail read status: blank WHEN the Pending Authorization Unload processes these inputs THEN One OUTFIL2 record is written: account key 12345 followed by the 200-byte detail. (CAPAM-C19-AC-06; CAPAM-BR-185)

### Requirement 6: CAPAM-REQ-F-173 (design note)

**Business need (CAPAM-C19-N-01):** The system shall copy every pending authorization summary, each followed by all of its authorizations, to a summary extract and a detail extract in one run that ends normally when all summaries are done.

**As built today:** When reading the next detail under a summary returns status 'GE' (no more details), the system shall display 'CHILD SEG FLAG GE : Y' and go on to the next summary.

#### Acceptance criteria

1. When reading the next detail under a summary returns status 'GE' (no more details), the system shall display 'CHILD SEG FLAG GE : Y' and go on to the next summary. (rules CAPAM-BR-186)
2. GIVEN A summary with account number 00000012345 and 2 authorizations, followed by another summary WHEN The job has written both authorizations and the next read under the summary returns 'GE' THEN It displays 'CHILD SEG FLAG GE : Y' and goes on to the next summary (CAPAM-C19-AC-07; CAPAM-BR-186)

### Requirement 7: CAPAM-REQ-N-008 (error handling)

**Business need (CAPAM-C19-N-04):** The system shall stop the extract with return code 16 when reading a summary or an authorization fails, showing 'AUTH SUM GN FAILED :' or 'GNP CALL FAILED :' with the status and key, then 'IMSUNLOD ABENDING ...'.

**As built today:** If reading a summary returns any status other than blank or 'GB', then the system shall display 'AUTH SUM GN FAILED :' with the status and 'KEY FEEDBACK AREA :' with the key, display 'IMSUNLOD ABENDING ...', and end with return code 16 without running the file-close step.

#### Acceptance criteria

1. If reading a summary returns any status other than blank or 'GB', then the system shall display 'AUTH SUM GN FAILED :' with the status and 'KEY FEEDBACK AREA :' with the key, display 'IMSUNLOD ABENDING ...', and end with return code 16 without running the file-close step. (rules CAPAM-BR-187)
2. GIVEN Reading the next summary returns a status other than blank or 'GB' WHEN The job handles that read THEN It displays 'AUTH SUM GN FAILED :' with the status, 'KEY FEEDBACK AREA :' with the key and 'IMSUNLOD ABENDING ...', and ends with return code 16 without closing the extract files (CAPAM-C19-AC-08; CAPAM-BR-187)

### Requirement 8: CAPAM-REQ-N-009 (error handling)

**Business need (CAPAM-C19-N-04):** The system shall stop the extract with return code 16 when reading a summary or an authorization fails, showing 'AUTH SUM GN FAILED :' or 'GNP CALL FAILED :' with the status and key, then 'IMSUNLOD ABENDING ...'.

**As built today:** If reading a detail returns any status other than blank or 'GE', then the system shall display 'GNP CALL FAILED :' with the status and 'KFB AREA IN CHILD:' with the key, display 'IMSUNLOD ABENDING ...', and end with return code 16 without running the file-close step.

#### Acceptance criteria

1. If reading a detail returns any status other than blank or 'GE', then the system shall display 'GNP CALL FAILED :' with the status and 'KFB AREA IN CHILD:' with the key, display 'IMSUNLOD ABENDING ...', and end with return code 16 without running the file-close step. (rules CAPAM-BR-188)
2. GIVEN Reading the next authorization under a summary with a numeric account number returns a status other than blank or 'GE' WHEN The job handles that read THEN It displays 'GNP CALL FAILED :' with the status, 'KFB AREA IN CHILD:' with the key and 'IMSUNLOD ABENDING ...', and ends with return code 16 without closing the extract files (CAPAM-C19-AC-09; CAPAM-BR-188)

### Requirement 9: CAPAM-REQ-N-010 (error handling)

**Business need (CAPAM-C19-N-05):** The system shall report a failure to close an extract ('ERROR IN CLOSING 1ST FILE:' or 'ERROR IN CLOSING 2ND FILE:') without failing the run.

**As built today:** If closing either extract file returns a status other than blank or '00', then the system shall display 'ERROR IN CLOSING 1ST FILE:' or 'ERROR IN CLOSING 2ND FILE:' with the status and still end with the normal return code.

#### Acceptance criteria

1. If closing either extract file returns a status other than blank or '00', then the system shall display 'ERROR IN CLOSING 1ST FILE:' or 'ERROR IN CLOSING 2ND FILE:' with the status and still end with the normal return code. (rules CAPAM-BR-189)
2. GIVEN All summaries have been extracted and closing the summary extract returns status '90' WHEN The job closes its files THEN It displays 'ERROR IN CLOSING 1ST FILE:' with '90' and still ends with the normal return code (CAPAM-C19-AC-10; CAPAM-BR-189)
3. GIVEN All summaries have been extracted and closing the detail extract returns status '90' WHEN The job closes its files THEN It displays 'ERROR IN CLOSING 2ND FILE:' with '90' and still ends with the normal return code (CAPAM-C19-AC-11; CAPAM-BR-189)

## Screens and components

No screens: it runs as scheduled job.

## Data models

- CIPAUDTY (working storage of PAUDBUNL): see data-contracts.md.
- CIPAUSMY (working storage of PAUDBUNL): see data-contracts.md.
- IMSFUNCS (working storage of PAUDBUNL): see data-contracts.md.
- PAUTBPCB (working storage of PAUDBUNL): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CAPAM-BR-181 | Drive summary unload until exhausted | design note | THE Pending Authorization Unload SHALL open both extract files once, then read the pending authorization summaries one after another until the database reports end of data (status 'GB'), and then close both files and end normally. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:157-170, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:207-247, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:253-284, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:289-306 |
| CAPAM-BR-182 | Unload each pending authorization summary | business rule | WHEN a summary is read successfully and its account number (PA-ACCT-ID) is a valid number, THE Pending Authorization Unload SHALL write the whole 100-byte summary to the summary extract file (OUTFIL1) and then unload all of that summary's authorization details. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:157-170, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:207-247, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:253-284, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:289-306 |
| CAPAM-BR-183 | Unload each pending authorization summary | business rule | WHEN a summary is read successfully but its account number (PA-ACCT-ID) is not a valid number, THE Pending Authorization Unload SHALL skip that summary and its details without writing anything or giving a message, and go on to the next summary. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:157-170, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:207-247, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:253-284, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:289-306 |
| CAPAM-BR-184 | Process details of numeric-account summary | business rule | WHEN a summary has a valid numeric account number (PA-ACCT-ID), THE Pending Authorization Unload SHALL read every authorization detail stored under that summary, one after another, until there are no more; it SHALL read no details for a summary whose account number is not numeric. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:45-48, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:228-237, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:253-284, app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:53-56 |
| CAPAM-BR-185 | Write authorization detail extract record | design note | WHEN an authorization detail is read successfully, THE Pending Authorization Unload SHALL write one 206-byte record to the detail extract file (OUTFIL2) holding the parent summary's account number (as a packed 11-digit number) followed by the 200-byte detail. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:45-48, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:228-237, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:253-284, app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:53-56 |
| CAPAM-BR-186 | Unload ends at end of database and stops with return code 16 on any other database error | design note | WHEN reading the next detail under a summary returns status 'GE' (no more details), THE Pending Authorization Unload SHALL display 'CHILD SEG FLAG GE : Y' and go on to the next summary. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:157-170, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:207-247, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:253-284, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:289-306 |
| CAPAM-BR-187 | Unload ends at end of database and stops with return code 16 on any other database error | error handling | WHEN reading a summary returns any status other than blank or 'GB', THE Pending Authorization Unload SHALL display 'AUTH SUM GN FAILED :' with the status and 'KEY FEEDBACK AREA :' with the key, display 'IMSUNLOD ABENDING ...', and end with return code 16 without running the file-close step. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:157-170, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:207-247, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:253-284, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:289-306 |
| CAPAM-BR-188 | Unload ends at end of database and stops with return code 16 on any other database error | error handling | WHEN reading a detail returns any status other than blank or 'GE', THE Pending Authorization Unload SHALL display 'GNP CALL FAILED :' with the status and 'KFB AREA IN CHILD:' with the key, display 'IMSUNLOD ABENDING ...', and end with return code 16 without running the file-close step. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:157-170, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:207-247, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:253-284, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:289-306 |
| CAPAM-BR-189 | Failure to open an extract file aborts the job, while a failure to close one is only reported | error handling | WHEN closing either extract file returns a status other than blank or '00', THE Pending Authorization Unload SHALL display 'ERROR IN CLOSING 1ST FILE:' or 'ERROR IN CLOSING 2ND FILE:' with the status and still end with the normal return code. | medium | app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:186-200, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:289-306, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:308-314 |

### Worked examples

- CAPAM-BR-181: summaries in database = 3; status after third summary = 'GB' → All 3 summaries are processed, the display 'CLOSING THE FILE' appears, both files are closed and the job ends normally.
- CAPAM-BR-182: read status = blank; account number = 00000012345 → The summary is written to OUTFIL1 and its details are read next.
- CAPAM-BR-183: read status = blank; account number = corrupted, not a valid packed number → Nothing is written for this summary or its details; no message is shown; the next summary is read.
- CAPAM-BR-184: account number = 00000012345; details under summary = 3 → All 3 details are read and written.
- CAPAM-BR-184: account number = not a valid number; details under summary = 3 → No details are read or written for this summary.
- CAPAM-BR-185: parent account number = 00000012345; detail read status = blank → One OUTFIL2 record is written: account key 12345 followed by the 200-byte detail.

## Decision tables

#### Handling of each pending authorization summary read

| Summary read status | Account number (PA-ACCT-ID) is a valid number | Unload action | Rule |
|---|---|---|---|
| blank (successful) | yes | Write the 100-byte summary to OUTFIL1 and unload all its details | CAPAM-BR-182 |
| blank (successful) | no | Skip the summary and its details without writing anything or giving a message; go on to the next summary | CAPAM-BR-183 |
| 'GB' (end of data) | not applicable | Close both extract files and end normally | CAPAM-BR-181 |
| any other status | not applicable | Display 'AUTH SUM GN FAILED :' and key, display 'IMSUNLOD ABENDING ...', end with return code 16 without closing files | CAPAM-BR-187 |

#### Handling of each authorization detail read under a summary

| Detail read status | Unload action | Rule |
|---|---|---|
| blank (successful) | Write one 206-byte record to OUTFIL2 with the parent account number and the 200-byte detail | CAPAM-BR-185 |
| 'GE' (no more details) | Display 'CHILD SEG FLAG GE : Y' and go on to the next summary | CAPAM-BR-186 |
| any other status | Display 'GNP CALL FAILED :' and key, display 'IMSUNLOD ABENDING ...', end with return code 16 without closing files | CAPAM-BR-188 |


## Design notes

- CAPAM-BR-181: A scheduled extract job: open both outputs once, stream all summaries in key order until there are no more, close both outputs and end successfully. One ordered query or cursor replaces the database walk.
- CAPAM-BR-185: Each detail extract record is the authorization plus its parent account number, so the load job can find its summary. The legacy layout is fixed 206 bytes (packed 11-digit account number, then the 200-byte authorization). Keep that layout only if the legacy load or other consumers must read the file; otherwise use a self-describing format that carries the account ID.
- CAPAM-BR-186: Reaching the end of a summary's authorizations is the normal way to move to the next summary, not an error. Log it at information level ('CHILD SEG FLAG GE : Y') if the run log should match the legacy one.

## Open questions

- SME-265: Should the pending-authorization unload write each summary record to the root extract file, and with what content? (Authorization domain team) On CAPAM-BR-181, CAPAM-BR-185.
- SME-266: Are the 'authorization detail extract file' and the 'authorization child unload file' the same output? (Batch operations team) On CAPAM-BR-181, CAPAM-BR-185.
- SME-267: Beyond deleting both extracts on failure, how should the pending-authorization unload (PAUDBUNL) handle unexpected database read results and failures to open its output files? (Batch operations team) On CAPAM-BR-181, CAPAM-BR-185.
- SME-268: The pending-authorization unload skips summaries with a non-numeric account ID without notice. Should these skipped summaries be counted or reported? (Authorization domain team) On CAPAM-BR-181, CAPAM-BR-185.
- SME-296: The pending authorization unload creates a file for detail records and reads each summary's details, but no rule says the details are written to that file. Should each detail record be written to the detail unload file, and in what form? (Authorization domain team) On CAPAM-BR-183.
- SME-297: Please confirm that the pending authorization summary records should be written to the root (summary) unload file. (Batch operations) On CAPAM-BR-183.
- SME-298: During the pending authorization unload, what should happen when reading a summary or detail record returns an error other than end of data? Should the run stop with an error? And should summaries skipped because their account number is not numeric be reported? (Authorization domain team) On CAPAM-BR-183.
- DEF-063: Is this intended? The error path (9999-ABEND) only sets return code 16 and returns normally; it does not abend or close the files, so the job step's output datasets, coded DISP=(NEW,CATLG,DELETE), are catalogued holding a partial unload. Summaries with an invalid account number are also dropped silently with no count or message. (Subject-matter expert) On CAPAM-BR-181, CAPAM-BR-183, CAPAM-BR-188.
- DEF-086: Is this intended? Each detail read adds to the summary counters (WS-NO-SUMRY-READ, WS-AUTH-SMRY-PROC-CNT) instead of a detail counter; the counters are never displayed, so nothing is reported wrongly today. (Subject-matter expert) On CAPAM-BR-185.
- DEF-177: Is this intended? A failed close, which can mean the extract was not completely written, is only displayed and the job still ends with return code 0, so later steps cannot detect it; and the 'abend' on open failure is only a return code 16, not an abend. (Subject-matter expert) On CAPAM-BR-189.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (11 in all).
