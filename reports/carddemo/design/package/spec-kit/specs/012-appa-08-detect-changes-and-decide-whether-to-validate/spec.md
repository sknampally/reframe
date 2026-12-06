# Feature specification: Detect changes and decide whether to validate

**Feature:** APPA-C08 · Account Profile and Payment Administration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (APPA-C08)

As an operator, I want the system to recognise whether I actually changed anything, so that unchanged details are not validated or saved and changed details are fully checked before I confirm.

Decides whether the operator actually changed anything before any checking or saving happens. Unchanged details are neither validated nor saved; changed details are checked in full once, and the operator is asked to confirm only when every check passes. It must never treat a difference in letter case or surrounding spaces in text as a change, and must never miss a change to an amount, date, phone, SSN or FICO score.

**Acceptance scenarios:**

1. **Given** Last Name fetched: SMITH; Last Name entered: "smith ", **when** the Account Update screen processes these inputs, **then** Treated as no change (APPA-C08-AC-01)
2. **Given** Credit Limit fetched: 5000.00; Credit Limit entered: 6000.00, **when** the Account Update screen processes these inputs, **then** Treated as a change (APPA-C08-AC-02)
3. **Given** All fields: as fetched; Key pressed: Enter, **when** the Account Update screen processes these inputs, **then** Message 'No change detected with respect to values fetched.'; no confirmation prompt; nothing saved (APPA-C08-AC-03)
4. **Given** Update status: 'N' (awaiting confirmation); Key pressed: PF5, **when** the Account Update screen processes these inputs, **then** No field validation is repeated (APPA-C08-AC-04)
5. **Given** Credit Limit: changed to 6000.00; All other fields: valid, **when** the Account Update screen processes these inputs, **then** Changes accepted; user asked to confirm (status 'N') (APPA-C08-AC-05)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C08-N-01**: The system shall recognise when nothing has changed, comparing names, address, state, country, ZIP, group, government ID and primary holder indicator without regard to letter case or surrounding spaces and amounts, dates, phones, SSN and FICO score exactly, and then show 'No change detected with respect to values fetched.' without validating or asking to save. (restates APPA-REQ-F-042, APPA-REQ-F-043)
- **APPA-C08-N-02**: The system shall validate a set of changes in full, starting with Account Status and Open Date, ask the operator to confirm the save only when every field passes, and not validate again changes that are already validated or saved. (restates APPA-REQ-F-044, APPA-REQ-F-045)

## Requirements

### Functional requirements

- **APPA-REQ-F-042** (business rule): The system shall recognise when nothing has changed, comparing names, address, state, country, ZIP, group, government ID and primary holder indicator without regard to letter case or surrounding spaces and amounts, dates, phones, SSN and FICO score exactly, and then show 'No change detected with respect to values fetched.' without validating or asking to save. *As built today:* When the user submits the account update screen after details are shown, the system shall compare every account and customer field with the values fetched, ignoring letter case and surrounding spaces for text fields (names, address, state, country, zip, group id, government id, primary holder flag) and comparing amounts, dates, phones, SSN and FICO exactly. Rules: APPA-BR-070.
- **APPA-REQ-F-043** (business rule): The system shall recognise when nothing has changed, comparing names, address, state, country, ZIP, group, government ID and primary holder indicator without regard to letter case or surrounding spaces and amounts, dates, phones, SSN and FICO score exactly, and then show 'No change detected with respect to values fetched.' without validating or asking to save. *As built today:* When no field differs from the fetched values, the system shall skip all field validation, clear any field error flags, show 'No change detected with respect to values fetched.' and not ask for save confirmation. Rules: APPA-BR-071.
- **APPA-REQ-F-044** (design note): The system shall validate a set of changes in full, starting with Account Status and Open Date, ask the operator to confirm the save only when every field passes, and not validate again changes that are already validated or saved. *As built today:* While the changes are already validated and waiting for confirmation (status 'N') or already saved (status 'C'), the system shall not validate the fields again and shall clear any field error flags. Rules: APPA-BR-072.
- **APPA-REQ-F-045** (business rule): The system shall validate a set of changes in full, starting with Account Status and Open Date, ask the operator to confirm the save only when every field passes, and not validate again changes that are already validated or saved. *As built today:* When at least one field differs and the changes are not yet awaiting confirmation or saved, the system shall validate all fields starting with Account Status and Open Date, and ask the user to confirm the save only if all pass. Rules: APPA-BR-073.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-070 | Detect changes between old and new details | business rule | WHEN the user submits the account update screen after details are shown, THE Account Update screen SHALL compare every account and customer field with the values fetched, ignoring letter case and surrounding spaces for text fields (names, address, state, country, zip, group id, government id, primary holder flag) and comparing amounts, dates, phones, SSN and FICO exactly. | high | app/cbl/COACTUPC.cbl:1429-1476, app/cbl/COACTUPC.cbl:1671-1675, app/cbl/COACTUPC.cbl:1681-1779, app/cbl/COACTUPC.cbl:168-170 |
| APPA-BR-071 | Detect changes against fetched values | business rule | WHEN no field differs from the fetched values, THE Account Update screen SHALL skip all field validation, clear any field error flags, show 'No change detected with respect to values fetched.' and not ask for save confirmation. | high | app/cbl/COACTUPC.cbl:1429-1476, app/cbl/COACTUPC.cbl:1671-1675, app/cbl/COACTUPC.cbl:1681-1779, app/cbl/COACTUPC.cbl:168-170 |
| APPA-BR-072 | Skip edits when nothing changed | design note | WHEN the changes are already validated and waiting for confirmation (status 'N') or already saved (status 'C'), THE Account Update screen SHALL not validate the fields again and SHALL clear any field error flags. | high | app/cbl/COACTUPC.cbl:1429-1476, app/cbl/COACTUPC.cbl:1671-1675, app/cbl/COACTUPC.cbl:1681-1779, app/cbl/COACTUPC.cbl:168-170 |
| APPA-BR-073 | Skip editing when nothing to validate | business rule | WHEN at least one field differs and the changes are not yet awaiting confirmation or saved, THE Account Update screen SHALL validate all fields starting with Account Status and Open Date, and only if all pass SHALL ask the user to confirm the save. | high | app/cbl/COACTUPC.cbl:1429-1476, app/cbl/COACTUPC.cbl:1671-1675, app/cbl/COACTUPC.cbl:1681-1779, app/cbl/COACTUPC.cbl:168-170 |

### Key entities

- CSMSG02Y (file record)
- CVACT01Y (file record)
- CVACT03Y (file record)
- CVCUS01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSLKPCDY (working storage)
- CSMSG01Y (working storage)
- CSSETATY (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CSUTLDPY (working storage)
- CSUTLDWY (working storage)
- CVCRD01Y (working storage)

### Needs clarification

- DEF-035: Confirm this is deliberate: Because text fields are compared ignoring case and surrounding spaces, a correction that only changes capitalisation (e.g. 'smith' to 'Smith') is reported as 'No change detected' and cannot be saved. (Subject-matter expert) On APPA-BR-071, APPA-BR-072, APPA-BR-073.

### Decision table gaps

None.
