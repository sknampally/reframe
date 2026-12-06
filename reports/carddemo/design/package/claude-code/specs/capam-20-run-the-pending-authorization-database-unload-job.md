# Run the pending authorization database unload job (CAPAM-C20)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of CAPAM-C19 Unload pending authorization summaries and details to extract files.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

Transaction Processing · Card Authorization and Pending Authorization Management · runs as scheduled job · risk medium

## Introduction

A scheduled job runs the pending authorization unload so that the summary and detail extracts are replaced with a fresh copy each time. A failed run must never leave partial extracts behind.

**User story:** As an operations analyst, I want a job that replaces the previous root and child extracts with a fresh unload of the pending authorization database, so that a current backup is kept and a failed run leaves no partial extracts.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C20-N-01**: The system shall replace the previous summary and detail extracts with a fresh unload of all pending authorizations, without stopping online use of the data. (restates CAPAM-REQ-F-174, CAPAM-REQ-F-175)
- **CAPAM-C20-N-02**: The system shall keep the new extracts only when the unload succeeds, and delete them when it fails, so that no partial extract is left. (restates CAPAM-REQ-F-176, CAPAM-REQ-N-011)

## Requirements

### Requirement 1: CAPAM-REQ-F-174 (design note)

**Business need (CAPAM-C20-N-01):** The system shall replace the previous summary and detail extracts with a fresh unload of all pending authorizations, without stopping online use of the data.

**As built today:** The system shall first delete the previous root extract (AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO) and child extract (AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO), which must already exist.

#### Acceptance criteria

1. The system shall first delete the previous root extract (AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO) and child extract (AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO), which must already exist. (rules CAPAM-BR-190)
2. GIVEN ROOT.FILEO and CHILD.FILEO: left from last run WHEN the Pending Authorization Database Unload job processes these inputs THEN Both files are deleted before the unload step runs. (CAPAM-C20-AC-01; CAPAM-BR-190)

### Requirement 2: CAPAM-REQ-F-175 (design note)

**Business need (CAPAM-C20-N-01):** The system shall replace the previous summary and detail extracts with a fresh unload of all pending authorizations, without stopping online use of the data.

**As built today:** The system shall run the unload program (PAUDBUNL) with program specification PAUTBUNL, reading the pending authorization database and its index in shared mode and writing summaries to a new root extract of fixed 100-byte records and details to a new child extract of fixed 206-byte records.

#### Acceptance criteria

1. The system shall run the unload program (PAUDBUNL) with program specification PAUTBUNL, reading the pending authorization database and its index in shared mode and writing summaries to a new root extract of fixed 100-byte records and details to a new child extract of fixed 206-byte records. (rules CAPAM-BR-191)
2. GIVEN pending authorization database: 1 summary with 3 details WHEN the Pending Authorization Database Unload job processes these inputs THEN ROOT.FILEO gets 1 record of 100 bytes and CHILD.FILEO gets 3 records of 206 bytes. (CAPAM-C20-AC-02; CAPAM-BR-191)

### Requirement 3: CAPAM-REQ-F-176 (error handling)

**Business need (CAPAM-C20-N-02):** The system shall keep the new extracts only when the unload succeeds, and delete them when it fails, so that no partial extract is left.

**As built today:** When the unload step ends normally, the system shall catalog both new extracts.

#### Acceptance criteria

1. When the unload step ends normally, the system shall catalog both new extracts. (rules CAPAM-BR-192)
2. GIVEN unload step: ends normally WHEN the job processes these inputs THEN ROOT.FILEO and CHILD.FILEO are cataloged. (CAPAM-C20-AC-04; CAPAM-BR-192)

### Requirement 4: CAPAM-REQ-N-011 (error handling)

**Business need (CAPAM-C20-N-02):** The system shall keep the new extracts only when the unload succeeds, and delete them when it fails, so that no partial extract is left.

**As built today:** If the unload step fails, then the system shall delete both new extracts.

#### Acceptance criteria

1. If the unload step fails, then the system shall delete both new extracts. (rules CAPAM-BR-192)
2. GIVEN unload step: abends WHEN the job processes these inputs THEN ROOT.FILEO and CHILD.FILEO are deleted. (CAPAM-C20-AC-03; CAPAM-BR-192)

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CAPAM-BR-190 | Unload pending authorizations to root and child extracts | design note | THE Pending Authorization Database Unload job SHALL first delete the previous root extract (AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO) and child extract (AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO), which must already exist. | medium | app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:25-36, app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:38-39, app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:48-59, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:43-48 |
| CAPAM-BR-191 | Unload pending authorizations to root and child extracts | design note | THE Pending Authorization Database Unload job SHALL run the unload program (PAUDBUNL) with program specification PAUTBUNL, reading the pending authorization database and its index in shared mode and writing summaries to a new root extract of fixed 100-byte records and details to a new child extract of fixed 206-byte records. | medium | app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:25-36, app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:38-39, app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:48-59, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:43-48 |
| CAPAM-BR-192 | Unload pending authorizations to root and child extracts | error handling | WHEN the unload step ends normally, THE job SHALL catalog both new extracts; WHEN it fails, THE job SHALL delete them. | medium | app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:25-36, app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:38-39, app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:48-59, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:43-48 |

### Worked examples

- CAPAM-BR-190: ROOT.FILEO and CHILD.FILEO = left from last run → Both files are deleted before the unload step runs.
- CAPAM-BR-191: pending authorization database = 1 summary with 3 details → ROOT.FILEO gets 1 record of 100 bytes and CHILD.FILEO gets 3 records of 206 bytes.
- CAPAM-BR-192: unload step = abends → ROOT.FILEO and CHILD.FILEO are deleted.
- CAPAM-BR-192: unload step = ends normally → ROOT.FILEO and CHILD.FILEO are cataloged.

## Decision tables

None.

## Design notes

- CAPAM-BR-190: The scheduled unload job replaces the previous root and child extracts. It should write to new names and swap them in on success rather than deleting first, and it must not fail when no previous extracts exist.
- CAPAM-BR-191: The job runs the unload of #19 with read-only access to the live store while online work continues. It writes summaries (100-byte records) and authorizations with their account number (206-byte records) to the two new extracts.

## Open questions

- SME-265: Should the pending-authorization unload write each summary record to the root extract file, and with what content? (Authorization domain team) On CAPAM-BR-192.
- SME-266: Are the 'authorization detail extract file' and the 'authorization child unload file' the same output? (Batch operations team) On CAPAM-BR-192.
- SME-267: Beyond deleting both extracts on failure, how should the pending-authorization unload (PAUDBUNL) handle unexpected database read results and failures to open its output files? (Batch operations team) On CAPAM-BR-192.
- SME-268: The pending-authorization unload skips summaries with a non-numeric account ID without notice. Should these skipped summaries be counted or reported? (Authorization domain team) On CAPAM-BR-192.
- SME-296: The pending authorization unload creates a file for detail records and reads each summary's details, but no rule says the details are written to that file. Should each detail record be written to the detail unload file, and in what form? (Authorization domain team) On CAPAM-BR-192.
- SME-297: Please confirm that the pending authorization summary records should be written to the root (summary) unload file. (Batch operations) On CAPAM-BR-192.
- SME-298: During the pending authorization unload, what should happen when reading a summary or detail record returns an error other than end of data? Should the run stop with an error? And should summaries skipped because their account number is not numeric be reported? (Authorization domain team) On CAPAM-BR-192.
- DEF-125: Is this intended? The clean-up step names both extracts with DISP=OLD, so if either file does not exist (first run, or after a failed run deleted them) the job stops with a JCL error before unloading. (Subject-matter expert) On CAPAM-BR-192.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (4 in all).
