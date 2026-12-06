# Feature specification: Back up the pending authorization database

**Feature:** CAPAM-C16 · Card Authorization and Pending Authorization Management · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CAPAM-C16)

As an operations administrator, I want to unload the whole pending authorization database to a file, so that it can be backed up and recovered.

Operations administrators take a full backup of the pending authorization data that can be used for recovery. A run must never leave a partial or failed backup in place of a good one.

**Acceptance scenarios:**

1. **Given** Unload file from a previous run: present, **when** the job processes these inputs, **then** It is deleted before the unload step runs. (CAPAM-C16-AC-01)
2. **Given** Pending authorization database: holds summary and detail segments, **when** the job processes these inputs, **then** A new file AWS.M2.CARDDEMO.IMSDATA.DBPAUTP0 is written with the unloaded records. (CAPAM-C16-AC-02)
3. **Given** Unload step: abends, **when** the job processes these inputs, **then** The partly written unload file is deleted. (CAPAM-C16-AC-03)
4. **Given** Unload step: completes normally, **when** the job processes these inputs, **then** The unload file is cataloged. (CAPAM-C16-AC-04)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C16-N-01**: The system shall take a complete backup of all pending authorization data, replacing the previous backup, without stopping online use of the data. (restates CAPAM-REQ-F-142, CAPAM-REQ-F-143)
- **CAPAM-C16-N-02**: The system shall keep a new backup only when the backup run succeeds, and discard it when the run fails. (restates CAPAM-REQ-F-144)

## Requirements

### Functional requirements

- **CAPAM-REQ-F-142** (design note): The system shall take a complete backup of all pending authorization data, replacing the previous backup, without stopping online use of the data. *As built today:* When the pending authorization unload job runs, the system shall first delete any earlier unload file (AWS.M2.CARDDEMO.IMSDATA.DBPAUTP0). Rules: CAPAM-BR-154.
- **CAPAM-REQ-F-143** (design note): The system shall take a complete backup of all pending authorization data, replacing the previous backup, without stopping online use of the data. *As built today:* When the pending authorization unload job runs, the system shall run the IMS database unload utility to read the pending authorization database and its index in shared mode and write all of it to a new unload file of variable-length records up to 27990 bytes. Rules: CAPAM-BR-155.
- **CAPAM-REQ-F-144** (error handling): The system shall keep a new backup only when the backup run succeeds, and discard it when the run fails. *As built today:* When the unload step ends, the system shall keep and catalog the new unload file if the step succeeded, and delete it if the step failed. Rules: CAPAM-BR-156.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CAPAM-BR-154 | Unload pending authorization database to file | design note | WHEN the pending authorization unload job (DBPAUTP0) runs, THE job SHALL first delete any earlier unload file (AWS.M2.CARDDEMO.IMSDATA.DBPAUTP0). | medium | app/app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl:1-2, app/app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl:7-10, app/app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl:15-16, app/app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl:25-32 |
| CAPAM-BR-155 | Unload pending authorization database to file | design note | WHEN the pending authorization unload job (DBPAUTP0) runs, THE job SHALL run the IMS database unload utility (DFSURGU0, parameter 'ULU,DFSURGU0,DBPAUTP0') to read the pending authorization database (OEM.IMS.IMSP.PAUTHDB) and its index (OEM.IMS.IMSP.PAUTHDBX) in shared mode and write all of it to a new unload file of variable-length records up to 27990 bytes. | medium | app/app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl:1-2, app/app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl:7-10, app/app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl:15-16, app/app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl:25-32 |
| CAPAM-BR-156 | Unload pending authorization database to file | error handling | WHEN the unload step ends, THE job SHALL keep and catalog the new unload file if the step succeeded, and delete it if the step failed. | medium | app/app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl:1-2, app/app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl:7-10, app/app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl:15-16, app/app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl:25-32 |

### Key entities

None found in the source.

### Needs clarification

- SME-232: The pending-authorization unload writes variable-length records of up to 27,990 bytes. Does any downstream consumer depend on this exact file layout, or may the new system export in a different format? (Data migration team) On CAPAM-BR-156.

### Decision table gaps

None.
