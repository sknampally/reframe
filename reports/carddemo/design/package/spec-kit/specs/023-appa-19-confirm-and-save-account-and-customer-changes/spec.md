# Feature specification: Confirm and save account and customer changes

**Feature:** APPA-C19 · Account Profile and Payment Administration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (APPA-C19)

As a staff user, I want to confirm validated changes with F5 and have them saved to both the account and customer records together, so that the profile is updated consistently and I know whether it worked.

Saves validated account and customer changes together once the staff user confirms them, and tells them clearly whether the save worked. It must never save half an update: either both records change or neither does. It must never overwrite changes someone else made since the details were shown.

**Acceptance scenarios:**

1. **Given** Update state: 'N'; Key pressed: F5; Account: 00000000042, **when** the Account Update processes these inputs, **then** Account 00000000042 and its customer are both rewritten with the new values (APPA-C19-AC-01)
2. **Given** Screen state: 'N'; Key: F5; Account and customer records: locked and rewritten successfully, **when** the account update screen processes these inputs, **then** State 'C'; message 'Changes committed to database'. (APPA-C19-AC-02)
3. **Given** Key pressed: F5; Both rewrites: succeed, **when** the Account Update processes these inputs, **then** Information line shows 'Changes committed to database' (APPA-C19-AC-03)
4. **Given** Key pressed: F5; Account record: held by another user, **when** the Account Update processes these inputs, **then** Error 'Could not lock account record for update', information 'Changes unsuccessful. Please try again', nothing saved (APPA-C19-AC-04)
5. **Given** Screen state: 'N'; Key: F5; Account record: held by another user, **when** the account update screen processes these inputs, **then** State 'L'; 'Changes unsuccessful. Please try again' and 'Could not lock account record for update'. (APPA-C19-AC-05)
6. **Given** Screen state: 'N'; Key: F5; Rewrite: fails, **when** the account update screen processes these inputs, **then** State 'F'; 'Changes unsuccessful. Please try again' and 'Update of record failed'. (APPA-C19-AC-06)
7. **Given** Key pressed: F5; Customer record: held by another user, **when** the Account Update processes these inputs, **then** Error 'Could not lock customer record for update' with information 'Changes committed to database'; neither record is changed (APPA-C19-AC-07)
8. **Given** Key pressed: F5; Credit limit on file: changed from 5000.00 to 6000.00 by another user, **when** the Account Update processes these inputs, **then** 'Record changed by some one else. Please review'; no update (APPA-C19-AC-08)
9. **Given** Key pressed: F5; Account rewrite: fails, **when** the Account Update processes these inputs, **then** 'Update of record failed', 'Changes unsuccessful. Please try again', customer not touched (APPA-C19-AC-09)
10. **Given** Account rewrite: succeeds; Customer rewrite: fails, **when** the Account Update processes these inputs, **then** Account change rolled back; 'Update of record failed' and 'Changes unsuccessful. Please try again' (APPA-C19-AC-10)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C19-N-01**: The system shall save nothing until the user explicitly confirms validated changes, and shall keep asking with 'Changes validated.Press F5 to save' until they confirm, cancel or leave. (restates APPA-REQ-F-108)
- **APPA-C19-N-02**: The system shall, on confirmation, update the account and the customer together as one change and report 'Changes committed to database' when both are saved. (restates APPA-REQ-F-109, APPA-REQ-F-110)
- **APPA-C19-N-03**: The system shall save nothing when the account cannot be secured for update, reporting 'Could not lock account record for update' and 'Changes unsuccessful. Please try again'. (restates APPA-REQ-F-111)
- **APPA-C19-N-04**: The system shall save nothing when the customer cannot be secured for update, reporting 'Could not lock customer record for update'. (restates APPA-REQ-F-112)
- **APPA-C19-N-05**: The system shall save nothing when someone else has changed the account or customer since it was shown, report 'Record changed by some one else. Please review' and show the current details for editing again. (restates APPA-REQ-F-113)
- **APPA-C19-N-06**: The system shall leave both the account and the customer unchanged if either update fails, reporting 'Update of record failed' and 'Changes unsuccessful. Please try again'. (restates APPA-REQ-F-114, APPA-REQ-F-115)

## Requirements

### Functional requirements

- **APPA-REQ-F-108** (legacy interaction): The system shall save nothing until the user explicitly confirms validated changes, and shall keep asking with 'Changes validated.Press F5 to save' until they confirm, cancel or leave. *As built today:* While changes are validated but not confirmed (state 'N'), when the user presses any key other than F5, F3 or F12, the system shall save nothing, keep state 'N' and show the details again with 'Changes validated.Press F5 to save'. Rules: APPA-BR-138.
- **APPA-REQ-F-109** (business rule): The system shall, on confirmation, update the account and the customer together as one change and report 'Changes committed to database' when both are saved. *As built today:* While changes are validated and await confirmation (state 'N'), when the user presses F5, the system shall lock the account record, then the customer record, check neither was changed by someone else since it was shown, and then rewrite the account record followed by the customer record. Rules: APPA-BR-139, APPA-BR-140.
- **APPA-REQ-F-110** (business rule): The system shall, on confirmation, update the account and the customer together as one change and report 'Changes committed to database' when both are saved. *As built today:* When both records are rewritten successfully, the system shall set the state to saved ('C') and show 'Changes committed to database'. Rules: APPA-BR-141, APPA-BR-140.
- **APPA-REQ-F-111** (error handling): The system shall save nothing when the account cannot be secured for update, reporting 'Could not lock account record for update' and 'Changes unsuccessful. Please try again'. *As built today:* If the account record cannot be locked for update, then the system shall save nothing, show 'Could not lock account record for update' (unless another message is already pending), set the state to lock error ('L') and show 'Changes unsuccessful. Please try again'. Rules: APPA-BR-142, APPA-BR-143.
- **APPA-REQ-F-112** (error handling): The system shall save nothing when the customer cannot be secured for update, reporting 'Could not lock customer record for update'. *As built today:* If the account is locked but the customer record cannot be locked for update, then the system shall save nothing and show 'Could not lock customer record for update' (unless another message is already pending), yet set the state to saved ('C') and show 'Changes committed to database'. Rules: APPA-BR-144.
- **APPA-REQ-F-113** (business rule): The system shall save nothing when someone else has changed the account or customer since it was shown, report 'Record changed by some one else. Please review' and show the current details for editing again. *As built today:* If, on a save requested with F5, the stored account or customer record differs from the values shown to the user, then the system shall save nothing, show 'Record changed by some one else. Please review' and return to showing the details for editing (state 'S'). Rules: APPA-BR-145, APPA-BR-146.
- **APPA-REQ-F-114** (error handling): The system shall leave both the account and the customer unchanged if either update fails, reporting 'Update of record failed' and 'Changes unsuccessful. Please try again'. *As built today:* If the rewrite of the account record fails, then the system shall not update the customer record, show 'Update of record failed', set the state to update failed ('F') and show 'Changes unsuccessful. Please try again'. Rules: APPA-BR-147, APPA-BR-143.
- **APPA-REQ-F-115** (error handling): The system shall leave both the account and the customer unchanged if either update fails, reporting 'Update of record failed' and 'Changes unsuccessful. Please try again'. *As built today:* If the account rewrite succeeds but the customer rewrite fails, then the system shall roll back the account update so neither record changes, show 'Update of record failed', set the state to update failed ('F') and show 'Changes unsuccessful. Please try again'. Rules: APPA-BR-148.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-138 | Wait for confirmation without saving | legacy interaction | WHEN changes are validated but not confirmed (state 'N') and the user presses any key other than F5, F3 or F12, THE account update screen SHALL save nothing, keep state 'N' and show the details again with 'Changes validated.Press F5 to save'. | high | app/cbl/COACTUPC.cbl:654-668, app/cbl/COACTUPC.cbl:897-910, app/cbl/COACTUPC.cbl:975-1016, app/cbl/COACTUPC.cbl:1429-1475 |
| APPA-BR-139 | Save confirmed changes and record outcome | business rule | WHEN changes have been validated and await confirmation (state 'N') and the user presses F5, THE Account Update SHALL lock the account record, then the customer record, check neither was changed by someone else since it was shown, and then rewrite the account record followed by the customer record. | high | app/cbl/COACTUPC.cbl:2602-2615, app/cbl/COACTUPC.cbl:2955-2978, app/cbl/COACTUPC.cbl:3888-3953, app/cbl/COACTUPC.cbl:4061-4103 |
| APPA-BR-140 | Account update screen lifecycle (fetch, edit, validate, confirm, save) | business rule | WHEN changes are validated (state 'N') and the user presses F5, THE account update screen SHALL try to save them and, unless a failure below occurs, mark the update done (state 'C') and show 'Changes committed to database'. | high | app/cbl/COACTUPC.cbl:654-668, app/cbl/COACTUPC.cbl:897-910, app/cbl/COACTUPC.cbl:975-1016, app/cbl/COACTUPC.cbl:1429-1475 |
| APPA-BR-141 | Confirm successful account update | formatting | WHEN both records are rewritten successfully, THE Account Update SHALL set the state to saved ('C') and show 'Changes committed to database'. | high | app/cbl/COACTUPC.cbl:2602-2615, app/cbl/COACTUPC.cbl:2955-2978, app/cbl/COACTUPC.cbl:3888-3953, app/cbl/COACTUPC.cbl:4061-4103 |
| APPA-BR-142 | Lock account record for update | error handling | WHEN the account record cannot be locked for update, THE Account Update SHALL save nothing, show 'Could not lock account record for update' (unless another message is already pending), set the state to lock error ('L') and show 'Changes unsuccessful. Please try again'. | high | app/cbl/COACTUPC.cbl:2602-2615, app/cbl/COACTUPC.cbl:2955-2978, app/cbl/COACTUPC.cbl:3888-3953, app/cbl/COACTUPC.cbl:4061-4103 |
| APPA-BR-143 | Account update screen lifecycle (fetch, edit, validate, confirm, save) | error handling | WHEN a save requested with F5 cannot lock the account record (state 'L') or the rewrite fails (state 'F'), THE account update screen SHALL show 'Changes unsuccessful. Please try again' with the error ('Could not lock account record for update' or 'Update of record failed'). | high | app/cbl/COACTUPC.cbl:654-668, app/cbl/COACTUPC.cbl:897-910, app/cbl/COACTUPC.cbl:975-1016, app/cbl/COACTUPC.cbl:1429-1475 |
| APPA-BR-144 | Lock customer record for update | error handling | WHEN the account is locked but the customer record cannot be locked for update, THE Account Update SHALL save nothing and show 'Could not lock customer record for update' (unless another message is already pending), yet it sets the state to saved ('C') and shows 'Changes committed to database'. | high | app/cbl/COACTUPC.cbl:2602-2615, app/cbl/COACTUPC.cbl:2955-2978, app/cbl/COACTUPC.cbl:3888-3953, app/cbl/COACTUPC.cbl:4061-4103 |
| APPA-BR-145 | Save confirmed changes and record outcome | business rule | WHEN either record differs from the values shown to the user, THE Account Update SHALL save nothing, show 'Record changed by some one else. Please review' and return to showing the details (state 'S'). | high | app/cbl/COACTUPC.cbl:2602-2615, app/cbl/COACTUPC.cbl:2955-2978, app/cbl/COACTUPC.cbl:3888-3953, app/cbl/COACTUPC.cbl:4061-4103 |
| APPA-BR-146 | Account update screen lifecycle (fetch, edit, validate, confirm, save) | legacy interaction | WHEN a save requested with F5 finds the stored account or customer changed by someone else since it was fetched, THE account update screen SHALL not save and return to showing details for editing (state 'S') with 'Record changed by some one else. Please review'. | high | app/cbl/COACTUPC.cbl:654-668, app/cbl/COACTUPC.cbl:897-910, app/cbl/COACTUPC.cbl:975-1016, app/cbl/COACTUPC.cbl:1429-1475 |
| APPA-BR-147 | Write updated account record | error handling | WHEN the rewrite of the account record fails, THE Account Update SHALL not update the customer record, show 'Update of record failed', set the state to update failed ('F') and show 'Changes unsuccessful. Please try again'. | high | app/cbl/COACTUPC.cbl:2602-2615, app/cbl/COACTUPC.cbl:2955-2978, app/cbl/COACTUPC.cbl:3888-3953, app/cbl/COACTUPC.cbl:4061-4103 |
| APPA-BR-148 | Write updated customer record | error handling | WHEN the account rewrite succeeds but the customer rewrite fails, THE Account Update SHALL roll back the account update so neither record changes, show 'Update of record failed', set the state to update failed ('F') and show 'Changes unsuccessful. Please try again'. | high | app/cbl/COACTUPC.cbl:2602-2615, app/cbl/COACTUPC.cbl:2955-2978, app/cbl/COACTUPC.cbl:3888-3953, app/cbl/COACTUPC.cbl:4061-4103 |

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

- SME-062: When the account update screen cannot find the customer record for an account, should it stop retrieving details and block the operator from editing that account? (Business analyst, account servicing) On APPA-BR-148, APPA-BR-141.
- SME-063: When an account update is saved, the account record is written first and then the customer record. If the customer write fails, must the account change be undone too, so that both are saved together or neither is? (Solution architect) On APPA-BR-148, APPA-BR-141.
- SME-064: Which state and ZIP-code prefix combinations are valid (for example 'CA90', 'NY10'), what is the full list, and who maintains it? (Data governance) On APPA-BR-148, APPA-BR-141.
- SME-065: Which telephone area codes are valid (the list runs from '201' to '989'), what is the full list, and how is it kept up to date? (Data governance) On APPA-BR-148, APPA-BR-141.
- SME-066: When the date-checking service reports a problem with a date, the legacy system still marks the date as valid, so later checks such as 'date of birth cannot be in the future' still run. Should a date the service rejects be treated as invalid, or is accepting it intended? (Business analyst, account servicing) On APPA-BR-148, APPA-BR-141.
- SME-067: Should operators be able to change an account's customer identifier on the account update screen? The legacy screen collects it and checks it for changes, but a note in the source says it is not editable. (Product owner, account administration) On APPA-BR-148, APPA-BR-141.
- SME-068: On the account update screen, the error message says the account number must be an 11-digit non-zero number, but only blank, non-numeric and zero values are rejected. Should exactly 11 digits be required? (Business analyst, account servicing) On APPA-BR-148, APPA-BR-141.
- SME-072: Do the stages of an account update as described (find the account, edit, validate, confirm, save) and the moves between them match how account updates should work? (Business analyst) On APPA-BR-146.
- DEF-056: Is this intended? When F5 save cannot lock the customer record (or any save error arrives while another message is already set), the save outcome matches none of the lock, update-failed or changed-by-someone cases and falls to 'otherwise', so the screen is marked 'C' and shows 'Changes committed to database' although nothing was rewritten. Separately, the decision's branch for state 'C' is unreachable because the main program resets 'C' first. (Subject-matter expert) On APPA-BR-138, APPA-BR-146.
- DEF-057: Is this intended? A customer-record lock failure sets 'Could not lock customer record for update', but the outcome check only tests the account-lock, update-failed and changed-record messages, so it falls to 'otherwise' and marks the save as done, showing 'Changes committed to database' although nothing was saved. The same happens for an account-lock failure when another message was already pending. (Subject-matter expert) On APPA-BR-142, APPA-BR-144, APPA-BR-147, APPA-BR-148, APPA-BR-141.

### Decision table gaps

None.
