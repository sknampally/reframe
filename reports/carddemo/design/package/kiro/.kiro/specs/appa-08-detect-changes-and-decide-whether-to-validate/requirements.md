# Requirements: Detect changes and decide whether to validate (APPA-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk high

## Introduction

Decides whether the operator actually changed anything before any checking or saving happens. Unchanged details are neither validated nor saved; changed details are checked in full once, and the operator is asked to confirm only when every check passes. It must never treat a difference in letter case or surrounding spaces in text as a change, and must never miss a change to an amount, date, phone, SSN or FICO score.

**User story:** As an operator, I want the system to recognise whether I actually changed anything, so that unchanged details are not validated or saved and changed details are fully checked before I confirm.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C08-N-01**: The system shall recognise when nothing has changed, comparing names, address, state, country, ZIP, group, government ID and primary holder indicator without regard to letter case or surrounding spaces and amounts, dates, phones, SSN and FICO score exactly, and then show 'No change detected with respect to values fetched.' without validating or asking to save. (restates APPA-REQ-F-042, APPA-REQ-F-043)
- **APPA-C08-N-02**: The system shall validate a set of changes in full, starting with Account Status and Open Date, ask the operator to confirm the save only when every field passes, and not validate again changes that are already validated or saved. (restates APPA-REQ-F-044, APPA-REQ-F-045)

## Requirements

### Requirement 1: APPA-REQ-F-042 (business rule)

**Business need (APPA-C08-N-01):** The system shall recognise when nothing has changed, comparing names, address, state, country, ZIP, group, government ID and primary holder indicator without regard to letter case or surrounding spaces and amounts, dates, phones, SSN and FICO score exactly, and then show 'No change detected with respect to values fetched.' without validating or asking to save.

**As built today:** When the user submits the account update screen after details are shown, the system shall compare every account and customer field with the values fetched, ignoring letter case and surrounding spaces for text fields (names, address, state, country, zip, group id, government id, primary holder flag) and comparing amounts, dates, phones, SSN and FICO exactly.

#### Acceptance criteria

1. When the user submits the account update screen after details are shown, the system shall compare every account and customer field with the values fetched, ignoring letter case and surrounding spaces for text fields (names, address, state, country, zip, group id, government id, primary holder flag) and comparing amounts, dates, phones, SSN and FICO exactly. (rules APPA-BR-070)
2. GIVEN Last Name fetched: SMITH; Last Name entered: "smith " WHEN the Account Update screen processes these inputs THEN Treated as no change (APPA-C08-AC-01; APPA-BR-070)
3. GIVEN Credit Limit fetched: 5000.00; Credit Limit entered: 6000.00 WHEN the Account Update screen processes these inputs THEN Treated as a change (APPA-C08-AC-02; APPA-BR-070)

### Requirement 2: APPA-REQ-F-043 (business rule)

**Business need (APPA-C08-N-01):** The system shall recognise when nothing has changed, comparing names, address, state, country, ZIP, group, government ID and primary holder indicator without regard to letter case or surrounding spaces and amounts, dates, phones, SSN and FICO score exactly, and then show 'No change detected with respect to values fetched.' without validating or asking to save.

**As built today:** When no field differs from the fetched values, the system shall skip all field validation, clear any field error flags, show 'No change detected with respect to values fetched.' and not ask for save confirmation.

#### Acceptance criteria

1. When no field differs from the fetched values, the system shall skip all field validation, clear any field error flags, show 'No change detected with respect to values fetched.' and not ask for save confirmation. (rules APPA-BR-071)
2. GIVEN All fields: as fetched; Key pressed: Enter WHEN the Account Update screen processes these inputs THEN Message 'No change detected with respect to values fetched.'; no confirmation prompt; nothing saved (APPA-C08-AC-03; APPA-BR-071) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: APPA-REQ-F-044 (design note)

**Business need (APPA-C08-N-02):** The system shall validate a set of changes in full, starting with Account Status and Open Date, ask the operator to confirm the save only when every field passes, and not validate again changes that are already validated or saved.

**As built today:** While the changes are already validated and waiting for confirmation (status 'N') or already saved (status 'C'), the system shall not validate the fields again and shall clear any field error flags.

#### Acceptance criteria

1. While the changes are already validated and waiting for confirmation (status 'N') or already saved (status 'C'), the system shall not validate the fields again and shall clear any field error flags. (rules APPA-BR-072)
2. GIVEN Update status: 'N' (awaiting confirmation); Key pressed: PF5 WHEN the Account Update screen processes these inputs THEN No field validation is repeated (APPA-C08-AC-04; APPA-BR-072) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: APPA-REQ-F-045 (business rule)

**Business need (APPA-C08-N-02):** The system shall validate a set of changes in full, starting with Account Status and Open Date, ask the operator to confirm the save only when every field passes, and not validate again changes that are already validated or saved.

**As built today:** When at least one field differs and the changes are not yet awaiting confirmation or saved, the system shall validate all fields starting with Account Status and Open Date, and ask the user to confirm the save only if all pass.

#### Acceptance criteria

1. When at least one field differs and the changes are not yet awaiting confirmation or saved, the system shall validate all fields starting with Account Status and Open Date, and ask the user to confirm the save only if all pass. (rules APPA-BR-073)
2. GIVEN Credit Limit: changed to 6000.00; All other fields: valid WHEN the Account Update screen processes these inputs THEN Changes accepted; user asked to confirm (status 'N') (APPA-C08-AC-05; APPA-BR-073)
