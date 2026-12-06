# Feature specification: Enter and leave the credit card list

**Feature:** CCRM-C04 · Credit Card Record Management · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CCRM-C04)

As a staff user, I want the card list to start fresh when I come to it and to return me to the main menu when I leave, so that I always begin from a clean list.

Starts the card list fresh at page 1 whenever staff come to it, including when they come back from a card's details or update, and takes them to the main menu when they leave. It must never carry over an old page or filter into a new visit.

**Acceptance scenarios:**

1. **Given** Coming from: COMEN01C; Previous page shown: 3, **when** the card list processes these inputs, **then** Page 1 is shown, starting from the lowest card number. (CCRM-C04-AC-01)
2. **Given** Coming from: COCRDSLC; Key: PF3, **when** the card list processes these inputs, **then** Card list page 1 is shown with no filters. (CCRM-C04-AC-02)
3. **Given** Key: PF3, **when** the card list processes these inputs, **then** Main menu appears; 'PF03 PRESSED.EXITING' is not shown. (CCRM-C04-AC-03)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C04-N-01**: The system shall start the card list at page 1 from the first card, without earlier paging or filters, whenever the user arrives from another screen, including on return from card details or card update. (restates CCRM-REQ-F-035, CCRM-REQ-F-036)
- **CCRM-C04-N-02**: The system shall return the user to the main menu when they leave the card list, keeping their signed-on session. (restates CCRM-REQ-F-037)

## Requirements

### Functional requirements

- **CCRM-REQ-F-035** (business rule): The system shall start the card list at page 1 from the first card, without earlier paging or filters, whenever the user arrives from another screen, including on return from card details or card update. *As built today:* When the card list is entered fresh from another program (such as main menu option 3 'Credit Card List'), the system shall forget earlier paging, start at page 1 and list cards from the start of the card file. Rules: CCRM-BR-037.
- **CCRM-REQ-F-036** (business rule): The system shall start the card list at page 1 from the first card, without earlier paging or filters, whenever the user arrives from another screen, including on return from card details or card update. *As built today:* When the card list is reached with PF3 from another program (such as returning from card detail or update), or re-entered from another program with a continuing session, the system shall clear the session and paging context and show the first page. Rules: CCRM-BR-038.
- **CCRM-REQ-F-037** (historical artifact): The system shall return the user to the main menu when they leave the card list, keeping their signed-on session. *As built today:* When the user presses PF3 on the card list screen, the system shall transfer to the main menu (COMEN01C) with the session context, without displaying the prepared message 'PF03 PRESSED.EXITING'. Rules: CCRM-BR-039, CCRM-BR-040.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CCRM-BR-037 | Session start, reset on entry, and PF3 exit to main menu | business rule | WHEN the card list is entered fresh from another program (such as main menu option 3 'Credit Card List'), THE card list SHALL forget earlier paging, start at page 1 and list cards from the start of the card file. | high | app/cbl/COCRDLIC.cbl:336-343, app/cbl/COCRDLIC.cbl:384-406, app/cbl/COCRDLIC.cbl:458-482, app/cbl/COCRDLIC.cbl:119-120 |
| CCRM-BR-038 | Restart list on fresh entry | business rule | WHEN the card list is reached with PF3 from another program (such as returning from card detail or update), or re-entered from another program with a continuing session, THE card list SHALL clear the session and paging context and show the first page. | high | app/cbl/COCRDLIC.cbl:336-343, app/cbl/COCRDLIC.cbl:384-406, app/cbl/COCRDLIC.cbl:458-482, app/cbl/COCRDLIC.cbl:119-120 |
| CCRM-BR-039 | Exit to main menu on PF3 | legacy interaction | WHEN the user presses PF3 on the card list screen, THE card list SHALL transfer to the main menu (COMEN01C) with the session context. | high | app/cbl/COCRDLIC.cbl:336-343, app/cbl/COCRDLIC.cbl:384-406, app/cbl/COCRDLIC.cbl:458-482, app/cbl/COCRDLIC.cbl:119-120 |
| CCRM-BR-040 | Session start, reset on entry, and PF3 exit to main menu | historical artifact | WHEN PF3 is pressed on the card list, THE card list SHALL prepare the message 'PF03 PRESSED.EXITING', which is never displayed because control passes straight to the menu. | high | app/cbl/COCRDLIC.cbl:336-343, app/cbl/COCRDLIC.cbl:384-406, app/cbl/COCRDLIC.cbl:458-482, app/cbl/COCRDLIC.cbl:119-120 |

### Key entities

- CVACT02Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CVCRD01Y (working storage)

### Needs clarification

- SME-097: On the card list screen, PF3 goes back to the main menu only when the session started from the card list function. Otherwise it restarts the list at the first page. Should the new system keep this difference? (Product owner) On CCRM-BR-039, CCRM-BR-038.
- SME-098: The card list has two end-of-data messages: 'NO MORE RECORDS (CARDDAT) TO SHOW' and 'NO MORE RECORDS TO SHOW'. Should the new system use one message, without the internal file name? (Product owner) On CCRM-BR-039, CCRM-BR-038.
- SME-099: While paging through the card list, what should the user see when a read fails, for example when the first backward read fails? (Application team) On CCRM-BR-039, CCRM-BR-038.
- SME-100: When a user selects a card in the list with 'S' (view) or 'U' (update), what data must be passed to the view or update screen, and under what conditions does the transfer happen? (Application team) On CCRM-BR-039, CCRM-BR-038.
- DEF-075: Is this intended? On return to the list with PF3 from another program, the whole shared session area is cleared and the user type forced to regular user, so the signed-on user id is lost for later screens (an admin returning to the menu loses admin status). (Subject-matter expert) On CCRM-BR-039, CCRM-BR-038, CCRM-BR-040.

### Decision table gaps

None.
