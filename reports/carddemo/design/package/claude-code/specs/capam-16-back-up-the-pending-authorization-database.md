# Back up the pending authorization database (CAPAM-C16)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Card Authorization and Pending Authorization Management · runs as scheduled job · risk high

## Introduction

Operations administrators take a full backup of the pending authorization data that can be used for recovery. A run must never leave a partial or failed backup in place of a good one.

**User story:** As an operations administrator, I want to unload the whole pending authorization database to a file, so that it can be backed up and recovered.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C16-N-01**: The system shall take a complete backup of all pending authorization data, replacing the previous backup, without stopping online use of the data. (restates CAPAM-REQ-F-142, CAPAM-REQ-F-143)
- **CAPAM-C16-N-02**: The system shall keep a new backup only when the backup run succeeds, and discard it when the run fails. (restates CAPAM-REQ-F-144)

## Requirements

### Requirement 1: CAPAM-REQ-F-142 (design note)

**Business need (CAPAM-C16-N-01):** The system shall take a complete backup of all pending authorization data, replacing the previous backup, without stopping online use of the data.

**As built today:** When the pending authorization unload job runs, the system shall first delete any earlier unload file (AWS.M2.CARDDEMO.IMSDATA.DBPAUTP0).

#### Acceptance criteria

1. When the pending authorization unload job runs, the system shall first delete any earlier unload file (AWS.M2.CARDDEMO.IMSDATA.DBPAUTP0). (rules CAPAM-BR-154)
2. GIVEN Unload file from a previous run: present WHEN the job processes these inputs THEN It is deleted before the unload step runs. (CAPAM-C16-AC-01; CAPAM-BR-154)

### Requirement 2: CAPAM-REQ-F-143 (design note)

**Business need (CAPAM-C16-N-01):** The system shall take a complete backup of all pending authorization data, replacing the previous backup, without stopping online use of the data.

**As built today:** When the pending authorization unload job runs, the system shall run the IMS database unload utility to read the pending authorization database and its index in shared mode and write all of it to a new unload file of variable-length records up to 27990 bytes.

#### Acceptance criteria

1. When the pending authorization unload job runs, the system shall run the IMS database unload utility to read the pending authorization database and its index in shared mode and write all of it to a new unload file of variable-length records up to 27990 bytes. (rules CAPAM-BR-155)
2. GIVEN Pending authorization database: holds summary and detail segments WHEN the job processes these inputs THEN A new file AWS.M2.CARDDEMO.IMSDATA.DBPAUTP0 is written with the unloaded records. (CAPAM-C16-AC-02; CAPAM-BR-155)

### Requirement 3: CAPAM-REQ-F-144 (error handling)

**Business need (CAPAM-C16-N-02):** The system shall keep a new backup only when the backup run succeeds, and discard it when the run fails.

**As built today:** When the unload step ends, the system shall keep and catalog the new unload file if the step succeeded, and delete it if the step failed.

#### Acceptance criteria

1. When the unload step ends, the system shall keep and catalog the new unload file if the step succeeded, and delete it if the step failed. (rules CAPAM-BR-156)
2. GIVEN Unload step: abends WHEN the job processes these inputs THEN The partly written unload file is deleted. (CAPAM-C16-AC-03; CAPAM-BR-156)
3. GIVEN Unload step: completes normally WHEN the job processes these inputs THEN The unload file is cataloged. (CAPAM-C16-AC-04; CAPAM-BR-156)

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CAPAM-BR-154 | Unload pending authorization database to file | design note | WHEN the pending authorization unload job (DBPAUTP0) runs, THE job SHALL first delete any earlier unload file (AWS.M2.CARDDEMO.IMSDATA.DBPAUTP0). | medium | app/app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl:1-2, app/app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl:7-10, app/app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl:15-16, app/app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl:25-32 |
| CAPAM-BR-155 | Unload pending authorization database to file | design note | WHEN the pending authorization unload job (DBPAUTP0) runs, THE job SHALL run the IMS database unload utility (DFSURGU0, parameter 'ULU,DFSURGU0,DBPAUTP0') to read the pending authorization database (OEM.IMS.IMSP.PAUTHDB) and its index (OEM.IMS.IMSP.PAUTHDBX) in shared mode and write all of it to a new unload file of variable-length records up to 27990 bytes. | medium | app/app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl:1-2, app/app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl:7-10, app/app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl:15-16, app/app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl:25-32 |
| CAPAM-BR-156 | Unload pending authorization database to file | error handling | WHEN the unload step ends, THE job SHALL keep and catalog the new unload file if the step succeeded, and delete it if the step failed. | medium | app/app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl:1-2, app/app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl:7-10, app/app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl:15-16, app/app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl:25-32 |

### Worked examples

- CAPAM-BR-154: Unload file from a previous run = present → It is deleted before the unload step runs.
- CAPAM-BR-155: Pending authorization database = holds summary and detail segments → A new file AWS.M2.CARDDEMO.IMSDATA.DBPAUTP0 is written with the unloaded records.
- CAPAM-BR-156: Unload step = abends → The partly written unload file is deleted.
- CAPAM-BR-156: Unload step = completes normally → The unload file is cataloged.

## Decision tables

None.

## Design notes

- CAPAM-BR-154: A scheduled backup job that replaces the previous backup of the pending authorization store. It should write the new backup under a new name and swap it in only when the run succeeds, so that a good backup is always there.
- CAPAM-BR-155: A full backup of the whole pending authorization store (summaries and their authorizations) taken while online work continues, for example a consistent database snapshot or export, using the store's own backup tooling.

## Open questions

- SME-232: The pending-authorization unload writes variable-length records of up to 27,990 bytes. Does any downstream consumer depend on this exact file layout, or may the new system export in a different format? (Data migration team) On CAPAM-BR-156.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (4 in all).
