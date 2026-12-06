# Requirements: Control the account update dialogue and its keys (APPA-C20)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk medium

## Introduction

Controls which actions are available at each stage of updating an account, so that a save can happen only after validated changes are explicitly confirmed. After a save succeeds or fails, the screen starts again empty, ready for the next account. It must never save by accident, and must stop safely if the update reaches a stage it does not recognise.

**User story:** As a staff user, I want the account update screen to accept only the keys that make sense at each stage and to restart cleanly after a save, so that I cannot save by accident and can move on to the next account.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C20-N-01**: The system shall offer saving only when changes have been validated and await confirmation, and otherwise treat a save request as a plain submit that saves nothing. (restates APPA-REQ-F-116)
- **APPA-C20-N-02**: The system shall offer cancelling changes only once account details have been fetched, and otherwise treat it as a plain submit. (restates APPA-REQ-F-117)
- **APPA-C20-N-03**: The system shall treat any action other than submit, exit, save or cancel as a plain submit. (restates APPA-REQ-F-118)
- **APPA-C20-N-04**: The system shall, after a save has completed or failed, clear the working data and selected account and present an empty screen prompting 'Enter or update id of account to update' unless the user exits. (restates APPA-REQ-F-119)
- **APPA-C20-N-05**: The system shall stop the update with code '0001' and message 'UNEXPECTED DATA SCENARIO' if the update reaches a stage it does not recognise. (restates APPA-REQ-F-120)

## Requirements

### Requirement 1: APPA-REQ-F-116 (business rule)

**Business need (APPA-C20-N-01):** The system shall offer saving only when changes have been validated and await confirmation, and otherwise treat a save request as a plain submit that saves nothing.

**As built today:** When the user presses F5 and the changes are not in the validated-and-awaiting-confirmation stage ('N'), the system shall treat F5 as Enter and not save.

#### Acceptance criteria

1. When the user presses F5 and the changes are not in the validated-and-awaiting-confirmation stage ('N'), the system shall treat F5 as Enter and not save. (rules APPA-BR-149)
2. GIVEN Stage: 'S' (details shown); Key: F5 WHEN the account update processes these inputs THEN Handled as Enter; nothing is saved (APPA-C20-AC-01; APPA-BR-149) *Legacy interaction: F5, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Stage: 'N' (validated, awaiting confirmation); Key: F5 WHEN the account update processes these inputs THEN The changes are saved (APPA-C20-AC-02; APPA-BR-149) *Legacy interaction: F5, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: APPA-REQ-F-117 (business rule)

**Business need (APPA-C20-N-02):** The system shall offer cancelling changes only once account details have been fetched, and otherwise treat it as a plain submit.

**As built today:** When the user presses F12 before any account details have been fetched, the system shall treat it as Enter.

#### Acceptance criteria

1. When the user presses F12 before any account details have been fetched, the system shall treat it as Enter. (rules APPA-BR-150)
2. GIVEN Stage: no account fetched; Key: F12 WHEN the account update processes these inputs THEN Handled as Enter (APPA-C20-AC-03; APPA-BR-150) *Legacy interaction: F12, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Stage: details shown; Key: F12 WHEN the account update processes these inputs THEN F12 accepted (APPA-C20-AC-04; APPA-BR-150) *Legacy interaction: F12, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: APPA-REQ-F-118 (legacy interaction)

**Business need (APPA-C20-N-03):** The system shall treat any action other than submit, exit, save or cancel as a plain submit.

**As built today:** When the user presses any key other than Enter, F3, F5 or F12 on the account update screen, the system shall treat it as Enter.

#### Acceptance criteria

None: it is only about the old screen's handling of unsupported keys, which the modern screen replaces, so it has no acceptance criterion.

### Requirement 4: APPA-REQ-F-119 (legacy interaction)

**Business need (APPA-C20-N-04):** The system shall, after a save has completed or failed, clear the working data and selected account and present an empty screen prompting 'Enter or update id of account to update' unless the user exits.

**As built today:** When the user presses any key other than F3 after a save completed (state 'C') or failed (state 'L' or 'F'), the system shall clear the working data and selected account number and show an empty screen prompting 'Enter or update id of account to update'.

#### Acceptance criteria

None: it is only about the old screen's handling of unsupported keys, which the modern screen replaces, so it has no acceptance criterion.

### Requirement 5: APPA-REQ-F-120 (error handling)

**Business need (APPA-C20-N-05):** The system shall stop the update with code '0001' and message 'UNEXPECTED DATA SCENARIO' if the update reaches a stage it does not recognise.

**As built today:** If the update decision meets a screen state it does not recognise, then the system shall end abnormally with code '0001' and message 'UNEXPECTED DATA SCENARIO'.

#### Acceptance criteria

1. If the update decision meets a screen state it does not recognise, then the system shall end abnormally with code '0001' and message 'UNEXPECTED DATA SCENARIO'. (rules APPA-BR-153)
2. GIVEN Screen state: 'X' (not a defined state) WHEN the account update screen processes these inputs THEN Program abends with code '0001', 'UNEXPECTED DATA SCENARIO'. (APPA-C20-AC-05; APPA-BR-153)
