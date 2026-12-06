# Confirm and save account and customer changes (APPA-C19)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk high

## Introduction

Saves validated account and customer changes together once the staff user confirms them, and tells them clearly whether the save worked. It must never save half an update: either both records change or neither does. It must never overwrite changes someone else made since the details were shown.

**User story:** As a staff user, I want to confirm validated changes with F5 and have them saved to both the account and customer records together, so that the profile is updated consistently and I know whether it worked.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C19-N-01**: The system shall save nothing until the user explicitly confirms validated changes, and shall keep asking with 'Changes validated.Press F5 to save' until they confirm, cancel or leave. (restates APPA-REQ-F-108)
- **APPA-C19-N-02**: The system shall, on confirmation, update the account and the customer together as one change and report 'Changes committed to database' when both are saved. (restates APPA-REQ-F-109, APPA-REQ-F-110)
- **APPA-C19-N-03**: The system shall save nothing when the account cannot be secured for update, reporting 'Could not lock account record for update' and 'Changes unsuccessful. Please try again'. (restates APPA-REQ-F-111)
- **APPA-C19-N-04**: The system shall save nothing when the customer cannot be secured for update, reporting 'Could not lock customer record for update'. (restates APPA-REQ-F-112)
- **APPA-C19-N-05**: The system shall save nothing when someone else has changed the account or customer since it was shown, report 'Record changed by some one else. Please review' and show the current details for editing again. (restates APPA-REQ-F-113)
- **APPA-C19-N-06**: The system shall leave both the account and the customer unchanged if either update fails, reporting 'Update of record failed' and 'Changes unsuccessful. Please try again'. (restates APPA-REQ-F-114, APPA-REQ-F-115)

## Requirements

### Requirement 1: APPA-REQ-F-108 (legacy interaction)

**Business need (APPA-C19-N-01):** The system shall save nothing until the user explicitly confirms validated changes, and shall keep asking with 'Changes validated.Press F5 to save' until they confirm, cancel or leave.

**As built today:** While changes are validated but not confirmed (state 'N'), when the user presses any key other than F5, F3 or F12, the system shall save nothing, keep state 'N' and show the details again with 'Changes validated.Press F5 to save'.

#### Acceptance criteria

None: it is only about the old screen's handling of unsupported keys, which the modern screen replaces, so it has no acceptance criterion.

### Requirement 2: APPA-REQ-F-109 (business rule)

**Business need (APPA-C19-N-02):** The system shall, on confirmation, update the account and the customer together as one change and report 'Changes committed to database' when both are saved.

**As built today:** While changes are validated and await confirmation (state 'N'), when the user presses F5, the system shall lock the account record, then the customer record, check neither was changed by someone else since it was shown, and then rewrite the account record followed by the customer record.

#### Acceptance criteria

1. While changes are validated and await confirmation (state 'N'), when the user presses F5, the system shall lock the account record, then the customer record, check neither was changed by someone else since it was shown, and then rewrite the account record followed by the customer record. (rules APPA-BR-139, APPA-BR-140)
2. GIVEN Update state: 'N'; Key pressed: F5; Account: 00000000042 WHEN the Account Update processes these inputs THEN Account 00000000042 and its customer are both rewritten with the new values (APPA-C19-AC-01; APPA-BR-139) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Screen state: 'N'; Key: F5; Account and customer records: locked and rewritten successfully WHEN the account update screen processes these inputs THEN State 'C'; message 'Changes committed to database'. (APPA-C19-AC-02; APPA-BR-140) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: APPA-REQ-F-110 (business rule)

**Business need (APPA-C19-N-02):** The system shall, on confirmation, update the account and the customer together as one change and report 'Changes committed to database' when both are saved.

**As built today:** When both records are rewritten successfully, the system shall set the state to saved ('C') and show 'Changes committed to database'.

#### Acceptance criteria

1. When both records are rewritten successfully, the system shall set the state to saved ('C') and show 'Changes committed to database'. (rules APPA-BR-141, APPA-BR-140)
2. GIVEN Screen state: 'N'; Key: F5; Account and customer records: locked and rewritten successfully WHEN the account update screen processes these inputs THEN State 'C'; message 'Changes committed to database'. (APPA-C19-AC-02; APPA-BR-140) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Key pressed: F5; Both rewrites: succeed WHEN the Account Update processes these inputs THEN Information line shows 'Changes committed to database' (APPA-C19-AC-03; APPA-BR-141)

### Requirement 4: APPA-REQ-F-111 (error handling)

**Business need (APPA-C19-N-03):** The system shall save nothing when the account cannot be secured for update, reporting 'Could not lock account record for update' and 'Changes unsuccessful. Please try again'.

**As built today:** If the account record cannot be locked for update, then the system shall save nothing, show 'Could not lock account record for update' (unless another message is already pending), set the state to lock error ('L') and show 'Changes unsuccessful. Please try again'.

#### Acceptance criteria

1. If the account record cannot be locked for update, then the system shall save nothing, show 'Could not lock account record for update' (unless another message is already pending), set the state to lock error ('L') and show 'Changes unsuccessful. Please try again'. (rules APPA-BR-142, APPA-BR-143)
2. GIVEN Key pressed: F5; Account record: held by another user WHEN the Account Update processes these inputs THEN Error 'Could not lock account record for update', information 'Changes unsuccessful. Please try again', nothing saved (APPA-C19-AC-04; APPA-BR-142)
3. GIVEN Screen state: 'N'; Key: F5; Account record: held by another user WHEN the account update screen processes these inputs THEN State 'L'; 'Changes unsuccessful. Please try again' and 'Could not lock account record for update'. (APPA-C19-AC-05; APPA-BR-143) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: APPA-REQ-F-112 (error handling)

**Business need (APPA-C19-N-04):** The system shall save nothing when the customer cannot be secured for update, reporting 'Could not lock customer record for update'.

**As built today:** If the account is locked but the customer record cannot be locked for update, then the system shall save nothing and show 'Could not lock customer record for update' (unless another message is already pending), yet set the state to saved ('C') and show 'Changes committed to database'.

#### Acceptance criteria

1. If the account is locked but the customer record cannot be locked for update, then the system shall save nothing and show 'Could not lock customer record for update' (unless another message is already pending), yet set the state to saved ('C') and show 'Changes committed to database'. (rules APPA-BR-144)
2. GIVEN Key pressed: F5; Customer record: held by another user WHEN the Account Update processes these inputs THEN Error 'Could not lock customer record for update' with information 'Changes committed to database'; neither record is changed (APPA-C19-AC-07; APPA-BR-144)

### Requirement 6: APPA-REQ-F-113 (business rule)

**Business need (APPA-C19-N-05):** The system shall save nothing when someone else has changed the account or customer since it was shown, report 'Record changed by some one else. Please review' and show the current details for editing again.

**As built today:** If, on a save requested with F5, the stored account or customer record differs from the values shown to the user, then the system shall save nothing, show 'Record changed by some one else. Please review' and return to showing the details for editing (state 'S').

#### Acceptance criteria

1. If, on a save requested with F5, the stored account or customer record differs from the values shown to the user, then the system shall save nothing, show 'Record changed by some one else. Please review' and return to showing the details for editing (state 'S'). (rules APPA-BR-145, APPA-BR-146)
2. GIVEN Key pressed: F5; Credit limit on file: changed from 5000.00 to 6000.00 by another user WHEN the Account Update processes these inputs THEN 'Record changed by some one else. Please review'; no update (APPA-C19-AC-08; APPA-BR-145)

### Requirement 7: APPA-REQ-F-114 (error handling)

**Business need (APPA-C19-N-06):** The system shall leave both the account and the customer unchanged if either update fails, reporting 'Update of record failed' and 'Changes unsuccessful. Please try again'.

**As built today:** If the rewrite of the account record fails, then the system shall not update the customer record, show 'Update of record failed', set the state to update failed ('F') and show 'Changes unsuccessful. Please try again'.

#### Acceptance criteria

1. If the rewrite of the account record fails, then the system shall not update the customer record, show 'Update of record failed', set the state to update failed ('F') and show 'Changes unsuccessful. Please try again'. (rules APPA-BR-147, APPA-BR-143)
2. GIVEN Screen state: 'N'; Key: F5; Rewrite: fails WHEN the account update screen processes these inputs THEN State 'F'; 'Changes unsuccessful. Please try again' and 'Update of record failed'. (APPA-C19-AC-06; APPA-BR-143) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Key pressed: F5; Account rewrite: fails WHEN the Account Update processes these inputs THEN 'Update of record failed', 'Changes unsuccessful. Please try again', customer not touched (APPA-C19-AC-09; APPA-BR-147)

### Requirement 8: APPA-REQ-F-115 (error handling)

**Business need (APPA-C19-N-06):** The system shall leave both the account and the customer unchanged if either update fails, reporting 'Update of record failed' and 'Changes unsuccessful. Please try again'.

**As built today:** If the account rewrite succeeds but the customer rewrite fails, then the system shall roll back the account update so neither record changes, show 'Update of record failed', set the state to update failed ('F') and show 'Changes unsuccessful. Please try again'.

#### Acceptance criteria

1. If the account rewrite succeeds but the customer rewrite fails, then the system shall roll back the account update so neither record changes, show 'Update of record failed', set the state to update failed ('F') and show 'Changes unsuccessful. Please try again'. (rules APPA-BR-148)
2. GIVEN Account rewrite: succeeds; Customer rewrite: fails WHEN the Account Update processes these inputs THEN Account change rolled back; 'Update of record failed' and 'Changes unsuccessful. Please try again' (APPA-C19-AC-10; APPA-BR-148)

## Screens and components

### Update account (S-ACCOUNT-UPDATE)

Change an account and its customer in one form: fetch, edit, review the changes (every check runs and each failing field shows its own message), then confirm to save. Replaces the Enter / F5 / F12 state cycle with Review, Save and Discard buttons.

Prototype: `ui-reference/index.html#/S-ACCOUNT-UPDATE`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Save these changes? | dialog | Each changed field with its old and new value; nothing can be edited while it is open |  |  | APPA-REQ-F-108 |
| Save changes | button | Locks and rewrites the account and customer together (phones stored as (AAA)BBB-CCCC); both or neither are saved | Changed meanwhile: 'Record changed by some one else. Please review' and the form reloads the current values |  | APPA-REQ-F-109, APPA-REQ-F-113 |
| Save result | message | Success: 'Changes committed to database'. Errors: 'Could not lock account record for update', 'Could not lock customer record for update', 'Update of record failed' with 'Changes unsuccessful. Please try again' |  |  | APPA-REQ-F-110, APPA-REQ-F-111, APPA-REQ-F-112, APPA-REQ-F-114, APPA-REQ-F-115 |

Also in its journeys, with nothing of this capability: Account (S-ACCOUNT-VIEW).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- APPA-BR-138 Wait for confirmation without saving: an unsupported key.
- APPA-BR-146 Account update screen lifecycle (fetch, edit, validate, confirm, save): an exit key.

## Data models

#### CSMSG02Y

File record of COACTUPC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters | string | VARCHAR(4) |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters | string | VARCHAR(8) |  |
| ABEND-REASON |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| ABEND-MSG |  | X(72) | text, 72 characters | string | VARCHAR(72) |  |

#### CVACT01Y

File record of COACTUPC. Source: `app/cpy/CVACT01Y.cpy`.

Record `ACCOUNT-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| ACCT-ACTIVE-STATUS |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| ACCT-CURR-BAL |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CASH-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-OPEN-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-EXPIRAION-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-REISSUE-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-CURR-CYC-CREDIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CURR-CYC-DEBIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-ADDR-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-GROUP-ID |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| FILLER |  | X(178) | text, 178 characters | string | VARCHAR(178) |  |

#### CVACT03Y

File record of COACTUPC. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVCUS01Y

File record of COACTUPC. Source: `app/cpy/CVCUS01Y.cpy`.

Record `CUSTOMER-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| CUST-FIRST-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-MIDDLE-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-LAST-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-ADDR-LINE-1 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-LINE-2 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-LINE-3 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-STATE-CD |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| CUST-ADDR-COUNTRY-CD |  | X(03) | text, 3 characters | string | VARCHAR(3) |  |
| CUST-ADDR-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-PHONE-NUM-1 |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| CUST-PHONE-NUM-2 |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| CUST-SSN |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| CUST-GOVT-ISSUED-ID |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |
| CUST-DOB-YYYY-MM-DD |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-EFT-ACCOUNT-ID |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-PRI-CARD-HOLDER-IND |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| CUST-FICO-CREDIT-SCORE |  | 9(03) | unsigned integer, 3 digits (zoned decimal) | int | INTEGER |  |
| FILLER |  | X(168) | text, 168 characters | string | VARCHAR(168) |  |

- COCOM01Y (working storage of COACTUPC): see data-contracts.md.
- COTTL01Y (working storage of COACTUPC): see data-contracts.md.
- CSDAT01Y (working storage of COACTUPC): see data-contracts.md.
- CSLKPCDY (working storage of COACTUPC): see data-contracts.md.
- CSMSG01Y (working storage of COACTUPC): see data-contracts.md.
- CSSETATY (working storage of COACTUPC): see data-contracts.md.
- CSSTRPFY (working storage of COACTUPC): see data-contracts.md.
- CSUSR01Y (working storage of COACTUPC): see data-contracts.md.
- CSUTLDPY (working storage of COACTUPC): see data-contracts.md.
- CSUTLDWY (working storage of COACTUPC): see data-contracts.md.
- CVCRD01Y (working storage of COACTUPC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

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

### Worked examples

- APPA-BR-138: Screen state = 'N'; Key = Enter → Nothing is saved; the screen asks again 'Changes validated.Press F5 to save'.
- APPA-BR-139: Update state = 'N'; Key pressed = F5; Account = 00000000042 → Account 00000000042 and its customer are both rewritten with the new values
- APPA-BR-140: Screen state = 'N'; Key = F5; Account and customer records = locked and rewritten successfully → State 'C'; message 'Changes committed to database'.
- APPA-BR-141: Key pressed = F5; Both rewrites = succeed → Information line shows 'Changes committed to database'
- APPA-BR-142: Key pressed = F5; Account record = held by another user → Error 'Could not lock account record for update', information 'Changes unsuccessful. Please try again', nothing saved
- APPA-BR-143: Screen state = 'N'; Key = F5; Account record = held by another user → State 'L'; 'Changes unsuccessful. Please try again' and 'Could not lock account record for update'.
- APPA-BR-143: Screen state = 'N'; Key = F5; Rewrite = fails → State 'F'; 'Changes unsuccessful. Please try again' and 'Update of record failed'.
- APPA-BR-144: Key pressed = F5; Customer record = held by another user → Error 'Could not lock customer record for update' with information 'Changes committed to database'; neither record is changed
- APPA-BR-145: Key pressed = F5; Credit limit on file = changed from 5000.00 to 6000.00 by another user → 'Record changed by some one else. Please review'; no update
- APPA-BR-146: Screen state = 'N'; Key = F5; Stored credit limit = changed by another user since fetch → Nothing saved; state 'S'; message 'Record changed by some one else. Please review'.
- APPA-BR-147: Key pressed = F5; Account rewrite = fails → 'Update of record failed', 'Changes unsuccessful. Please try again', customer not touched
- APPA-BR-148: Account rewrite = succeeds; Customer rewrite = fails → Account change rolled back; 'Update of record failed' and 'Changes unsuccessful. Please try again'

## Decision tables

#### Save outcome on F5

| Account record locked | Customer record locked | Records unchanged since shown | Account rewrite succeeds | Customer rewrite succeeds | Records saved, state and message | Rule |
|---|---|---|---|---|---|---|
| No | - | - | - | - | Nothing saved; state 'L'; 'Could not lock account record for update' and 'Changes unsuccessful. Please try again' | APPA-BR-142 |
| Yes | No | - | - | - | Nothing saved; 'Could not lock customer record for update'; yet state 'C' and 'Changes committed to database' | APPA-BR-144 |
| Yes | Yes | No | - | - | Nothing saved; state 'S'; 'Record changed by some one else. Please review' | APPA-BR-145 |
| Yes | Yes | Yes | No | - | Customer not updated; state 'F'; 'Update of record failed' and 'Changes unsuccessful. Please try again' | APPA-BR-147 |
| Yes | Yes | Yes | Yes | No | Account update rolled back, neither record changes; state 'F'; 'Update of record failed' and 'Changes unsuccessful. Please try again' | APPA-BR-148 |
| Yes | Yes | Yes | Yes | Yes | Both records saved; state 'C'; 'Changes committed to database' | APPA-BR-141 |


## Design notes

None.

## Open questions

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

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (10 in all).
