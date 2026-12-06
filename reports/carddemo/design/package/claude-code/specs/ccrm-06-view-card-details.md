# View card details (CCRM-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Credit Card Record Management · runs as online · risk medium

## Introduction

Shows staff a credit card's embossed name, expiry month and year and active status, either straight from the card list or after a search, and returns them to where they came from. It must never reveal the card's CVV code or expiry day.

**User story:** As a staff user, I want to look up a credit card by account and card number and see its details, so that I can check the card's name, expiry and active status.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C06-N-01**: The system shall show the card chosen on the card list without asking for input, show an empty search when opened from anywhere else, and on each search either show the error or the card. (restates CCRM-REQ-F-059, CCRM-REQ-F-060, CCRM-REQ-F-061)
- **CCRM-C06-N-02**: The system shall show 'No input received' when neither account nor card number is given, mark each missing field with '*' in red with the cursor on the account field when it is missing, and show the entered numbers back, leaving zero values empty. (restates CCRM-REQ-F-062, CCRM-REQ-F-063, CCRM-REQ-F-064)
- **CCRM-C06-N-03**: The system shall show a found card's embossed name, expiry month, expiry year and active status, and never its CVV code or expiry day. (restates CCRM-REQ-F-065)
- **CCRM-C06-N-04**: The system shall offer only search and exit on the card details screen, and on exit return the user to the screen that opened it, or to the main menu when there is none. (restates CCRM-REQ-F-066, CCRM-REQ-F-067)
- **CCRM-C06-N-05**: The system shall keep the card details screen ready for the user's next search after each response, and stop with 'UNEXPECTED DATA SCENARIO' (code '0001') if it is reached in a state it does not recognise. (restates CCRM-REQ-N-001, CCRM-REQ-F-068)

## Requirements

### Requirement 1: CCRM-REQ-F-059 (business rule)

**Business need (CCRM-C06-N-01):** The system shall show the card chosen on the card list without asking for input, show an empty search when opened from anywhere else, and on each search either show the error or the card.

**As built today:** When the card detail screen is first entered from the card list ('COCRDLIC'), the system shall take the account and card chosen on the list as already validated, look the card up and display it without asking for input.

#### Acceptance criteria

1. When the card detail screen is first entered from the card list ('COCRDLIC'), the system shall take the account and card chosen on the list as already validated, look the card up and display it without asking for input. (rules CCRM-BR-061)
2. GIVEN Caller: COCRDLIC; Selected card: 4111111111111111 WHEN the card detail screen processes these inputs THEN The card's details are shown straight away. (CCRM-C06-AC-01; CCRM-BR-061)

### Requirement 2: CCRM-REQ-F-060 (business rule)

**Business need (CCRM-C06-N-01):** The system shall show the card chosen on the card list without asking for input, show an empty search when opened from anywhere else, and on each search either show the error or the card.

**As built today:** When the card detail screen is first entered from any other program, such as the main menu, the system shall show an empty search screen for the user to enter account and card number.

#### Acceptance criteria

1. When the card detail screen is first entered from any other program, such as the main menu, the system shall show an empty search screen for the user to enter account and card number. (rules CCRM-BR-062)
2. GIVEN Caller: COMEN01C (menu option 4) WHEN the card detail screen processes these inputs THEN Blank search screen with 'Please enter Account and Card Number'. (CCRM-C06-AC-02; CCRM-BR-062) *Legacy interaction: enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: CCRM-REQ-F-061 (business rule)

**Business need (CCRM-C06-N-01):** The system shall show the card chosen on the card list without asking for input, show an empty search when opened from anywhere else, and on each search either show the error or the card.

**As built today:** When the user submits the search screen, the system shall check the entries and either show the screen again with the error, or look the card up and show it.

#### Acceptance criteria

1. When the user submits the search screen, the system shall check the entries and either show the screen again with the error, or look the card up and show it. (rules CCRM-BR-063)
2. GIVEN Account number: (blank) WHEN the card detail screen processes these inputs THEN Screen shown again with the error; no lookup. (CCRM-C06-AC-03; CCRM-BR-063)
3. GIVEN Account number: 00000000001; Card number: 4111111111111111 WHEN the card detail screen processes these inputs THEN Card is looked up and shown. (CCRM-C06-AC-04; CCRM-BR-063)

### Requirement 4: CCRM-REQ-F-062 (business rule)

**Business need (CCRM-C06-N-02):** The system shall show 'No input received' when neither account nor card number is given, mark each missing field with '*' in red with the cursor on the account field when it is missing, and show the entered numbers back, leaving zero values empty.

**As built today:** If both the account number and the card number are blank, '*' or zero, then the system shall show the message 'No input received' in place of 'Account number not provided'.

#### Acceptance criteria

1. If both the account number and the card number are blank, '*' or zero, then the system shall show the message 'No input received' in place of 'Account number not provided'. (rules CCRM-BR-064)
2. GIVEN Account number: (blank); Card number: (blank) WHEN the card detail screen processes these inputs THEN Message 'No input received'; no card lookup. (CCRM-C06-AC-05; CCRM-BR-064)
3. GIVEN Account number: *; Card number: * WHEN the card detail screen processes these inputs THEN Message 'No input received'. (CCRM-C06-AC-06; CCRM-BR-064)

### Requirement 5: CCRM-REQ-F-063 (formatting)

**Business need (CCRM-C06-N-02):** The system shall show 'No input received' when neither account nor card number is given, mark each missing field with '*' in red with the cursor on the account field when it is missing, and show the entered numbers back, leaving zero values empty.

**As built today:** When the user resubmits the screen with a search field blank, '*' or zero, the system shall show '*' in red in that field, and place the cursor on the account field when the account is missing.

#### Acceptance criteria

1. When the user resubmits the screen with a search field blank, '*' or zero, the system shall show '*' in red in that field, and place the cursor on the account field when the account is missing. (rules CCRM-BR-065)
2. GIVEN Account number: (blank); Card number: (blank) WHEN the card detail screen processes these inputs THEN Both fields show '*' in red; cursor on the account field; message 'No input received'. (CCRM-C06-AC-07; CCRM-BR-065) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: CCRM-REQ-F-064 (formatting)

**Business need (CCRM-C06-N-02):** The system shall show 'No input received' when neither account nor card number is given, mark each missing field with '*' in red with the cursor on the account field when it is missing, and show the entered numbers back, leaving zero values empty.

**As built today:** The system shall show the entered account number and card number in the search fields when they are not zero, and leave them empty when they are zero.

#### Acceptance criteria

1. The system shall show the entered account number and card number in the search fields when they are not zero, and leave them empty when they are zero. (rules CCRM-BR-066)
2. GIVEN Account number: 00000000001; Card number: 4111111111111111 WHEN the card detail screen processes these inputs THEN Both values appear in the search fields. (CCRM-C06-AC-08; CCRM-BR-066)

### Requirement 7: CCRM-REQ-F-065 (formatting)

**Business need (CCRM-C06-N-03):** The system shall show a found card's embossed name, expiry month, expiry year and active status, and never its CVV code or expiry day.

**As built today:** When a card is found, the system shall show its embossed name, expiry month, expiry year and active status, and shall not show its CVV code or expiry day.

#### Acceptance criteria

1. When a card is found, the system shall show its embossed name, expiry month, expiry year and active status, and shall not show its CVV code or expiry day. (rules CCRM-BR-067)
2. GIVEN Card 4111111111111111 is on file with an embossed name, expiry date, active status and CVV code WHEN The card is found and shown THEN Its embossed name, expiry month, expiry year and active status are shown; its CVV code and expiry day are not shown (CCRM-C06-AC-12; CCRM-BR-067)

### Requirement 8: CCRM-REQ-F-066 (business rule)

**Business need (CCRM-C06-N-04):** The system shall offer only search and exit on the card details screen, and on exit return the user to the screen that opened it, or to the main menu when there is none.

**As built today:** The system shall accept only Enter and PF3 (PF15 counts as PF3) on the card detail screen, and shall treat any other key as Enter.

#### Acceptance criteria

1. The system shall accept only Enter and PF3 (PF15 counts as PF3) on the card detail screen, and shall treat any other key as Enter. (rules CCRM-BR-068)
2. GIVEN Key pressed: PF15 WHEN the card detail screen processes these inputs THEN Handled as PF3: the user leaves the screen. (CCRM-C06-AC-09; CCRM-BR-068) *Legacy interaction: Enter, PF3, PF15. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Key pressed: PF7 WHEN the card detail screen processes these inputs THEN Handled as Enter: the entered search is processed. (CCRM-C06-AC-10; CCRM-BR-068) *Legacy interaction: Enter, PF3, PF15. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 9: CCRM-REQ-F-067 (legacy interaction)

**Business need (CCRM-C06-N-04):** The system shall offer only search and exit on the card details screen, and on exit return the user to the screen that opened it, or to the main menu when there is none.

**As built today:** When the user presses PF3 on the card detail screen, the system shall transfer control to the program and transaction that called it, or to the main menu 'COMEN01C' (transaction 'CM00') when no caller is recorded, passing 'COCRDSLC'/'CCDL' as the caller, user type 'U', state first entry, and screen 'COCRDSL'/'CCRDSLA' as the last map.

#### Acceptance criteria

1. When the user presses PF3 on the card detail screen, the system shall transfer control to the program and transaction that called it, or to the main menu 'COMEN01C' (transaction 'CM00') when no caller is recorded, passing 'COCRDSLC'/'CCDL' as the caller, user type 'U', state first entry, and screen 'COCRDSL'/'CCRDSLA' as the last map. (rules CCRM-BR-069)
2. GIVEN The card details screen was opened from the card list WHEN The user chooses Exit THEN The card list is shown, with card details recorded as the screen the user came from (CCRM-C06-AC-13; CCRM-BR-069)
3. GIVEN The card details screen was opened with no calling screen recorded WHEN The user chooses Exit THEN The main menu is shown (CCRM-C06-AC-14; CCRM-BR-069)

### Requirement 10: CCRM-REQ-N-001 (design note)

**Business need (CCRM-C06-N-05):** The system shall keep the card details screen ready for the user's next search after each response, and stop with 'UNEXPECTED DATA SCENARIO' (code '0001') if it is reached in a state it does not recognise.

**As built today:** The system shall, after each card detail screen it sends, mark the conversation as re-entry and wait for the user's next input under transaction 'CCDL'.

#### Acceptance criteria

1. The system shall, after each card detail screen it sends, mark the conversation as re-entry and wait for the user's next input under transaction 'CCDL'. (rules CCRM-BR-070)
2. GIVEN Screen sent: search screen WHEN the card detail screen processes these inputs THEN The next key the user presses returns to COCRDSLC under 'CCDL' as a re-entry. (CCRM-C06-AC-11; CCRM-BR-070)

### Requirement 11: CCRM-REQ-F-068 (legacy interaction)

**Business need (CCRM-C06-N-05):** The system shall keep the card details screen ready for the user's next search after each response, and stop with 'UNEXPECTED DATA SCENARIO' (code '0001') if it is reached in a state it does not recognise.

**As built today:** If the passed conversation state is neither first entry nor re-entry, then the system shall send the plain text 'UNEXPECTED DATA SCENARIO' (abend code '0001').

#### Acceptance criteria

1. If the passed conversation state is neither first entry nor re-entry, then the system shall send the plain text 'UNEXPECTED DATA SCENARIO' (abend code '0001'). (rules CCRM-BR-071)
2. GIVEN The card details screen receives a request whose state is neither first entry nor re-entry WHEN It processes the request THEN It stops and shows 'UNEXPECTED DATA SCENARIO' with code '0001' (CCRM-C06-AC-15; CCRM-BR-071)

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
