# Design: Extract pending authorizations to summary and detail files (CAPAM-C17)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds CAPAM-C21 Run the pending authorization GSAM unload job**, which only move or prepare data for this capability: their business needs are built here.

## Overview

A scheduled job extracts every pending authorization summary, each followed by its authorizations, to a summary file and a detail file, so the data can be reloaded or used elsewhere. It must never write a partial extract silently: any read, open or write failure stops the run with return code 16.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

- CIPAUDTY (working storage of DBUNLDGS, PAUDBUNL): see data-contracts.md.
- CIPAUSMY (working storage of DBUNLDGS, PAUDBUNL): see data-contracts.md.
- IMSFUNCS (working storage of DBUNLDGS, PAUDBUNL): see data-contracts.md.
- PADFLPCB (working storage of DBUNLDGS): see data-contracts.md.
- PASFLPCB (working storage of DBUNLDGS): see data-contracts.md.
- PAUTBPCB (working storage of DBUNLDGS, PAUDBUNL): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CAPAM-BR-157 | Unload only pending-authorization summaries with a valid numeric account ID, together with all their detail records | design note | THE pending-authorization unload job SHALL read every authorization summary in the database in order until the end of the database (status 'GB'). | high | app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:172-173, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:221-252, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:263-295, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:300-334 |
| CAPAM-BR-158 | Unload valid summary with its details | business rule | WHEN a summary is read successfully and its account ID is numeric (PA-ACCT-ID), THE unload job SHALL write the summary to the summary output file and then write each of its authorization details, read one by one under that summary until none remain (status 'GE'), to the detail output file. | high | app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:172-173, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:221-252, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:263-295, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:300-334 |
| CAPAM-BR-159 | Unload only pending-authorization summaries with a valid numeric account ID, together with all their detail records | business rule | WHEN a summary's account ID is not numeric, THE unload job SHALL write neither that summary nor any of its details, and continue with the next summary. | high | app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:172-173, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:221-252, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:263-295, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:300-334 |
| CAPAM-BR-160 | Unload aborts the whole run on any unexpected database or output-file status | error handling | WHEN reading the next summary returns any status other than blank or 'GB', THE unload job SHALL display 'AUTH SUM GN FAILED :' with the status and the key feedback, then stop with return code 16. | medium | app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:249-257, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:284-294, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:311-315, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:330-334 |
| CAPAM-BR-161 | Unload aborts the whole run on any unexpected database or output-file status | error handling | WHEN reading the next detail returns any status other than blank or 'GE', THE unload job SHALL display 'GNP CALL FAILED :' with the status and the key feedback, then stop with return code 16. | medium | app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:249-257, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:284-294, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:311-315, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:330-334 |
| CAPAM-BR-162 | Unload aborts the whole run on any unexpected database or output-file status | error handling | WHEN writing a summary or a detail to its output file returns any non-blank status, THE unload job SHALL display 'GSAM PARENT FAIL :' with the status and key feedback (the same text for both files), then stop with return code 16 without retrying or skipping. | medium | app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:249-257, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:284-294, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:311-315, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:330-334 |
| CAPAM-BR-163 | Failure to open an extract file aborts the job, while a failure to close one is only reported | error handling | WHEN opening the summary extract file (OUTFIL1) or the detail extract file (OUTFIL2) returns a status other than blank or '00', THE Pending Authorization Unload SHALL display 'ERROR IN OPENING OPFILE1:' or 'ERROR IN OPENING OPFILE2:' with the status, display 'IMSUNLOD ABENDING ...' and end at once with return code 16. | medium | app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:186-200, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:289-306, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:308-314 |
| CAPAM-BR-164 | Authorization expiry parameters are declared but not applied during unload | historical artifact | THE Pending Authorization Unload SHALL extract every pending authorization regardless of age; the declared run parameters for expiry days, checkpoint frequency and debug (PRM-INFO) are never read, and no expiry filter, checkpoint or delete is applied. | medium | app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:119-129, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:176-183, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:207-284 |
| CAPAM-BR-165 | Unload read counters count detail records as summaries | historical artifact | THE unload job SHALL add 1 to its summary-read and summary-processed counters for every summary read and also for every detail read, while its detail-read counter stays at 0; none of these counters is shown or used afterwards (WS-NO-SUMRY-READ, WS-AUTH-SMRY-PROC-CNT, WS-NO-DTL-READ). | medium | app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:68-72, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:232-235, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:276-279, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:338-339 |

### Worked examples

- CAPAM-BR-157: summaries in database = 2 → Both summaries are read, then the job closes and ends
- CAPAM-BR-158: account ID = 00000012345; details under summary = 3 → 1 summary record and 3 detail records are written
- CAPAM-BR-159: account ID = not a valid number; details under summary = 2 → Nothing is written for this summary; no message is given; the job continues
- CAPAM-BR-164: authorization age = 1 day → Extracted.
- CAPAM-BR-164: authorization age = 30 days → Extracted as well; nothing is deleted or checkpointed.
- CAPAM-BR-165: summaries = 2, each with a numeric account ID; details per summary = 3 → Summary-read and summary-processed counters end at 8; detail-read counter stays 0; nothing is reported

## Decision tables

#### Handling each summary read during extract

| Summary read status | Account ID numeric | Extract action | Rule |
|---|---|---|---|
| blank | Yes | Write summary and all its details | CAPAM-BR-158 |
| blank | No | Write neither summary nor details; continue | CAPAM-BR-159 |
| 'GB' | not checked | Stop reading summaries (end of database) | CAPAM-BR-157 |
| any other status | not checked | Display 'AUTH SUM GN FAILED :' and stop with return code 16 | CAPAM-BR-160 |


## Design notes

- CAPAM-BR-157: A scheduled extract job that reads all pending authorization summaries in key order and, for each, its authorizations in stored order, streaming them to two output files. A single ordered query or cursor over the store replaces the database walk until end of data.

## Open questions

- SME-233: The pending-authorization unload run is configured with the parameter 'DLI,DBUNLDGS,DLIGSAMP,,,,,,,,,,,N' and program specification DLIGSAMP. Do any of these settings carry business meaning that the new unload must keep? (Authorization platform team) On CAPAM-BR-158.
- SME-234: Is the unload's 'summary output file' the same as the pending-authorization root-segment file, and its 'detail output file' the same as the child-segment file? (Authorization platform team) On CAPAM-BR-158.
- SME-235: For the pending-authorization unload (DBUNLDGS), how should errors and end of data be handled? Should any unexpected read or write result stop the run abnormally with return code 16, and how should the end of the database and the end of each summary's details be detected? (Batch operations team) On CAPAM-BR-158.
- SME-236: Are the unload's read counts used for reconciliation or control totals? If so, should detail reads be counted separately instead of being added to the summary count? (Data migration lead) On CAPAM-BR-165.
- SME-237: The unload exports only pending-authorization summaries with a valid numeric account ID, together with their details, and silently leaves out the rest. Is this rule critical to the system's purpose, or costly if it is wrong, so that it should be treated as top priority (P0)? (Business analyst) On CAPAM-BR-159.
- SME-269: Should the pending-authorization unload extract every pending authorization regardless of expiry, or was an expiry or age filter meant to apply, as the unused expiry-days parameter suggests? (Data migration lead) On CAPAM-BR-164.
- DEF-023: Is this intended? Summaries with a non-numeric account ID and all their details are left out of the unload silently, with no message or count of what was skipped. (Subject-matter expert) On CAPAM-BR-158, CAPAM-BR-159.
- DEF-157: Is this intended? Detail reads are added to the summary counters and the detail counter is never incremented, so any count taken from these fields would be wrong; today they are never displayed. (Subject-matter expert) On CAPAM-BR-165.
- DEF-167: Is this intended? A failed write to the detail output file is reported with the message 'GSAM PARENT FAIL :', the same text as the summary file, so the operator cannot tell which file failed from the message. (Subject-matter expert) On CAPAM-BR-162.
- DEF-177: Is this intended? A failed close, which can mean the extract was not completely written, is only displayed and the job still ends with return code 0, so later steps cannot detect it; and the 'abend' on open failure is only a return code 16, not an abend. (Subject-matter expert) On CAPAM-BR-163.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (12 in all).