# Design: Back up the pending authorization database (CAPAM-C16)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Operations administrators take a full backup of the pending authorization data that can be used for recovery. A run must never leave a partial or failed backup in place of a good one.

Runs as scheduled job.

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