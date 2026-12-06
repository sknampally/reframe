# Save confirmed card changes (CCRM-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Credit Card Record Management · runs as online · risk medium

## Introduction

Saves validated card changes only when staff confirm them and only if nobody else changed the card meanwhile, and tells them whether the save worked. It must never save unconfirmed or invalid changes, never overwrite someone else's change, and must keep the card number, account, CVV and stored expiry day.

**User story:** As a staff member, I want to confirm validated changes with PF5 and have them saved only if nobody else changed the card meanwhile, so that card records are updated safely and I know whether the save worked.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C12-N-01**: The system shall save nothing until validated changes are explicitly confirmed. (restates CCRM-REQ-F-118)
- **CCRM-C12-N-02**: The system shall, when the card cannot be locked for the save, save nothing and show 'Could not lock record for update' with 'Changes unsuccessful. Please try again'. (restates CCRM-REQ-F-119)
- **CCRM-C12-N-03**: The system shall, when the stored card's CVV, name, expiry date or status changed since it was fetched, save nothing, show the stored values and 'Record changed by some one else. Please review'. (restates CCRM-REQ-F-120)
- **CCRM-C12-N-04**: The system shall save the new name, active status and expiry month and year, keeping the card number, account, CVV and stored expiry day, and confirm with 'Changes committed to database'. (restates CCRM-REQ-F-121, CCRM-REQ-F-122, CCRM-REQ-F-123)
- **CCRM-C12-N-05**: The system shall, when the save fails, show 'Update of record failed' with 'Changes unsuccessful. Please try again'. (restates CCRM-REQ-F-124)

## Requirements

### Requirement 1: CCRM-REQ-F-118 (legacy interaction)

**Business need (CCRM-C12-N-01):** The system shall save nothing until validated changes are explicitly confirmed.

**As built today:** While the changes have errors (state 'E'), or are validated (state 'N') and the user presses any key other than PF5, the system shall save nothing and show the details again.

#### Acceptance criteria

None: it is only about the old screen's handling of unsupported keys, which the modern screen replaces, so it has no acceptance criterion.

### Requirement 2: CCRM-REQ-F-119 (error handling)

**Business need (CCRM-C12-N-02):** The system shall, when the card cannot be locked for the save, save nothing and show 'Could not lock record for update' with 'Changes unsuccessful. Please try again'.

**As built today:** If validated changes (state 'N') are confirmed with PF5 and the card record cannot be read and locked for update by card number, then the system shall save nothing, set state 'L' and show 'Could not lock record for update' with 'Changes unsuccessful. Please try again'.

#### Acceptance criteria

1. If validated changes (state 'N') are confirmed with PF5 and the card record cannot be read and locked for update by card number, then the system shall save nothing, set state 'L' and show 'Could not lock record for update' with 'Changes unsuccessful. Please try again'. (rules CCRM-BR-133)
2. GIVEN Screen state: N; Key: PF5; Card record: held by another user WHEN the card update screen processes these inputs THEN 'Could not lock record for update' and 'Changes unsuccessful. Please try again' (CCRM-C12-AC-01; CCRM-BR-133) *Legacy interaction: PF5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: CCRM-REQ-F-120 (legacy interaction)

**Business need (CCRM-C12-N-03):** The system shall, when the stored card's CVV, name, expiry date or status changed since it was fetched, save nothing, show the stored values and 'Record changed by some one else. Please review'.

**As built today:** If validated changes are confirmed with PF5 but the stored card's CVV, name, expiry date or status no longer match the values originally fetched, then the system shall save nothing, refresh the shown values from the file, return to state 'S' and show 'Record changed by some one else. Please review'.

#### Acceptance criteria

1. If validated changes are confirmed with PF5 but the stored card's CVV, name, expiry date or status no longer match the values originally fetched, then the system shall save nothing, refresh the shown values from the file, return to state 'S' and show 'Record changed by some one else. Please review'. (rules CCRM-BR-134)
2. GIVEN Card 4111111111111111 was fetched with status 'Y', the user's changes were validated, and another user has since changed the stored status to 'N' WHEN The user confirms the changes with Save THEN Nothing is saved, the shown values are refreshed from the stored card (status 'N'), the card is shown for editing again (state 'S') and 'Record changed by some one else. Please review' is shown (CCRM-C12-AC-06; CCRM-BR-134)

### Requirement 4: CCRM-REQ-F-121 (business rule)

**Business need (CCRM-C12-N-04):** The system shall save the new name, active status and expiry month and year, keeping the card number, account, CVV and stored expiry day, and confirm with 'Changes committed to database'.

**As built today:** When validated changes are confirmed with PF5 and the stored record is unchanged, the system shall rewrite the card with the new name, active status and expiry date (year-month-day), keeping the card number, account and CVV.

#### Acceptance criteria

1. When validated changes are confirmed with PF5 and the stored record is unchanged, the system shall rewrite the card with the new name, active status and expiry date (year-month-day), keeping the card number, account and CVV. (rules CCRM-BR-135)
2. GIVEN New name: JANE SMITH; New expiry: 2028-12-31; New status: Y WHEN the card update screen processes these inputs THEN The card record holds JANE SMITH, 2028-12-31, Y (CCRM-C12-AC-02; CCRM-BR-135) *Legacy interaction: PF5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: CCRM-REQ-F-122 (business rule)

**Business need (CCRM-C12-N-04):** The system shall save the new name, active status and expiry month and year, keeping the card number, account, CVV and stored expiry day, and confirm with 'Changes committed to database'.

**As built today:** When the card is rewritten, the system shall save the expiry day returned by the screen, which is the stored expiry day.

#### Acceptance criteria

1. When the card is rewritten, the system shall save the expiry day returned by the screen, which is the stored expiry day. (rules CCRM-BR-131)
2. GIVEN Stored expiry date: 2030-06-15; New expiry month: 09; New expiry year: 2031 WHEN the card update screen processes these inputs THEN Card saved with expiry date 2031-09-15 (CCRM-C12-AC-03; CCRM-BR-131)

### Requirement 6: CCRM-REQ-F-123 (formatting)

**Business need (CCRM-C12-N-04):** The system shall save the new name, active status and expiry month and year, keeping the card number, account, CVV and stored expiry day, and confirm with 'Changes committed to database'.

**As built today:** When the card rewrite succeeds, the system shall set state 'C' and show the details with the message 'Changes committed to database'.

#### Acceptance criteria

1. When the card rewrite succeeds, the system shall set state 'C' and show the details with the message 'Changes committed to database'. (rules CCRM-BR-136)
2. GIVEN Rewrite result: normal WHEN the card update screen processes these inputs THEN 'Changes committed to database' (CCRM-C12-AC-04; CCRM-BR-136)

### Requirement 7: CCRM-REQ-F-124 (error handling)

**Business need (CCRM-C12-N-05):** The system shall, when the save fails, show 'Update of record failed' with 'Changes unsuccessful. Please try again'.

**As built today:** If the card rewrite fails, then the system shall set state 'F' and show 'Update of record failed' with 'Changes unsuccessful. Please try again'.

#### Acceptance criteria

1. If the card rewrite fails, then the system shall set state 'F' and show 'Update of record failed' with 'Changes unsuccessful. Please try again'. (rules CCRM-BR-137)
2. GIVEN Rewrite result: error WHEN the card update screen processes these inputs THEN 'Update of record failed' and 'Changes unsuccessful. Please try again' (CCRM-C12-AC-05; CCRM-BR-137)

## Screens and components

### Edit card (S-CARD-EDIT)

Change a card's name, active status and expiry; the card comes from the card list or is found here by account and card number.

Prototype: `ui-reference/index.html#/S-CARD-EDIT`. Replaces the legacy screens CCRDUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Save changes | button | Checks the changes then asks to confirm; saves only if nobody changed the card meanwhile |  |  |  |
| Confirm card changes | dialog | Old and new values; Save / Keep editing |  |  |  |
| Save result | message | 'Changes committed to database', or the failure: could not lock, record changed by someone else, update failed |  |  | CCRM-REQ-F-123, CCRM-REQ-F-124 |

Also in its journeys, with nothing of this capability: Cards (S-CARD-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CCRM-BR-132 Keep state when errors or unconfirmed: an unsupported key.
- CCRM-BR-134 Save confirmed changes and record outcome: an exit key.

## Data models

#### CSMSG02Y

File record of COCRDUPC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters | string | VARCHAR(4) |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters | string | VARCHAR(8) |  |
| ABEND-REASON |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| ABEND-MSG |  | X(72) | text, 72 characters | string | VARCHAR(72) |  |

#### CVACT02Y

File record of COCRDUPC. Source: `app/cpy/CVACT02Y.cpy`.

Record `CARD-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| CARD-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| CARD-CVV-CD |  | 9(03) | unsigned integer, 3 digits (zoned decimal) | int | INTEGER |  |
| CARD-EMBOSSED-NAME |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CARD-EXPIRAION-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CARD-ACTIVE-STATUS |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| FILLER |  | X(59) | text, 59 characters | string | VARCHAR(59) |  |

- COCOM01Y (working storage of COCRDUPC): see data-contracts.md.
- COTTL01Y (working storage of COCRDUPC): see data-contracts.md.
- CSDAT01Y (working storage of COCRDUPC): see data-contracts.md.
- CSMSG01Y (working storage of COCRDUPC): see data-contracts.md.
- CSSTRPFY (working storage of COCRDUPC): see data-contracts.md.
- CSUSR01Y (working storage of COCRDUPC): see data-contracts.md.
- CVCRD01Y (working storage of COCRDUPC): see data-contracts.md.
- CVCUS01Y (working storage of COCRDUPC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CCRM-BR-132 | Keep state when errors or unconfirmed | legacy interaction | WHEN the changes have errors (state 'E'), or are validated (state 'N') and the user presses any key other than PF5, THE card update screen SHALL save nothing and show the details again; PF5 is accepted only in state 'N' and is otherwise treated as Enter. | high | app/cbl/COCRDUPC.cbl:948-1027, app/cbl/COCRDUPC.cbl:641-714, app/cbl/COCRDUPC.cbl:413-424, app/cbl/COCRDUPC.cbl:429-476 |
| CCRM-BR-133 | Save confirmed changes and record outcome | error handling | WHEN validated changes (state 'N') are confirmed with PF5 and the card record cannot be read and locked for update by card number, THE card update screen SHALL save nothing, set state 'L' and show 'Could not lock record for update' with 'Changes unsuccessful. Please try again'. | high | app/cbl/COCRDUPC.cbl:948-1027, app/cbl/COCRDUPC.cbl:641-714, app/cbl/COCRDUPC.cbl:413-424, app/cbl/COCRDUPC.cbl:429-476 |
| CCRM-BR-134 | Save confirmed changes and record outcome | legacy interaction | WHEN validated changes are confirmed with PF5 but the stored card's CVV, name, expiry date or status no longer match the values originally fetched, THE card update screen SHALL save nothing, refresh the shown values from the file, return to state 'S' and show 'Record changed by some one else. Please review'. | high | app/cbl/COCRDUPC.cbl:948-1027, app/cbl/COCRDUPC.cbl:641-714, app/cbl/COCRDUPC.cbl:413-424, app/cbl/COCRDUPC.cbl:429-476 |
| CCRM-BR-135 | Save confirmed changes and record outcome | business rule | WHEN validated changes are confirmed with PF5 and the stored record is unchanged, THE card update screen SHALL rewrite the card with the new name, active status and expiry date (year-month-day), keeping the card number, account and CVV. | high | app/cbl/COCRDUPC.cbl:948-1027, app/cbl/COCRDUPC.cbl:641-714, app/cbl/COCRDUPC.cbl:413-424, app/cbl/COCRDUPC.cbl:429-476 |
| CCRM-BR-131 | Stage entered expiry day verbatim | business rule | THE card update screen SHALL not let the user change the expiry day: it sends the stored day in a protected, hidden field and saves the day the screen returns, which is the stored day. | high | app/cbl/COCRDUPC.cbl:877-947, app/cbl/COCRDUPC.cbl:92-99, app/cbl/COCRDUPC.cbl:197-200, app/cbl/COCRDUPC.cbl:621-635 |
| CCRM-BR-136 | Save confirmed changes and record outcome | formatting | WHEN the card rewrite succeeds, THE card update screen SHALL set state 'C' and show the details with the message 'Changes committed to database'. | high | app/cbl/COCRDUPC.cbl:948-1027, app/cbl/COCRDUPC.cbl:641-714, app/cbl/COCRDUPC.cbl:413-424, app/cbl/COCRDUPC.cbl:429-476 |
| CCRM-BR-137 | Save confirmed changes and record outcome | error handling | WHEN the card rewrite fails, THE card update screen SHALL set state 'F' and show 'Update of record failed' with 'Changes unsuccessful. Please try again'. | high | app/cbl/COCRDUPC.cbl:948-1027, app/cbl/COCRDUPC.cbl:641-714, app/cbl/COCRDUPC.cbl:413-424, app/cbl/COCRDUPC.cbl:429-476 |

### Worked examples

- CCRM-BR-132: Screen state = N; Key = Enter → Details shown again with 'Changes validated.Press F5 to save'; nothing saved
- CCRM-BR-132: Screen state = E; Key = PF5 → PF5 treated as Enter; nothing saved
- CCRM-BR-133: Screen state = N; Key = PF5; Card record = held by another user → 'Could not lock record for update' and 'Changes unsuccessful. Please try again'
- CCRM-BR-134: Status when fetched = Y; Status on file at save = N; Key = PF5 → 'Record changed by some one else. Please review' and the stored values are shown
- CCRM-BR-135: New name = JANE SMITH; New expiry = 2028-12-31; New status = Y → The card record holds JANE SMITH, 2028-12-31, Y
- CCRM-BR-131: Stored expiry date = 2030-06-15; New expiry month = 09; New expiry year = 2031 → Card saved with expiry date 2031-09-15
- CCRM-BR-136: Rewrite result = normal → 'Changes committed to database'
- CCRM-BR-137: Rewrite result = error → 'Update of record failed' and 'Changes unsuccessful. Please try again'

## Decision tables

#### Saving card changes

| Update state | Key pressed | Record read and locked | Stored record matches fetched values | Rewrite succeeds | Save result | Rule |
|---|---|---|---|---|---|---|
| 'E' | Any | - | - | - | Save nothing; show details again | CCRM-BR-132 |
| 'N' | Other than PF5 | - | - | - | Save nothing; show details again | CCRM-BR-132 |
| 'N' | PF5 | No | - | - | Save nothing; state 'L'; 'Could not lock record for update' with 'Changes unsuccessful. Please try again' | CCRM-BR-133 |
| 'N' | PF5 | Yes | No | - | Save nothing; refresh values from file; state 'S'; 'Record changed by some one else. Please review' | CCRM-BR-134 |
| 'N' | PF5 | Yes | Yes | - | Rewrite card with new name, active status and expiry date, keeping card number, account and CVV | CCRM-BR-135 |
| 'N' | PF5 | Yes | Yes | Yes | State 'C'; 'Changes committed to database' | CCRM-BR-136 |
| 'N' | PF5 | Yes | Yes | No | State 'F'; 'Update of record failed' with 'Changes unsuccessful. Please try again' | CCRM-BR-137 |


## Design notes

None.

## Open questions

- SME-111: On the card update screen, the 'could not lock record' and 'update failed' messages exist in two versions, one plain and one that includes the internal file name. Which exact wording should the new system show? (Business analyst) On CCRM-BR-136.
- SME-112: After a card update is saved, should the user see the saved card details again, or should a new search start? (Product owner) On CCRM-BR-136.
- SME-113: Should users be able to edit the card's expiry day on the card update screen, and if so, how should it be validated? Today the day entered is written to the card without any check, but the screen always shows the stored day again and treats it as not editable. (Card operations business owner) On CCRM-BR-136, CCRM-BR-132.
- SME-114: When a card is updated, should its existing CVV (verification value) be kept unchanged? Today the update writes a new value that the user does not enter, which appears to be empty. If a new value is intended, where should it come from? (Card operations business owner) On CCRM-BR-136.
- SME-115: On the card update screen, when the update reaches a state the program does not recognise, it ends with code '0001' and the message 'UNEXPECTED DATA SCENARIO'. Should this be a stated requirement, and how should the user see it in the new system? (Business analyst) On CCRM-BR-132.
- SME-116: A failed card update is recorded with two different codes, 'L' and 'F'. Is there any business difference between them? (Business analyst) On CCRM-BR-132.
- SME-117: When checking for card changes, the update screen ignores upper and lower case, so changing only the case of the name on the card counts as no change. Should the new system keep this? (Card operations business owner) On CCRM-BR-132.
- SME-119: Is the card update flow (fetch, edit, validate, confirm with PF5, save, and the check that no one else changed the record in the meantime) correctly described by its rule, and is it top priority (P0)? (Mainframe application SME) On CCRM-BR-137.
- DEF-059: Is this intended? In 9200 the lock-failure message and outcome are set only when no message is already pending. If the user changed the fields back to the fetched values while in state 'N' and pressed PF5 ('No change detected...' is pending) and the lock then fails, the outcome falls to the default and is reported as 'Changes committed to database'. The 'C' branch of 2000-DECIDE-ACTION is also dead code. (Subject-matter expert) On CCRM-BR-136, CCRM-BR-132, CCRM-BR-133, CCRM-BR-137.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (6 in all).
