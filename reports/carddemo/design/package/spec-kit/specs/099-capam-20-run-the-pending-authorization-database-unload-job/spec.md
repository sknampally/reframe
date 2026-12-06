# Feature specification: Run the pending authorization database unload job

**Feature:** CAPAM-C20 · Card Authorization and Pending Authorization Management · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of CAPAM-C19 Unload pending authorization summaries and details to extract files.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

## User scenarios and testing

### User story (CAPAM-C20)

As an operations analyst, I want a job that replaces the previous root and child extracts with a fresh unload of the pending authorization database, so that a current backup is kept and a failed run leaves no partial extracts.

A scheduled job runs the pending authorization unload so that the summary and detail extracts are replaced with a fresh copy each time. A failed run must never leave partial extracts behind.

**Acceptance scenarios:**

1. **Given** ROOT.FILEO and CHILD.FILEO: left from last run, **when** the Pending Authorization Database Unload job processes these inputs, **then** Both files are deleted before the unload step runs. (CAPAM-C20-AC-01)
2. **Given** pending authorization database: 1 summary with 3 details, **when** the Pending Authorization Database Unload job processes these inputs, **then** ROOT.FILEO gets 1 record of 100 bytes and CHILD.FILEO gets 3 records of 206 bytes. (CAPAM-C20-AC-02)
3. **Given** unload step: abends, **when** the job processes these inputs, **then** ROOT.FILEO and CHILD.FILEO are deleted. (CAPAM-C20-AC-03)
4. **Given** unload step: ends normally, **when** the job processes these inputs, **then** ROOT.FILEO and CHILD.FILEO are cataloged. (CAPAM-C20-AC-04)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C20-N-01**: The system shall replace the previous summary and detail extracts with a fresh unload of all pending authorizations, without stopping online use of the data. (restates CAPAM-REQ-F-174, CAPAM-REQ-F-175)
- **CAPAM-C20-N-02**: The system shall keep the new extracts only when the unload succeeds, and delete them when it fails, so that no partial extract is left. (restates CAPAM-REQ-F-176, CAPAM-REQ-N-011)

## Requirements

### Functional requirements

- **CAPAM-REQ-F-174** (design note): The system shall replace the previous summary and detail extracts with a fresh unload of all pending authorizations, without stopping online use of the data. *As built today:* The system shall first delete the previous root extract (AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO) and child extract (AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO), which must already exist. Rules: CAPAM-BR-190.
- **CAPAM-REQ-F-175** (design note): The system shall replace the previous summary and detail extracts with a fresh unload of all pending authorizations, without stopping online use of the data. *As built today:* The system shall run the unload program (PAUDBUNL) with program specification PAUTBUNL, reading the pending authorization database and its index in shared mode and writing summaries to a new root extract of fixed 100-byte records and details to a new child extract of fixed 206-byte records. Rules: CAPAM-BR-191.
- **CAPAM-REQ-F-176** (error handling): The system shall keep the new extracts only when the unload succeeds, and delete them when it fails, so that no partial extract is left. *As built today:* When the unload step ends normally, the system shall catalog both new extracts. Rules: CAPAM-BR-192.
- **CAPAM-REQ-N-011** (error handling): The system shall keep the new extracts only when the unload succeeds, and delete them when it fails, so that no partial extract is left. *As built today:* If the unload step fails, then the system shall delete both new extracts. Rules: CAPAM-BR-192.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CAPAM-BR-190 | Unload pending authorizations to root and child extracts | design note | THE Pending Authorization Database Unload job SHALL first delete the previous root extract (AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO) and child extract (AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO), which must already exist. | medium | app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:25-36, app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:38-39, app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:48-59, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:43-48 |
| CAPAM-BR-191 | Unload pending authorizations to root and child extracts | design note | THE Pending Authorization Database Unload job SHALL run the unload program (PAUDBUNL) with program specification PAUTBUNL, reading the pending authorization database and its index in shared mode and writing summaries to a new root extract of fixed 100-byte records and details to a new child extract of fixed 206-byte records. | medium | app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:25-36, app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:38-39, app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:48-59, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:43-48 |
| CAPAM-BR-192 | Unload pending authorizations to root and child extracts | error handling | WHEN the unload step ends normally, THE job SHALL catalog both new extracts; WHEN it fails, THE job SHALL delete them. | medium | app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:25-36, app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:38-39, app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:48-59, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:43-48 |

### Key entities

None found in the source.

### Needs clarification

- SME-265: Should the pending-authorization unload write each summary record to the root extract file, and with what content? (Authorization domain team) On CAPAM-BR-192.
- SME-266: Are the 'authorization detail extract file' and the 'authorization child unload file' the same output? (Batch operations team) On CAPAM-BR-192.
- SME-267: Beyond deleting both extracts on failure, how should the pending-authorization unload (PAUDBUNL) handle unexpected database read results and failures to open its output files? (Batch operations team) On CAPAM-BR-192.
- SME-268: The pending-authorization unload skips summaries with a non-numeric account ID without notice. Should these skipped summaries be counted or reported? (Authorization domain team) On CAPAM-BR-192.
- SME-296: The pending authorization unload creates a file for detail records and reads each summary's details, but no rule says the details are written to that file. Should each detail record be written to the detail unload file, and in what form? (Authorization domain team) On CAPAM-BR-192.
- SME-297: Please confirm that the pending authorization summary records should be written to the root (summary) unload file. (Batch operations) On CAPAM-BR-192.
- SME-298: During the pending authorization unload, what should happen when reading a summary or detail record returns an error other than end of data? Should the run stop with an error? And should summaries skipped because their account number is not numeric be reported? (Authorization domain team) On CAPAM-BR-192.
- DEF-125: Is this intended? The clean-up step names both extracts with DISP=OLD, so if either file does not exist (first run, or after a failed run deleted them) the job stops with a JCL error before unloading. (Subject-matter expert) On CAPAM-BR-192.

### Decision table gaps

None.
