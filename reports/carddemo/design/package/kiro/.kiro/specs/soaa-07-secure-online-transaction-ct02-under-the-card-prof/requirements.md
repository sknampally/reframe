# Requirements: Secure online transaction CT02 under the CARD profile (SOAA-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Technical · System Operations and Application Administration · runs as scheduled job · risk high

## Introduction

A security administration step that puts online transaction CT02 under the CARD transaction-group security profile, so that this profile decides who may run CT02. It must add CT02 to that profile and no other. It must keep a record of the command's outcome.

**User story:** As a security administrator, I want online transaction CT02 added to the CARD transaction-group security profile, so that access to CT02 is controlled by that profile and the command results are recorded.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **SOAA-C07-N-01**: The system shall control access to online transaction CT02 through the CARD transaction-group security profile (resource class GCICSTRN). (restates SOAA-REQ-F-061)
- **SOAA-C07-N-02**: The system shall record the outcome of the security change in the job's output. (restates SOAA-REQ-F-062)

## Requirements

### Requirement 1: SOAA-REQ-F-061 (business rule)

**Business need (SOAA-C07-N-01):** The system shall control access to online transaction CT02 through the CARD transaction-group security profile (resource class GCICSTRN).

**As built today:** The system shall add online transaction CT02 as a member of the transaction-group security profile CARD in resource class GCICSTRN.

#### Acceptance criteria

1. The system shall add online transaction CT02 as a member of the transaction-group security profile CARD in resource class GCICSTRN. (rules SOAA-BR-063)
2. GIVEN profile: CARD in class GCICSTRN; transaction: CT02 WHEN the online transaction security administration job processes these inputs THEN CT02 becomes protected by the CARD profile; the RALT command result appears in the job output. (SOAA-C07-AC-01; SOAA-BR-063)

### Requirement 2: SOAA-REQ-F-062 (business rule)

**Business need (SOAA-C07-N-02):** The system shall record the outcome of the security change in the job's output.

**As built today:** The system shall write the results of the security command to the job's printed output.

#### Acceptance criteria

1. The system shall write the results of the security command to the job's printed output. (rules SOAA-BR-063)
2. GIVEN profile: CARD in class GCICSTRN; transaction: CT02 WHEN the online transaction security administration job processes these inputs THEN CT02 becomes protected by the CARD profile; the RALT command result appears in the job output. (SOAA-C07-AC-01; SOAA-BR-063)
