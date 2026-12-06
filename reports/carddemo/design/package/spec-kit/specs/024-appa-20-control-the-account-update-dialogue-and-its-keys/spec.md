# Feature specification: Control the account update dialogue and its keys

**Feature:** APPA-C20 · Account Profile and Payment Administration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (APPA-C20)

As a staff user, I want the account update screen to accept only the keys that make sense at each stage and to restart cleanly after a save, so that I cannot save by accident and can move on to the next account.

Controls which actions are available at each stage of updating an account, so that a save can happen only after validated changes are explicitly confirmed. After a save succeeds or fails, the screen starts again empty, ready for the next account. It must never save by accident, and must stop safely if the update reaches a stage it does not recognise.

**Acceptance scenarios:**

1. **Given** Stage: 'S' (details shown); Key: F5, **when** the account update processes these inputs, **then** Handled as Enter; nothing is saved (APPA-C20-AC-01)
2. **Given** Stage: 'N' (validated, awaiting confirmation); Key: F5, **when** the account update processes these inputs, **then** The changes are saved (APPA-C20-AC-02)
3. **Given** Stage: no account fetched; Key: F12, **when** the account update processes these inputs, **then** Handled as Enter (APPA-C20-AC-03)
4. **Given** Stage: details shown; Key: F12, **when** the account update processes these inputs, **then** F12 accepted (APPA-C20-AC-04)
5. **Given** Screen state: 'X' (not a defined state), **when** the account update screen processes these inputs, **then** Program abends with code '0001', 'UNEXPECTED DATA SCENARIO'. (APPA-C20-AC-05)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C20-N-01**: The system shall offer saving only when changes have been validated and await confirmation, and otherwise treat a save request as a plain submit that saves nothing. (restates APPA-REQ-F-116)
- **APPA-C20-N-02**: The system shall offer cancelling changes only once account details have been fetched, and otherwise treat it as a plain submit. (restates APPA-REQ-F-117)
- **APPA-C20-N-03**: The system shall treat any action other than submit, exit, save or cancel as a plain submit. (restates APPA-REQ-F-118)
- **APPA-C20-N-04**: The system shall, after a save has completed or failed, clear the working data and selected account and present an empty screen prompting 'Enter or update id of account to update' unless the user exits. (restates APPA-REQ-F-119)
- **APPA-C20-N-05**: The system shall stop the update with code '0001' and message 'UNEXPECTED DATA SCENARIO' if the update reaches a stage it does not recognise. (restates APPA-REQ-F-120)

## Requirements

### Functional requirements

- **APPA-REQ-F-116** (business rule): The system shall offer saving only when changes have been validated and await confirmation, and otherwise treat a save request as a plain submit that saves nothing. *As built today:* When the user presses F5 and the changes are not in the validated-and-awaiting-confirmation stage ('N'), the system shall treat F5 as Enter and not save. Rules: APPA-BR-149.
- **APPA-REQ-F-117** (business rule): The system shall offer cancelling changes only once account details have been fetched, and otherwise treat it as a plain submit. *As built today:* When the user presses F12 before any account details have been fetched, the system shall treat it as Enter. Rules: APPA-BR-150.
- **APPA-REQ-F-118** (legacy interaction): The system shall treat any action other than submit, exit, save or cancel as a plain submit. *As built today:* When the user presses any key other than Enter, F3, F5 or F12 on the account update screen, the system shall treat it as Enter. Rules: APPA-BR-151.
- **APPA-REQ-F-119** (legacy interaction): The system shall, after a save has completed or failed, clear the working data and selected account and present an empty screen prompting 'Enter or update id of account to update' unless the user exits. *As built today:* When the user presses any key other than F3 after a save completed (state 'C') or failed (state 'L' or 'F'), the system shall clear the working data and selected account number and show an empty screen prompting 'Enter or update id of account to update'. Rules: APPA-BR-152.
- **APPA-REQ-F-120** (error handling): The system shall stop the update with code '0001' and message 'UNEXPECTED DATA SCENARIO' if the update reaches a stage it does not recognise. *As built today:* If the update decision meets a screen state it does not recognise, then the system shall end abnormally with code '0001' and message 'UNEXPECTED DATA SCENARIO'. Rules: APPA-BR-153.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-149 | Restrict allowed keys by update state | business rule | WHEN the user presses F5 and the changes have not yet been validated and awaiting confirmation (stage 'N'), THE account update SHALL treat F5 as Enter and not save; only in stage 'N' does F5 save the changes. | high | app/cbl/COACTUPC.cbl:904-916, app/cbl/COACTUPC.cbl:656-664, app/cbl/COACTUPC.cbl:2602-2605 |
| APPA-BR-150 | Restrict allowed keys by update state | business rule | WHEN the user presses F12 before any account details have been fetched, THE account update SHALL treat it as Enter; after details are fetched F12 is accepted. | high | app/cbl/COACTUPC.cbl:904-916, app/cbl/COACTUPC.cbl:656-664, app/cbl/COACTUPC.cbl:2602-2605 |
| APPA-BR-151 | Restrict allowed keys by update state | legacy interaction | WHEN the user presses any key other than Enter, F3, F5 or F12, THE account update SHALL treat it as Enter; Enter and F3 are always accepted. | high | app/cbl/COACTUPC.cbl:904-916, app/cbl/COACTUPC.cbl:656-664, app/cbl/COACTUPC.cbl:2602-2605 |
| APPA-BR-152 | Restart dialogue after completed or failed save | legacy interaction | WHEN the user presses any key other than F3 after a save completed (state 'C') or failed (state 'L' or 'F'), THE account update screen SHALL clear the working data and selected account number, and show an empty screen prompting 'Enter or update id of account to update'. | high | app/cbl/COACTUPC.cbl:654-668, app/cbl/COACTUPC.cbl:897-910, app/cbl/COACTUPC.cbl:975-1016, app/cbl/COACTUPC.cbl:1429-1475 |
| APPA-BR-153 | Return to details after save or abend | error handling | WHEN the update decision meets a screen state it does not recognise, THE account update screen SHALL end abnormally with code '0001' and message 'UNEXPECTED DATA SCENARIO'. | high | app/cbl/COACTUPC.cbl:654-668, app/cbl/COACTUPC.cbl:897-910, app/cbl/COACTUPC.cbl:975-1016, app/cbl/COACTUPC.cbl:1429-1475 |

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

- SME-072: Do the stages of an account update as described (find the account, edit, validate, confirm, save) and the moves between them match how account updates should work? (Business analyst) On APPA-BR-152.
- DEF-056: Is this intended? When F5 save cannot lock the customer record (or any save error arrives while another message is already set), the save outcome matches none of the lock, update-failed or changed-by-someone cases and falls to 'otherwise', so the screen is marked 'C' and shows 'Changes committed to database' although nothing was rewritten. Separately, the decision's branch for state 'C' is unreachable because the main program resets 'C' first. (Subject-matter expert) On APPA-BR-153, APPA-BR-152.

### Decision table gaps

- Account update key handling by state: No rule says where F3 takes the user from the account update screen, or what happens to unsaved changes.
