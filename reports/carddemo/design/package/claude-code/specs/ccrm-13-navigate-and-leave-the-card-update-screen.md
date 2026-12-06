# Navigate and leave the card update screen (CCRM-C13)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Credit Card Record Management · runs as online · risk medium

## Introduction

Lets staff updating a card move predictably between the card list, the card edit screen and the main menu. Only the actions that make sense at each step are offered, and leaving always returns the user to the screen they came from, or the main menu when there is none. It must never save changes the user has not confirmed, and must never leave old account, card or update details on screen after a save has finished or failed.

**User story:** As a staff member, I want the card update screen to accept only the keys that make sense at each step and to take me back where I came from, so that I can move between card screens and the main menu predictably.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C13-N-01**: The system shall offer on the card edit screen only the actions that fit its current step: confirming a save only while validated changes await confirmation, and cancelling only once card details have been shown; anything else simply re-checks and shows the details again without saving. (restates CCRM-REQ-F-125)
- **CCRM-C13-N-02**: The system shall let the user leave the card edit screen at any time, keeping work already saved, and return them to the screen they came from, or to the main menu when they did not come from another screen. (restates CCRM-REQ-F-126)
- **CCRM-C13-N-03**: The system shall, once a card save has completed or failed, take a user who came from the card list back to that screen on their next action, just as leaving does. (restates CCRM-REQ-F-127)
- **CCRM-C13-N-04**: The system shall, once a card save has completed or failed for a user who did not come from the card list, clear the account, card and changes on their next action and ask for a fresh account and card number. (restates CCRM-REQ-F-128)
- **CCRM-C13-N-05**: The system shall return a user to the card list without carrying the edited account and card numbers back as a selection. (restates CCRM-REQ-F-129)

## Requirements

### Requirement 1: CCRM-REQ-F-125 (legacy interaction)

**Business need (CCRM-C13-N-01):** The system shall offer on the card edit screen only the actions that fit its current step: confirming a save only while validated changes await confirmation, and cancelling only once card details have been shown; anything else simply re-checks and shows the details again without saving.

**As built today:** When the user presses a key other than Enter, F3, F5 while validated changes await confirmation, or F12 once card details have been fetched, the system shall treat the key as Enter.

#### Acceptance criteria

None: it is only about the old screen's handling of unsupported keys, which the modern screen replaces, so it has no acceptance criterion.

### Requirement 2: CCRM-REQ-F-126 (legacy interaction)

**Business need (CCRM-C13-N-02):** The system shall let the user leave the card edit screen at any time, keeping work already saved, and return them to the screen they came from, or to the main menu when they did not come from another screen.

**As built today:** When the user presses F3, the system shall commit the work and transfer to the calling program and transaction, or to the main menu (COMEN01C, transaction CM00) when there is no caller.

#### Acceptance criteria

1. When the user presses F3, the system shall commit the work and transfer to the calling program and transaction, or to the main menu (COMEN01C, transaction CM00) when there is no caller. (rules CCRM-BR-139)
2. GIVEN A staff member opened the Edit card screen from the Cards screen WHEN They use the Back/Exit control THEN The work is committed and they are returned to the Cards screen (CCRM-C13-AC-03; CCRM-BR-139)
3. GIVEN A staff member opened the Edit card screen directly, with no calling screen WHEN They use the Back/Exit control THEN The work is committed and they are taken to the main menu (COMEN01C, transaction CM00) (CCRM-C13-AC-04; CCRM-BR-139)

### Requirement 3: CCRM-REQ-F-127 (business rule)

**Business need (CCRM-C13-N-03):** The system shall, once a card save has completed or failed, take a user who came from the card list back to that screen on their next action, just as leaving does.

**As built today:** When the user interacts again after a save that completed ('C') or failed ('L' or 'F') and the user came from the card list, the system shall return to the calling program (or the main menu if none), as it does for F3.

#### Acceptance criteria

1. When the user interacts again after a save that completed ('C') or failed ('L' or 'F') and the user came from the card list, the system shall return to the calling program (or the main menu if none), as it does for F3. (rules CCRM-BR-140, CCRM-BR-141)
2. GIVEN update state: 'C' (committed); previous screen: card list (COCRDLI); key: Enter WHEN the card update processes these inputs THEN Control returns to the card list. (CCRM-C13-AC-01; CCRM-BR-141) *Legacy interaction: F3. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: CCRM-REQ-F-128 (legacy interaction)

**Business need (CCRM-C13-N-04):** The system shall, once a card save has completed or failed for a user who did not come from the card list, clear the account, card and changes on their next action and ask for a fresh account and card number.

**As built today:** When the user interacts again after a save that completed ('C') or failed ('L' or 'F') and the user did not come from the card list, the system shall clear the account, card and update state and ask for a fresh account and card number.

#### Acceptance criteria

1. When the user interacts again after a save that completed ('C') or failed ('L' or 'F') and the user did not come from the card list, the system shall clear the account, card and update state and ask for a fresh account and card number. (rules CCRM-BR-140)
2. GIVEN A staff member who did not come from the Cards screen has just saved a card and the save completed (state 'C') WHEN They interact with the Edit card screen again THEN The account, card and update state are cleared and the screen asks for a fresh account and card number (CCRM-C13-AC-05; CCRM-BR-140)
3. GIVEN A staff member who did not come from the Cards screen has a card save that failed (state 'L' or 'F') WHEN They interact with the Edit card screen again THEN The account, card and update state are cleared and the screen asks for a fresh account and card number (CCRM-C13-AC-06; CCRM-BR-140)

### Requirement 5: CCRM-REQ-F-129 (design note)

**Business need (CCRM-C13-N-05):** The system shall return a user to the card list without carrying the edited account and card numbers back as a selection.

**As built today:** When the card update exits and the previous screen was the card list, the system shall clear the account and card numbers passed back to zero.

#### Acceptance criteria

1. When the card update exits and the previous screen was the card list, the system shall clear the account and card numbers passed back to zero. (rules CCRM-BR-142)
2. GIVEN previous screen: card list (COCRDLI); account / card: 00000000011 / 4111111111111111; key: F3 WHEN the card update processes these inputs THEN The card list receives account 0 and card 0. (CCRM-C13-AC-02; CCRM-BR-142) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

## Screens and components

### Edit card (S-CARD-EDIT)

Change a card's name, active status and expiry; the card comes from the card list or is found here by account and card number.

Prototype: `ui-reference/index.html#/S-CARD-EDIT`. Replaces the legacy screens CCRDUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Save changes | button | Checks the changes then asks to confirm; saves only if nobody changed the card meanwhile |  |  | CCRM-REQ-F-125 |
| Cancel changes | button |  |  |  |  |
| Back to cards | link |  |  | S-CARD-LIST | CCRM-REQ-F-126, CCRM-REQ-F-129 |

Also in its journeys, with nothing of this capability: Cards (S-CARD-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CCRM-BR-138 Accept only keys allowed in current state: an unsupported key.
- CCRM-BR-132 Keep state when errors or unconfirmed: an unsupported key.
- CCRM-BR-139 Allowed function keys and exit routing: an exit key, session plumbing.
- CCRM-BR-140 Restart after completed or failed update: session plumbing.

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
| CCRM-BR-138 | Accept only keys allowed in current state | legacy interaction | WHEN the user presses a key other than Enter, F3, F5 while validated changes await confirmation, or F12 once card details have been fetched, THE card update SHALL treat the key as Enter. | high | app/cbl/COCRDUPC.cbl:413-424, app/cbl/COCRDUPC.cbl:435-476, app/cbl/COCRDUPC.cbl:236-238, app/cbl/COCRDUPC.cbl:232 |
| CCRM-BR-132 | Keep state when errors or unconfirmed | legacy interaction | WHEN the changes have errors (state 'E'), or are validated (state 'N') and the user presses any key other than PF5, THE card update screen SHALL save nothing and show the details again; PF5 is accepted only in state 'N' and is otherwise treated as Enter. | high | app/cbl/COCRDUPC.cbl:948-1027, app/cbl/COCRDUPC.cbl:641-714, app/cbl/COCRDUPC.cbl:413-424, app/cbl/COCRDUPC.cbl:429-476 |
| CCRM-BR-139 | Allowed function keys and exit routing | legacy interaction | WHEN the user presses F3, THE card update SHALL commit the work and transfer to the calling program and transaction, or to the main menu (COMEN01C, transaction CM00) when there is no caller. | high | app/cbl/COCRDUPC.cbl:413-424, app/cbl/COCRDUPC.cbl:435-476, app/cbl/COCRDUPC.cbl:236-238, app/cbl/COCRDUPC.cbl:232 |
| CCRM-BR-140 | Restart after completed or failed update | legacy interaction | WHEN the user interacts again after a save that completed ('C') or failed ('L' or 'F'), THE card update screen SHALL return to the calling program (or the main menu if none) if the user came from the card list, and otherwise clear the account, card and update state and ask for a fresh account and card number. | high | app/cbl/COCRDUPC.cbl:948-1027, app/cbl/COCRDUPC.cbl:641-714, app/cbl/COCRDUPC.cbl:413-424, app/cbl/COCRDUPC.cbl:429-476 |
| CCRM-BR-141 | Allowed function keys and exit routing | business rule | WHEN an update has completed or failed and the user came from the card list, THE card update SHALL return to the card list on the next key press, as it does for F3. | high | app/cbl/COCRDUPC.cbl:413-424, app/cbl/COCRDUPC.cbl:435-476, app/cbl/COCRDUPC.cbl:236-238, app/cbl/COCRDUPC.cbl:232 |
| CCRM-BR-142 | Allowed function keys and exit routing | design note | WHEN the card update exits and the previous screen was the card list, THE card update SHALL clear the account and card numbers passed back to zero. | high | app/cbl/COCRDUPC.cbl:413-424, app/cbl/COCRDUPC.cbl:435-476, app/cbl/COCRDUPC.cbl:236-238, app/cbl/COCRDUPC.cbl:232 |

### Worked examples

- CCRM-BR-138: key = F5; update state = details shown, changes not yet validated → The screen is processed as if Enter were pressed; nothing is saved.
- CCRM-BR-138: key = F12; update state = no card fetched yet → Treated as Enter.
- CCRM-BR-132: Screen state = N; Key = Enter → Details shown again with 'Changes validated.Press F5 to save'; nothing saved
- CCRM-BR-132: Screen state = E; Key = PF5 → PF5 treated as Enter; nothing saved
- CCRM-BR-139: key = F3; calling program = none → The main menu COMEN01C (CM00) is shown.
- CCRM-BR-139: key = F3; calling program = COCRDLIC → The card list is shown.
- CCRM-BR-140: Previous state = C; Came from = main menu → Empty search screen with 'Please enter Account and Card Number'
- CCRM-BR-140: Previous state = F; Came from = card list screen → Control returns to the card list
- CCRM-BR-141: update state = 'C' (committed); previous screen = card list (COCRDLI); key = Enter → Control returns to the card list.
- CCRM-BR-142: previous screen = card list (COCRDLI); account / card = 00000000011 / 4111111111111111; key = F3 → The card list receives account 0 and card 0.

## Decision tables

#### Where the user goes after a save attempt

| Update state | Came from card list | Next step on the next key press | Rule |
|---|---|---|---|
| 'C', 'L' or 'F' | Yes | Return to the card list (calling program, or main menu if none), as for F3 | CCRM-BR-141 |
| 'C', 'L' or 'F' | No | Clear account, card and update state; ask for a fresh account and card number | CCRM-BR-140 |


## Design notes

- CCRM-BR-142: When navigation returns from Edit card to Cards, do not pass the edited account and card numbers back as a filter or selection: the Cards screen reloads with no account or card selected (the legacy zeroes both values in the hand-back).

## Open questions

- SME-113: Should users be able to edit the card's expiry day on the card update screen, and if so, how should it be validated? Today the day entered is written to the card without any check, but the screen always shows the stored day again and treats it as not editable. (Card operations business owner) On CCRM-BR-132.
- SME-115: On the card update screen, when the update reaches a state the program does not recognise, it ends with code '0001' and the message 'UNEXPECTED DATA SCENARIO'. Should this be a stated requirement, and how should the user see it in the new system? (Business analyst) On CCRM-BR-132.
- SME-116: A failed card update is recorded with two different codes, 'L' and 'F'. Is there any business difference between them? (Business analyst) On CCRM-BR-132.
- SME-117: When checking for card changes, the update screen ignores upper and lower case, so changing only the case of the name on the card counts as no change. Should the new system keep this? (Card operations business owner) On CCRM-BR-132.
- SME-119: Is the card update flow (fetch, edit, validate, confirm with PF5, save, and the check that no one else changed the record in the meantime) correctly described by its rule, and is it top priority (P0)? (Mainframe application SME) On CCRM-BR-140.
- DEF-059: Is this intended? In 9200 the lock-failure message and outcome are set only when no message is already pending. If the user changed the fields back to the fetched values while in state 'N' and pressed PF5 ('No change detected...' is pending) and the lock then fails, the outcome falls to the default and is reported as 'Changes committed to database'. The 'C' branch of 2000-DECIDE-ACTION is also dead code. (Subject-matter expert) On CCRM-BR-140, CCRM-BR-132.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (6 in all).
