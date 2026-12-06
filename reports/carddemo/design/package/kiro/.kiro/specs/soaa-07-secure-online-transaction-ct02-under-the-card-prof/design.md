# Design: Secure online transaction CT02 under the CARD profile (SOAA-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

A security administration step that puts online transaction CT02 under the CARD transaction-group security profile, so that this profile decides who may run CT02. It must add CT02 to that profile and no other. It must keep a record of the command's outcome.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| SOAA-BR-063 | Add transaction CT02 to card profile | business rule | THE online transaction security administration job SHALL add online transaction CT02 as a member of the transaction-group security profile CARD (resource class GCICSTRN) and write the command results to the job's printed output. | medium | samples/jcl/RACFCMDS.jcl:19-25 |

### Worked examples

- SOAA-BR-063: profile = CARD in class GCICSTRN; transaction = CT02 → CT02 becomes protected by the CARD profile; the RALT command result appears in the job output.

## Decision tables

None.

## Design notes

None.

## Open questions

- SME-272: In the security administration job, the command that adds user AWSCODR to group M2APPDEV comes after the job's end marker, so the legacy job may never run it. Should the new system make this group connection in the same run, in a separate run, or not at all? (Security administration) On SOAA-BR-063.
- SME-273: The security administration job always uses the same user (AWSCODR), group (M2APPDEV), transaction (CT02) and profile (CARD). Should the new system keep these values fixed, or let an administrator supply them each time? (Security administration) On SOAA-BR-063.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (1 in all).