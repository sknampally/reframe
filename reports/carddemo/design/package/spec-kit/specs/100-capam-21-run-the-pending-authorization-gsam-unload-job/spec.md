# Feature specification: Run the pending authorization GSAM unload job

**Feature:** CAPAM-C21 · Card Authorization and Pending Authorization Management · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of CAPAM-C17 Extract pending authorizations to summary and detail files.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

## User scenarios and testing

### User story (CAPAM-C21)

As an operations analyst, I want a batch job that unloads the pending authorization database to existing root and child GSAM files, so that pending authorizations are available in those files for recovery.

A scheduled job runs the pending authorization extract into the standing summary (root) and detail (child) files kept for recovery. It must write only to those existing files and must never delete them, whatever the outcome.

**Acceptance scenarios:**

1. **Given** pending authorization database: 1 summary with 2 authorization details, **when** the Pending Authorization GSAM Unload job processes these inputs, **then** 1 summary record goes to the ROOT.GSAM file and 2 detail records go to the CHILD.GSAM file. (CAPAM-C21-AC-01)
2. **Given** AWS.M2.CARDDEMO.PAUTDB.ROOT.GSAM: exists; job result: abends, **when** the Pending Authorization GSAM Unload job processes these inputs, **then** The root and child files are kept, not deleted. (CAPAM-C21-AC-02)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C21-N-01**: The system shall extract all pending authorization summaries and their authorizations into the standing summary and detail recovery files, without stopping online use of the data. (restates CAPAM-REQ-F-177)
- **CAPAM-C21-N-02**: The system shall write only to recovery files that already exist, with no other job writing to them at the same time, and shall keep them whether the run succeeds or fails. (restates CAPAM-REQ-N-012)

## Requirements

### Functional requirements

- **CAPAM-REQ-F-177** (design note): The system shall extract all pending authorization summaries and their authorizations into the standing summary and detail recovery files, without stopping online use of the data. *As built today:* The system shall run the unload program (DBUNLDGS) as an IMS batch program with program specification DLIGSAMP, reading the pending authorization database and its index in shared mode and writing summary records to the root file AWS.M2.CARDDEMO.PAUTDB.ROOT.GSAM and detail records to the child file AWS.M2.CARDDEMO.PAUTDB.CHILD.GSAM. Rules: CAPAM-BR-193.
- **CAPAM-REQ-N-012** (design note): The system shall write only to recovery files that already exist, with no other job writing to them at the same time, and shall keep them whether the run succeeds or fails. *As built today:* The system shall use the root and child output files only if they already exist, holding them exclusively and keeping them whether the job succeeds or fails. Rules: CAPAM-BR-194.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CAPAM-BR-193 | Run pending authorization program in batch region | design note | THE Pending Authorization GSAM Unload job SHALL run the unload program (DBUNLDGS) as an IMS batch program with program specification DLIGSAMP, reading the pending authorization database and its index in shared mode and writing summary records to the root file AWS.M2.CARDDEMO.PAUTDB.ROOT.GSAM and detail records to the child file AWS.M2.CARDDEMO.PAUTDB.CHILD.GSAM. | medium | app/app-authorization-ims-db2-mq/jcl/UNLDGSAM.JCL:26-27, app/app-authorization-ims-db2-mq/jcl/UNLDGSAM.JCL:36-43, app/app-authorization-ims-db2-mq/ims/DLIGSAMP.PSB:18-23, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:222-223 |
| CAPAM-BR-194 | Run pending authorization program in batch region | design note | THE Pending Authorization GSAM Unload job SHALL use the root and child output files only if they already exist, holding them exclusively and keeping them whether the job succeeds or fails. | medium | app/app-authorization-ims-db2-mq/jcl/UNLDGSAM.JCL:26-27, app/app-authorization-ims-db2-mq/jcl/UNLDGSAM.JCL:36-43, app/app-authorization-ims-db2-mq/ims/DLIGSAMP.PSB:18-23, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:222-223 |

### Key entities

None found in the source.

### Needs clarification

- SME-233: The pending-authorization unload run is configured with the parameter 'DLI,DBUNLDGS,DLIGSAMP,,,,,,,,,,,N' and program specification DLIGSAMP. Do any of these settings carry business meaning that the new unload must keep? (Authorization platform team) On CAPAM-BR-194.
- SME-234: Is the unload's 'summary output file' the same as the pending-authorization root-segment file, and its 'detail output file' the same as the child-segment file? (Authorization platform team) On CAPAM-BR-194.
- SME-235: For the pending-authorization unload (DBUNLDGS), how should errors and end of data be handled? Should any unexpected read or write result stop the run abnormally with return code 16, and how should the end of the database and the end of each summary's details be detected? (Batch operations team) On CAPAM-BR-194.

### Decision table gaps

None.
