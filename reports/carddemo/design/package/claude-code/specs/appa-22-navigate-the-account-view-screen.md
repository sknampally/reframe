# Navigate the Account View screen (APPA-C22)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk high

## Introduction

Controls how users arrive at and leave the Account View screen. Arriving from the menu starts with an empty screen, and leaving returns the user to the screen they came from, or to the main menu if there was none. It must never leave the user stranded: an unexpected state ends cleanly with 'UNEXPECTED DATA SCENARIO'.

**User story:** As a staff user or cardholder, I want the Account View screen to start fresh when I arrive and to return me to where I came from when I leave, so that I can move between screens predictably.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C22-N-01**: The system shall offer only Search and Back on the Account View screen, and treat any other action as Search. (restates APPA-REQ-F-127, APPA-REQ-F-128)
- **APPA-C22-N-02**: The system shall open the Account View screen empty, prompting 'Enter or update id of account to display', whenever it is reached fresh, for example from the main menu. (restates APPA-REQ-F-129, APPA-REQ-F-130)
- **APPA-C22-N-03**: The system shall end the Account View with the message 'UNEXPECTED DATA SCENARIO' if it cannot tell whether the screen is being opened fresh or used again. (restates APPA-REQ-F-131)
- **APPA-C22-N-04**: The system shall take the user, when they go back from Account View, to the screen that opened it, or to the main menu if none is known, and that screen shall open fresh as a regular user's session. (restates APPA-REQ-F-132, APPA-REQ-F-133)

## Requirements

### Requirement 1: APPA-REQ-F-127 (design note)

**Business need (APPA-C22-N-01):** The system shall offer only Search and Back on the Account View screen, and treat any other action as Search.

**As built today:** The system shall recognise only Enter and PF3 on the Account View screen and handle any other key (for example PF5, Clear or PA1) as Enter.

#### Acceptance criteria

1. The system shall recognise only Enter and PF3 on the Account View screen and handle any other key (for example PF5, Clear or PA1) as Enter. (rules APPA-BR-161, APPA-BR-162)
2. GIVEN Key pressed: PF5 WHEN the Account View processes these inputs THEN Handled like Enter: the entered account number is checked and, if valid, looked up again. (APPA-C22-AC-01; APPA-BR-161) *Legacy interaction: Enter, PF3, PF5, Clear, PA1. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Key pressed: PF3 WHEN the Account View processes these inputs THEN The user leaves the Account View screen. (APPA-C22-AC-02; APPA-BR-161) *Legacy interaction: Enter, PF3, PF5, Clear, PA1. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN Key: PF7 WHEN the Account View processes these inputs THEN Handled as Enter (APPA-C22-AC-03; APPA-BR-162) *Legacy interaction: Enter, PF3. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: APPA-REQ-F-128 (design note)

**Business need (APPA-C22-N-01):** The system shall offer only Search and Back on the Account View screen, and treat any other action as Search.

**As built today:** The system shall treat PF13 to PF24 on the Account View screen as PF1 to PF12, so that PF15 exits the screen like PF3.

#### Acceptance criteria

1. The system shall treat PF13 to PF24 on the Account View screen as PF1 to PF12, so that PF15 exits the screen like PF3. (rules APPA-BR-163)
2. GIVEN Key pressed: PF15 WHEN the Account View processes these inputs THEN Same as PF3: the user leaves the screen. (APPA-C22-AC-04; APPA-BR-163) *Legacy interaction: PF13, PF24, PF1, PF12, PF15, PF3. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: APPA-REQ-F-129 (design note)

**Business need (APPA-C22-N-02):** The system shall open the Account View screen empty, prompting 'Enter or update id of account to display', whenever it is reached fresh, for example from the main menu.

**As built today:** When the Account View starts with no shared context, or is called from the main menu (COMEN01C) and is not a re-entry, the system shall clear the shared context and treat the call as a first entry.

#### Acceptance criteria

1. When the Account View starts with no shared context, or is called from the main menu (COMEN01C) and is not a re-entry, the system shall clear the shared context and treat the call as a first entry. (rules APPA-BR-164)
2. GIVEN Called from: COMEN01C; Context: first entry WHEN the Account View processes these inputs THEN Shared context is cleared and the blank account view screen is shown (APPA-C22-AC-05; APPA-BR-164) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: APPA-REQ-F-130 (formatting)

**Business need (APPA-C22-N-02):** The system shall open the Account View screen empty, prompting 'Enter or update id of account to display', whenever it is reached fresh, for example from the main menu.

**As built today:** When PF3 was not pressed and this is a first entry, the system shall show the account view screen with 'Enter or update id of account to display' and wait for input under transaction CAVW.

#### Acceptance criteria

1. When PF3 was not pressed and this is a first entry, the system shall show the account view screen with 'Enter or update id of account to display' and wait for input under transaction CAVW. (rules APPA-BR-165)
2. GIVEN Context: first entry; Key: Enter WHEN the Account View processes these inputs THEN Empty screen with 'Enter or update id of account to display'; next input returns to CAVW as a re-entry (APPA-C22-AC-06; APPA-BR-165) *Legacy interaction: PF3, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: APPA-REQ-F-131 (legacy interaction)

**Business need (APPA-C22-N-03):** The system shall end the Account View with the message 'UNEXPECTED DATA SCENARIO' if it cannot tell whether the screen is being opened fresh or used again.

**As built today:** If the shared context is neither first entry nor re-entry, then the system shall show the plain-text message 'UNEXPECTED DATA SCENARIO' and end the transaction without returning to CAVW.

#### Acceptance criteria

1. If the shared context is neither first entry nor re-entry, then the system shall show the plain-text message 'UNEXPECTED DATA SCENARIO' and end the transaction without returning to CAVW. (rules APPA-BR-166)
2. GIVEN The Account View is reached with navigation state that is neither a fresh open nor a return to the open screen WHEN The request is handled THEN The plain message 'UNEXPECTED DATA SCENARIO' is shown, the Account View is ended and is not left waiting for input (APPA-C22-AC-08; APPA-BR-166)

### Requirement 6: APPA-REQ-F-132 (legacy interaction)

**Business need (APPA-C22-N-04):** The system shall take the user, when they go back from Account View, to the screen that opened it, or to the main menu if none is known, and that screen shall open fresh as a regular user's session.

**As built today:** When the user presses PF3, the system shall transfer control to the calling program and transaction recorded in the shared context, or to the main menu (COMEN01C, transaction CM00) when none is recorded.

#### Acceptance criteria

1. When the user presses PF3, the system shall transfer control to the calling program and transaction recorded in the shared context, or to the main menu (COMEN01C, transaction CM00) when none is recorded. (rules APPA-BR-167)
2. GIVEN The user opened Account View from another screen that is recorded as the caller WHEN The user selects Back THEN The user is taken to that calling screen (APPA-C22-AC-09; APPA-BR-167)
3. GIVEN No calling screen is recorded for the Account View WHEN The user selects Back THEN The user is taken to the main menu (APPA-C22-AC-10; APPA-BR-167)

### Requirement 7: APPA-REQ-F-133 (design note)

**Business need (APPA-C22-N-04):** The system shall take the user, when they go back from Account View, to the screen that opened it, or to the main menu if none is known, and that screen shall open fresh as a regular user's session.

**As built today:** When the user presses PF3, the system shall record the Account View as the caller (COACTVWC, CAVW), mark the next program's context as first entry, record last screen COACTVW/CACTVWA and set the user type to 'U' (regular user) before transferring.

#### Acceptance criteria

1. When the user presses PF3, the system shall record the Account View as the caller (COACTVWC, CAVW), mark the next program's context as first entry, record last screen COACTVW/CACTVWA and set the user type to 'U' (regular user) before transferring. (rules APPA-BR-168)
2. GIVEN Key: PF3; User type: U WHEN the Account View processes these inputs THEN Next program receives from-program 'COACTVWC', from-transaction 'CAVW', user type 'U' (APPA-C22-AC-07; APPA-BR-168) *Legacy interaction: PF3. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

## Screens and components

### Account (S-ACCOUNT-VIEW)

Look up an account by number and see the account, its balances and its customer together, with the next actions (update, pay) one click away.

Prototype: `ui-reference/index.html#/S-ACCOUNT-VIEW`. Replaces the legacy screens CACTVWA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Show account | button | Looks up the cross-reference, account and customer; only Enter and the buttons act |  |  | APPA-REQ-F-127 |
| Prompt | message | Information: 'Enter or update id of account to display' until an account is shown |  |  | APPA-REQ-F-130 |
| Lookup result | message | Error: 'Account:<account> not found in Cross ref file.', 'Account:<account> not found in Acct Master file.', 'CustId:<customer id> not found in customer master.' or the file error; the first not-found message is kept |  |  | APPA-REQ-F-131 |

### CardDemo header and navigation (S-APP-SHELL)

New, shared by every screen: the application header and navigation shown once, replacing the transaction, program, title, date and time lines every 3270 screen repeated and the Main and Admin menus' typed option numbers. It shows only the links the signed-in user's role may use and sends anyone without a session to sign in.

Prototype: `ui-reference/index.html#/S-APP-SHELL`.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Main navigation | nav | The domain's screens as links, grouped Accounts and User administration; the current screen is marked; User administration appears only for administrators |  |  | APPA-REQ-F-128, APPA-REQ-F-132, APPA-REQ-F-133 |
| Session required | message | Any screen opened without a signed-in session goes to the sign-in screen instead |  | S-SIGN-IN | APPA-REQ-F-129 |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- APPA-BR-166 Pseudo-conversational screen state (first entry vs re-entry): session plumbing.
- APPA-BR-167 Exit to destination program on PF3: an exit key, session plumbing.

## Data models

#### CSMSG02Y

File record of COACTVWC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters | string | VARCHAR(4) |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters | string | VARCHAR(8) |  |
| ABEND-REASON |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| ABEND-MSG |  | X(72) | text, 72 characters | string | VARCHAR(72) |  |

#### CVACT01Y

File record of COACTVWC. Source: `app/cpy/CVACT01Y.cpy`.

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

File record of COACTVWC. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVCUS01Y

File record of COACTVWC. Source: `app/cpy/CVCUS01Y.cpy`.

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

- COCOM01Y (working storage of COACTVWC): see data-contracts.md.
- COTTL01Y (working storage of COACTVWC): see data-contracts.md.
- CSDAT01Y (working storage of COACTVWC): see data-contracts.md.
- CSMSG01Y (working storage of COACTVWC): see data-contracts.md.
- CSSTRPFY (working storage of COACTVWC): see data-contracts.md.
- CSUSR01Y (working storage of COACTVWC): see data-contracts.md.
- CVACT02Y (working storage of COACTVWC): see data-contracts.md.
- CVCRD01Y (working storage of COACTVWC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-161 | Allowed function keys on Account View | design note | THE Account View SHALL recognise only Enter and PF3; WHEN any other key is pressed (for example PF5, Clear or PA1), it SHALL handle it as Enter. | medium | app/cbl/COACTVWC.cbl:299-314, app/cpy/CSSTRPFY.cpy:1-80 |
| APPA-BR-162 | Pseudo-conversational screen state (first entry vs re-entry) | design note | WHEN any key other than Enter or PF3 is pressed, THE Account View SHALL treat it as Enter. | high | app/cbl/COACTVWC.cbl:282-293, app/cbl/COACTVWC.cbl:299-315, app/cbl/COACTVWC.cbl:353-383, app/cbl/COACTVWC.cbl:394-406 |
| APPA-BR-163 | Allowed function keys on Account View | design note | THE Account View SHALL treat PF13 to PF24 as PF1 to PF12, so PF15 exits the screen like PF3. | medium | app/cbl/COACTVWC.cbl:299-314, app/cpy/CSSTRPFY.cpy:1-80 |
| APPA-BR-164 | Pseudo-conversational screen state (first entry vs re-entry) | design note | WHEN the Account View starts with no shared context, or is called from the main menu (COMEN01C) and is not a re-entry, THE Account View SHALL clear the shared context and treat the call as a first entry. | high | app/cbl/COACTVWC.cbl:282-293, app/cbl/COACTVWC.cbl:299-315, app/cbl/COACTVWC.cbl:353-383, app/cbl/COACTVWC.cbl:394-406 |
| APPA-BR-165 | Show account view screen on first entry | formatting | WHEN PF3 was not pressed and this is a first entry, THE Account View SHALL show the account view screen with 'Enter or update id of account to display' and wait for input under transaction CAVW. | high | app/cbl/COACTVWC.cbl:282-293, app/cbl/COACTVWC.cbl:299-315, app/cbl/COACTVWC.cbl:353-383, app/cbl/COACTVWC.cbl:394-406 |
| APPA-BR-166 | Pseudo-conversational screen state (first entry vs re-entry) | legacy interaction | WHEN the shared context is neither first entry nor re-entry, THE Account View SHALL show the plain-text message 'UNEXPECTED DATA SCENARIO' and end the transaction without returning to CAVW. | high | app/cbl/COACTVWC.cbl:282-293, app/cbl/COACTVWC.cbl:299-315, app/cbl/COACTVWC.cbl:353-383, app/cbl/COACTVWC.cbl:394-406 |
| APPA-BR-167 | Exit to destination program on PF3 | legacy interaction | WHEN the user presses PF3, THE Account View SHALL transfer control to the calling program and transaction recorded in the shared context, or to the main menu (COMEN01C, transaction CM00) when none is recorded. | high | app/cbl/COACTVWC.cbl:324-352, app/cbl/COACTVWC.cbl:142-171, app/cpy/COCOM01Y.cpy:27-31 |
| APPA-BR-168 | PF3 exit returns to the calling program, or to the main menu by default | design note | WHEN the user presses PF3, THE Account View SHALL record itself as the caller (COACTVWC, CAVW), mark the next program's context as first entry, record last screen COACTVW/CACTVWA and set the user type to 'U' (regular user) before transferring. | high | app/cbl/COACTVWC.cbl:324-352, app/cbl/COACTVWC.cbl:142-171, app/cpy/COCOM01Y.cpy:27-31 |

### Worked examples

- APPA-BR-161: Key pressed = PF5 → Handled like Enter: the entered account number is checked and, if valid, looked up again.
- APPA-BR-161: Key pressed = PF3 → The user leaves the Account View screen.
- APPA-BR-162: Key = PF7 → Handled as Enter
- APPA-BR-163: Key pressed = PF15 → Same as PF3: the user leaves the screen.
- APPA-BR-164: Called from = COMEN01C; Context = first entry → Shared context is cleared and the blank account view screen is shown
- APPA-BR-165: Context = first entry; Key = Enter → Empty screen with 'Enter or update id of account to display'; next input returns to CAVW as a re-entry
- APPA-BR-166: Program context = 5 → Plain text 'UNEXPECTED DATA SCENARIO' and the conversation ends
- APPA-BR-167: Key = PF3; Calling program = COMEN01C → Control goes to COMEN01C
- APPA-BR-167: Key = PF3; Calling program = (blank) → Control goes to the main menu COMEN01C / CM00
- APPA-BR-168: Key = PF3; User type = U → Next program receives from-program 'COACTVWC', from-transaction 'CAVW', user type 'U'

## Decision tables

None.

## Design notes

- APPA-BR-161: Offer only Search and Back controls on the view page. Keyboard shortcuts other than Back submit the search form, so there is no other action to handle.
- APPA-BR-162: Same as the allowed-actions rule: any unrecognised submit is handled as Search. One form handler is enough.
- APPA-BR-163: Terminal key folding (PF13–PF24 as PF1–PF12) has no modern equivalent. Bind Back to the Back control and to a single keyboard shortcut (for example Escape).
- APPA-BR-164: Treat a navigation to the view route from the menu, or with no session navigation state, as a fresh page load: clear any per-page state kept in the session or the route.
- APPA-BR-168: Keep a navigation context in the user's session (return route, last page, user role). On Back, record Account View as the origin, mark the destination to open fresh and route there, leaving the user's signed-in role unchanged.

## Open questions

- SME-073: On the account view screen, if the account is not found, should the system stop and not go on to look up the customer? Because of a mismatched message, the legacy code may continue to the customer lookup. (Product owner, account servicing) On APPA-BR-165, APPA-BR-167.
- SME-074: On the account view screen, the error message says the account number must be a non-zero 11-digit number, but only numeric and non-zero are checked. Should exactly 11 digits be required, and should the message keep its current wording, including the double space? (Product owner, account servicing) On APPA-BR-165, APPA-BR-167.
- SME-075: On the account view screen, when no account number is entered, the system sets two different messages: 'Account number not provided' and 'No input received'. Which one should the operator see? (Business analyst) On APPA-BR-165, APPA-BR-167.
- SME-076: On the account view screen, should account details be shown only when the account record is found? Today they also show when only the customer record is found, and they show next to a 'customer not found' or customer-file error message. (Product owner, account servicing) On APPA-BR-165, APPA-BR-167.
- SME-079: When a user leaves the account view screen with PF3, the system resets their user type to regular user. Is that intended, or should an administrator stay an administrator? (Security administrator) On APPA-BR-168.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (10 in all).
