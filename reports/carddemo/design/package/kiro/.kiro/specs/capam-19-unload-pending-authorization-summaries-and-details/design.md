# Design: Unload pending authorization summaries and details to extract files (CAPAM-C19)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds CAPAM-C20 Run the pending authorization database unload job**, which only move or prepare data for this capability: their business needs are built here.

## Overview

A scheduled job copies every pending authorization summary with a valid numeric account number, and all of that summary's authorizations, to a summary extract and a detail extract that the load job can reload. Each authorization must carry its own account number in the extract. Any read failure stops the run with return code 16.

Runs as scheduled job.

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