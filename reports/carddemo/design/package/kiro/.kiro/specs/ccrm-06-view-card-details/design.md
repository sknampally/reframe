# Design: View card details (CCRM-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Shows staff a credit card's embossed name, expiry month and year and active status, either straight from the card list or after a search, and returns them to where they came from. It must never reveal the card's CVV code or expiry day.

Runs as online. Journeys: J12.

## Screens and components

### Card details (S-CARD-VIEW)

Show one card's details; look up another card by account and card number.

Prototype: `ui-reference/index.html#/S-CARD-VIEW`. Replaces the legacy screens CCRDSLA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Account number | text | 11 digits | Required: 'Account number not provided' ('No input received' when neither field is filled). Digits only: 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'. The field in error is outlined and focused. |  |  |
| Name on card | display |  |  |  | CCRM-REQ-F-065 |
| Back to cards | link |  |  | S-CARD-LIST | CCRM-REQ-F-067 |
| Page message | message | Information and errors; a field error names the field to fix |  |  | CCRM-REQ-F-066 |

Also in its journeys, with nothing of this capability: Cards (S-CARD-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CCRM-BR-069 Exit to requested program on PF3: an exit key, session plumbing.
- CCRM-BR-071 Screen conversation state and key handling (Enter, PF3 exit, other keys): session plumbing.

## Data models

#### CSMSG02Y

File record of COCRDSLC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters | string | VARCHAR(4) |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters | string | VARCHAR(8) |  |
| ABEND-REASON |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| ABEND-MSG |  | X(72) | text, 72 characters | string | VARCHAR(72) |  |

#### CVACT02Y

File record of COCRDSLC. Source: `app/cpy/CVACT02Y.cpy`.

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

- COCOM01Y (working storage of COCRDSLC): see data-contracts.md.
- COTTL01Y (working storage of COCRDSLC): see data-contracts.md.
- CSDAT01Y (working storage of COCRDSLC): see data-contracts.md.
- CSMSG01Y (working storage of COCRDSLC): see data-contracts.md.
- CSSTRPFY (working storage of COCRDSLC): see data-contracts.md.
- CSUSR01Y (working storage of COCRDSLC): see data-contracts.md.
- CVCRD01Y (working storage of COCRDSLC): see data-contracts.md.
- CVCUS01Y (working storage of COCRDSLC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CCRM-BR-061 | Route request by key and entry context | business rule | WHEN the screen is first entered from the card list ('COCRDLIC'), THE card detail screen SHALL take the account and card chosen on the list as already validated, look the card up and display it without asking for input. | high | app/cbl/COCRDSLC.cbl:284-381, app/cbl/COCRDSLC.cbl:394-406, app/cbl/COCRDSLC.cbl:563-577, app/cpy/CSSTRPFY.cpy:33-35 |
| CCRM-BR-062 | Route request by key and entry context | business rule | WHEN the screen is first entered from any other program, such as the main menu, THE card detail screen SHALL show an empty search screen for the user to enter account and card number. | high | app/cbl/COCRDSLC.cbl:284-381, app/cbl/COCRDSLC.cbl:394-406, app/cbl/COCRDSLC.cbl:563-577, app/cpy/CSSTRPFY.cpy:33-35 |
| CCRM-BR-063 | Route request by key and entry context | business rule | WHEN the user submits the search screen, THE card detail screen SHALL check the entries and either show the screen again with the error, or look the card up and show it. | high | app/cbl/COCRDSLC.cbl:284-381, app/cbl/COCRDSLC.cbl:394-406, app/cbl/COCRDSLC.cbl:563-577, app/cpy/CSSTRPFY.cpy:33-35 |
| CCRM-BR-064 | Flag missing account and card criteria | business rule | WHEN both the account number and the card number are blank, '*' or zero, THE card detail screen SHALL show the message 'No input received' in place of 'Account number not provided'. | high | app/cbl/COCRDSLC.cbl:614-640, app/cbl/COCRDSLC.cbl:647-661, app/cbl/COCRDSLC.cbl:691-702, app/cbl/COCRDSLC.cbl:136-143 |
| CCRM-BR-065 | At least one search criterion must be entered | formatting | WHEN the user resubmits the screen with a search field blank, '*' or zero, THE card detail screen SHALL show '*' in red in that field, and place the cursor on the account field when the account is missing. | high | app/cbl/COCRDSLC.cbl:614-640, app/cbl/COCRDSLC.cbl:647-661, app/cbl/COCRDSLC.cbl:691-702, app/cbl/COCRDSLC.cbl:136-143 |
| CCRM-BR-066 | Show search criteria and found card details | formatting | THE card detail screen SHALL show the entered account number and card number in the search fields when they are not zero, and leave them empty when they are zero. | high | app/cbl/COCRDSLC.cbl:457-486, app/cbl/COCRDSLC.cbl:84-90, app/cpy/CVACT02Y.cpy:7, app/bms/COCRDSL.bms:84-139 |
| CCRM-BR-067 | Show search criteria and found card details | formatting | WHEN a card is found, THE card detail screen SHALL show its embossed name, expiry month, expiry year and active status, and SHALL NOT show its CVV code or expiry day. | high | app/cbl/COCRDSLC.cbl:457-486, app/cbl/COCRDSLC.cbl:84-90, app/cpy/CVACT02Y.cpy:7, app/bms/COCRDSL.bms:84-139 |
| CCRM-BR-068 | Screen conversation state and key handling (Enter, PF3 exit, other keys) | business rule | THE card detail screen SHALL accept only Enter and PF3 (PF15 counts as PF3), and SHALL treat any other key as Enter. | high | app/cbl/COCRDSLC.cbl:284-381, app/cbl/COCRDSLC.cbl:394-406, app/cbl/COCRDSLC.cbl:563-577, app/cpy/CSSTRPFY.cpy:33-35 |
| CCRM-BR-069 | Exit to requested program on PF3 | legacy interaction | WHEN the user presses PF3, THE card detail screen SHALL transfer control to the program and transaction that called it, or to the main menu 'COMEN01C' (transaction 'CM00') when no caller is recorded, passing itself ('COCRDSLC', 'CCDL') as the caller, user type 'U', state first entry, and screen 'COCRDSL'/'CCRDSLA' as the last map. | high | app/cbl/COCRDSLC.cbl:284-381, app/cbl/COCRDSLC.cbl:394-406, app/cbl/COCRDSLC.cbl:563-577, app/cpy/CSSTRPFY.cpy:33-35 |
| CCRM-BR-070 | Screen conversation state and key handling (Enter, PF3 exit, other keys) | design note | THE card detail screen SHALL, after each screen it sends, mark the conversation as re-entry and wait for the user's next input under transaction 'CCDL'. | high | app/cbl/COCRDSLC.cbl:284-381, app/cbl/COCRDSLC.cbl:394-406, app/cbl/COCRDSLC.cbl:563-577, app/cpy/CSSTRPFY.cpy:33-35 |
| CCRM-BR-071 | Screen conversation state and key handling (Enter, PF3 exit, other keys) | legacy interaction | WHEN the passed conversation state is neither first entry nor re-entry, THE card detail screen SHALL send the plain text 'UNEXPECTED DATA SCENARIO' (abend code '0001'). | high | app/cbl/COCRDSLC.cbl:284-381, app/cbl/COCRDSLC.cbl:394-406, app/cbl/COCRDSLC.cbl:563-577, app/cpy/CSSTRPFY.cpy:33-35 |

### Worked examples

- CCRM-BR-061: Caller = COCRDLIC; Selected card = 4111111111111111 → The card's details are shown straight away.
- CCRM-BR-062: Caller = COMEN01C (menu option 4) → Blank search screen with 'Please enter Account and Card Number'.
- CCRM-BR-063: Account number = (blank) → Screen shown again with the error; no lookup.
- CCRM-BR-063: Account number = 00000000001; Card number = 4111111111111111 → Card is looked up and shown.
- CCRM-BR-064: Account number = (blank); Card number = (blank) → Message 'No input received'; no card lookup.
- CCRM-BR-064: Account number = *; Card number = * → Message 'No input received'.
- CCRM-BR-065: Account number = (blank); Card number = (blank) → Both fields show '*' in red; cursor on the account field; message 'No input received'.
- CCRM-BR-066: Account number = 00000000001; Card number = 4111111111111111 → Both values appear in the search fields.
- CCRM-BR-068: Key pressed = PF15 → Handled as PF3: the user leaves the screen.
- CCRM-BR-068: Key pressed = PF7 → Handled as Enter: the entered search is processed.
- CCRM-BR-069: Caller = COCRDLIC / CCLI; Key pressed = PF3 → Control returns to the card list COCRDLIC.
- CCRM-BR-069: Caller = (none recorded); Key pressed = PF3 → Control goes to the main menu COMEN01C.
- CCRM-BR-070: Screen sent = search screen → The next key the user presses returns to COCRDSLC under 'CCDL' as a re-entry.
- CCRM-BR-071: Conversation state = 5 → Plain text 'UNEXPECTED DATA SCENARIO' is sent.

## Decision tables

None.

## Design notes

- CCRM-BR-070: After each response the card details view stays open and waits for the next submit; a stateless request/response page (or a client-side view) gives this without any server-held conversation.

## Open questions

- SME-106: On the card detail screen, the router handles four cases. In what order should they be checked? For example, does exit (PF3) take priority over how the user arrived at the screen? (Business analyst) On CCRM-BR-069.
- SME-107: On the card detail screen, what should happen when none of the four recognised cases applies? Should an 'unexpected condition' alert be shown, and if so, what should it say and what should happen next? (Business analyst) On CCRM-BR-069.
- SME-108: On the card detail screen, which keys are accepted besides exit (PF3), and how should an unrecognised key be handled? (Business analyst) On CCRM-BR-069.
- SME-109: The card detail lookup uses only the card number, so a card is shown even when the entered account number does not match it. Should the lookup also check that the card belongs to the entered account? (Card management business owner) On CCRM-BR-064, CCRM-BR-069, CCRM-BR-067.
- SME-110: The messages say the account number must be 11 digits and the card number 16 digits, but the checks only test that they are numeric. Should the new system require exactly 11 and 16 digits? (Card management business owner) On CCRM-BR-064, CCRM-BR-069, CCRM-BR-067.
- DEF-077: Is this intended? The check that resets the shared data when coming fresh from the main menu tests the caller field before the passed data has been copied in, so it can never be true; the reset never happens, though the menu sets first entry anyway so the effect is nil. (Subject-matter expert) On CCRM-BR-069, CCRM-BR-071.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (15 in all).