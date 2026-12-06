# Enter and leave the credit card list (CCRM-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Credit Card Record Management · runs as online · risk medium

## Introduction

Starts the card list fresh at page 1 whenever staff come to it, including when they come back from a card's details or update, and takes them to the main menu when they leave. It must never carry over an old page or filter into a new visit.

**User story:** As a staff user, I want the card list to start fresh when I come to it and to return me to the main menu when I leave, so that I always begin from a clean list.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C04-N-01**: The system shall start the card list at page 1 from the first card, without earlier paging or filters, whenever the user arrives from another screen, including on return from card details or card update. (restates CCRM-REQ-F-035, CCRM-REQ-F-036)
- **CCRM-C04-N-02**: The system shall return the user to the main menu when they leave the card list, keeping their signed-on session. (restates CCRM-REQ-F-037)

## Requirements

### Requirement 1: CCRM-REQ-F-035 (business rule)

**Business need (CCRM-C04-N-01):** The system shall start the card list at page 1 from the first card, without earlier paging or filters, whenever the user arrives from another screen, including on return from card details or card update.

**As built today:** When the card list is entered fresh from another program (such as main menu option 3 'Credit Card List'), the system shall forget earlier paging, start at page 1 and list cards from the start of the card file.

#### Acceptance criteria

1. When the card list is entered fresh from another program (such as main menu option 3 'Credit Card List'), the system shall forget earlier paging, start at page 1 and list cards from the start of the card file. (rules CCRM-BR-037)
2. GIVEN Coming from: COMEN01C; Previous page shown: 3 WHEN the card list processes these inputs THEN Page 1 is shown, starting from the lowest card number. (CCRM-C04-AC-01; CCRM-BR-037)

### Requirement 2: CCRM-REQ-F-036 (business rule)

**Business need (CCRM-C04-N-01):** The system shall start the card list at page 1 from the first card, without earlier paging or filters, whenever the user arrives from another screen, including on return from card details or card update.

**As built today:** When the card list is reached with PF3 from another program (such as returning from card detail or update), or re-entered from another program with a continuing session, the system shall clear the session and paging context and show the first page.

#### Acceptance criteria

1. When the card list is reached with PF3 from another program (such as returning from card detail or update), or re-entered from another program with a continuing session, the system shall clear the session and paging context and show the first page. (rules CCRM-BR-038)
2. GIVEN Coming from: COCRDSLC; Key: PF3 WHEN the card list processes these inputs THEN Card list page 1 is shown with no filters. (CCRM-C04-AC-02; CCRM-BR-038) *Legacy interaction: PF3, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: CCRM-REQ-F-037 (historical artifact)

**Business need (CCRM-C04-N-02):** The system shall return the user to the main menu when they leave the card list, keeping their signed-on session.

**As built today:** When the user presses PF3 on the card list screen, the system shall transfer to the main menu (COMEN01C) with the session context, without displaying the prepared message 'PF03 PRESSED.EXITING'.

#### Acceptance criteria

1. When the user presses PF3 on the card list screen, the system shall transfer to the main menu (COMEN01C) with the session context, without displaying the prepared message 'PF03 PRESSED.EXITING'. (rules CCRM-BR-039, CCRM-BR-040)
2. GIVEN Key: PF3 WHEN the card list processes these inputs THEN Main menu appears; 'PF03 PRESSED.EXITING' is not shown. (CCRM-C04-AC-03; CCRM-BR-040) *Legacy interaction: PF3, PF03. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

## Screens and components

### Cards (S-CARD-LIST)

Filter cards by account and/or card number, page through them and view or edit one from its row.

Prototype: `ui-reference/index.html#/S-CARD-LIST`. Replaces the legacy screens CCRDLIA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Cards | page |  |  |  | CCRM-REQ-F-035 |
| Back to main navigation | link |  |  | S-APP-SHELL | CCRM-REQ-F-037 |

Also in its journeys, with nothing of this capability: Card details (S-CARD-VIEW), Edit card (S-CARD-EDIT).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CCRM-BR-039 Exit to main menu on PF3: an exit key.

## Data models

#### CVACT02Y

File record of COCRDLIC. Source: `app/cpy/CVACT02Y.cpy`.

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

- COCOM01Y (working storage of COCRDLIC): see data-contracts.md.
- COTTL01Y (working storage of COCRDLIC): see data-contracts.md.
- CSDAT01Y (working storage of COCRDLIC): see data-contracts.md.
- CSMSG01Y (working storage of COCRDLIC): see data-contracts.md.
- CSSTRPFY (working storage of COCRDLIC): see data-contracts.md.
- CSUSR01Y (working storage of COCRDLIC): see data-contracts.md.
- CVCRD01Y (working storage of COCRDLIC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CCRM-BR-037 | Session start, reset on entry, and PF3 exit to main menu | business rule | WHEN the card list is entered fresh from another program (such as main menu option 3 'Credit Card List'), THE card list SHALL forget earlier paging, start at page 1 and list cards from the start of the card file. | high | app/cbl/COCRDLIC.cbl:336-343, app/cbl/COCRDLIC.cbl:384-406, app/cbl/COCRDLIC.cbl:458-482, app/cbl/COCRDLIC.cbl:119-120 |
| CCRM-BR-038 | Restart list on fresh entry | business rule | WHEN the card list is reached with PF3 from another program (such as returning from card detail or update), or re-entered from another program with a continuing session, THE card list SHALL clear the session and paging context and show the first page. | high | app/cbl/COCRDLIC.cbl:336-343, app/cbl/COCRDLIC.cbl:384-406, app/cbl/COCRDLIC.cbl:458-482, app/cbl/COCRDLIC.cbl:119-120 |
| CCRM-BR-039 | Exit to main menu on PF3 | legacy interaction | WHEN the user presses PF3 on the card list screen, THE card list SHALL transfer to the main menu (COMEN01C) with the session context. | high | app/cbl/COCRDLIC.cbl:336-343, app/cbl/COCRDLIC.cbl:384-406, app/cbl/COCRDLIC.cbl:458-482, app/cbl/COCRDLIC.cbl:119-120 |
| CCRM-BR-040 | Session start, reset on entry, and PF3 exit to main menu | historical artifact | WHEN PF3 is pressed on the card list, THE card list SHALL prepare the message 'PF03 PRESSED.EXITING', which is never displayed because control passes straight to the menu. | high | app/cbl/COCRDLIC.cbl:336-343, app/cbl/COCRDLIC.cbl:384-406, app/cbl/COCRDLIC.cbl:458-482, app/cbl/COCRDLIC.cbl:119-120 |

### Worked examples

- CCRM-BR-037: Coming from = COMEN01C; Previous page shown = 3 → Page 1 is shown, starting from the lowest card number.
- CCRM-BR-038: Coming from = COCRDSLC; Key = PF3 → Card list page 1 is shown with no filters.
- CCRM-BR-039: Screen = Card list; Key = PF3 → The main menu is shown.
- CCRM-BR-040: Key = PF3 → Main menu appears; 'PF03 PRESSED.EXITING' is not shown.

## Decision tables

None.

## Design notes

None.

## Open questions

- SME-097: On the card list screen, PF3 goes back to the main menu only when the session started from the card list function. Otherwise it restarts the list at the first page. Should the new system keep this difference? (Product owner) On CCRM-BR-039, CCRM-BR-038.
- SME-098: The card list has two end-of-data messages: 'NO MORE RECORDS (CARDDAT) TO SHOW' and 'NO MORE RECORDS TO SHOW'. Should the new system use one message, without the internal file name? (Product owner) On CCRM-BR-039, CCRM-BR-038.
- SME-099: While paging through the card list, what should the user see when a read fails, for example when the first backward read fails? (Application team) On CCRM-BR-039, CCRM-BR-038.
- SME-100: When a user selects a card in the list with 'S' (view) or 'U' (update), what data must be passed to the view or update screen, and under what conditions does the transfer happen? (Application team) On CCRM-BR-039, CCRM-BR-038.
- DEF-075: Is this intended? On return to the list with PF3 from another program, the whole shared session area is cleared and the user type forced to regular user, so the signed-on user id is lost for later screens (an admin returning to the menu loses admin status). (Subject-matter expert) On CCRM-BR-039, CCRM-BR-038, CCRM-BR-040.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (3 in all).
