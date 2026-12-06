# Feature specification: Secure online transaction CT02 under the CARD profile

**Feature:** SOAA-C07 · System Operations and Application Administration · Technical

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (SOAA-C07)

As a security administrator, I want online transaction CT02 added to the CARD transaction-group security profile, so that access to CT02 is controlled by that profile and the command results are recorded.

A security administration step that puts online transaction CT02 under the CARD transaction-group security profile, so that this profile decides who may run CT02. It must add CT02 to that profile and no other. It must keep a record of the command's outcome.

**Acceptance scenarios:**

1. **Given** profile: CARD in class GCICSTRN; transaction: CT02, **when** the online transaction security administration job processes these inputs, **then** CT02 becomes protected by the CARD profile; the RALT command result appears in the job output. (SOAA-C07-AC-01)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **SOAA-C07-N-01**: The system shall control access to online transaction CT02 through the CARD transaction-group security profile (resource class GCICSTRN). (restates SOAA-REQ-F-061)
- **SOAA-C07-N-02**: The system shall record the outcome of the security change in the job's output. (restates SOAA-REQ-F-062)

## Requirements

### Functional requirements

- **SOAA-REQ-F-061** (business rule): The system shall control access to online transaction CT02 through the CARD transaction-group security profile (resource class GCICSTRN). *As built today:* The system shall add online transaction CT02 as a member of the transaction-group security profile CARD in resource class GCICSTRN. Rules: SOAA-BR-063.
- **SOAA-REQ-F-062** (business rule): The system shall record the outcome of the security change in the job's output. *As built today:* The system shall write the results of the security command to the job's printed output. Rules: SOAA-BR-063.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| SOAA-BR-063 | Add transaction CT02 to card profile | business rule | THE online transaction security administration job SHALL add online transaction CT02 as a member of the transaction-group security profile CARD (resource class GCICSTRN) and write the command results to the job's printed output. | medium | samples/jcl/RACFCMDS.jcl:19-25 |

### Key entities

None found in the source.

### Needs clarification

- SME-272: In the security administration job, the command that adds user AWSCODR to group M2APPDEV comes after the job's end marker, so the legacy job may never run it. Should the new system make this group connection in the same run, in a separate run, or not at all? (Security administration) On SOAA-BR-063.
- SME-273: The security administration job always uses the same user (AWSCODR), group (M2APPDEV), transaction (CT02) and profile (CARD). Should the new system keep these values fixed, or let an administrator supply them each time? (Security administration) On SOAA-BR-063.

### Decision table gaps

None.
