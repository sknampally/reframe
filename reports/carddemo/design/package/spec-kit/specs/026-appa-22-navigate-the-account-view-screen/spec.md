# Feature specification: Navigate the Account View screen

**Feature:** APPA-C22 · Account Profile and Payment Administration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (APPA-C22)

As a staff user or cardholder, I want the Account View screen to start fresh when I arrive and to return me to where I came from when I leave, so that I can move between screens predictably.

Controls how users arrive at and leave the Account View screen. Arriving from the menu starts with an empty screen, and leaving returns the user to the screen they came from, or to the main menu if there was none. It must never leave the user stranded: an unexpected state ends cleanly with 'UNEXPECTED DATA SCENARIO'.

**Acceptance scenarios:**

1. **Given** Key pressed: PF5, **when** the Account View processes these inputs, **then** Handled like Enter: the entered account number is checked and, if valid, looked up again. (APPA-C22-AC-01)
2. **Given** Key pressed: PF3, **when** the Account View processes these inputs, **then** The user leaves the Account View screen. (APPA-C22-AC-02)
3. **Given** Key: PF7, **when** the Account View processes these inputs, **then** Handled as Enter (APPA-C22-AC-03)
4. **Given** Key pressed: PF15, **when** the Account View processes these inputs, **then** Same as PF3: the user leaves the screen. (APPA-C22-AC-04)
5. **Given** Called from: COMEN01C; Context: first entry, **when** the Account View processes these inputs, **then** Shared context is cleared and the blank account view screen is shown (APPA-C22-AC-05)
6. **Given** Context: first entry; Key: Enter, **when** the Account View processes these inputs, **then** Empty screen with 'Enter or update id of account to display'; next input returns to CAVW as a re-entry (APPA-C22-AC-06)
7. **Given** Key: PF3; User type: U, **when** the Account View processes these inputs, **then** Next program receives from-program 'COACTVWC', from-transaction 'CAVW', user type 'U' (APPA-C22-AC-07)
8. **Given** The Account View is reached with navigation state that is neither a fresh open nor a return to the open screen, **when** The request is handled, **then** The plain message 'UNEXPECTED DATA SCENARIO' is shown, the Account View is ended and is not left waiting for input (APPA-C22-AC-08)
9. **Given** The user opened Account View from another screen that is recorded as the caller, **when** The user selects Back, **then** The user is taken to that calling screen (APPA-C22-AC-09)
10. **Given** No calling screen is recorded for the Account View, **when** The user selects Back, **then** The user is taken to the main menu (APPA-C22-AC-10)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C22-N-01**: The system shall offer only Search and Back on the Account View screen, and treat any other action as Search. (restates APPA-REQ-F-127, APPA-REQ-F-128)
- **APPA-C22-N-02**: The system shall open the Account View screen empty, prompting 'Enter or update id of account to display', whenever it is reached fresh, for example from the main menu. (restates APPA-REQ-F-129, APPA-REQ-F-130)
- **APPA-C22-N-03**: The system shall end the Account View with the message 'UNEXPECTED DATA SCENARIO' if it cannot tell whether the screen is being opened fresh or used again. (restates APPA-REQ-F-131)
- **APPA-C22-N-04**: The system shall take the user, when they go back from Account View, to the screen that opened it, or to the main menu if none is known, and that screen shall open fresh as a regular user's session. (restates APPA-REQ-F-132, APPA-REQ-F-133)

## Requirements

### Functional requirements

- **APPA-REQ-F-127** (design note): The system shall offer only Search and Back on the Account View screen, and treat any other action as Search. *As built today:* The system shall recognise only Enter and PF3 on the Account View screen and handle any other key (for example PF5, Clear or PA1) as Enter. Rules: APPA-BR-161, APPA-BR-162.
- **APPA-REQ-F-128** (design note): The system shall offer only Search and Back on the Account View screen, and treat any other action as Search. *As built today:* The system shall treat PF13 to PF24 on the Account View screen as PF1 to PF12, so that PF15 exits the screen like PF3. Rules: APPA-BR-163.
- **APPA-REQ-F-129** (design note): The system shall open the Account View screen empty, prompting 'Enter or update id of account to display', whenever it is reached fresh, for example from the main menu. *As built today:* When the Account View starts with no shared context, or is called from the main menu (COMEN01C) and is not a re-entry, the system shall clear the shared context and treat the call as a first entry. Rules: APPA-BR-164.
- **APPA-REQ-F-130** (formatting): The system shall open the Account View screen empty, prompting 'Enter or update id of account to display', whenever it is reached fresh, for example from the main menu. *As built today:* When PF3 was not pressed and this is a first entry, the system shall show the account view screen with 'Enter or update id of account to display' and wait for input under transaction CAVW. Rules: APPA-BR-165.
- **APPA-REQ-F-131** (legacy interaction): The system shall end the Account View with the message 'UNEXPECTED DATA SCENARIO' if it cannot tell whether the screen is being opened fresh or used again. *As built today:* If the shared context is neither first entry nor re-entry, then the system shall show the plain-text message 'UNEXPECTED DATA SCENARIO' and end the transaction without returning to CAVW. Rules: APPA-BR-166.
- **APPA-REQ-F-132** (legacy interaction): The system shall take the user, when they go back from Account View, to the screen that opened it, or to the main menu if none is known, and that screen shall open fresh as a regular user's session. *As built today:* When the user presses PF3, the system shall transfer control to the calling program and transaction recorded in the shared context, or to the main menu (COMEN01C, transaction CM00) when none is recorded. Rules: APPA-BR-167.
- **APPA-REQ-F-133** (design note): The system shall take the user, when they go back from Account View, to the screen that opened it, or to the main menu if none is known, and that screen shall open fresh as a regular user's session. *As built today:* When the user presses PF3, the system shall record the Account View as the caller (COACTVWC, CAVW), mark the next program's context as first entry, record last screen COACTVW/CACTVWA and set the user type to 'U' (regular user) before transferring. Rules: APPA-BR-168.

### Business rules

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

### Key entities

- CSMSG02Y (file record)
- CVACT01Y (file record)
- CVACT03Y (file record)
- CVCUS01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CVACT02Y (working storage)
- CVCRD01Y (working storage)

### Needs clarification

- SME-073: On the account view screen, if the account is not found, should the system stop and not go on to look up the customer? Because of a mismatched message, the legacy code may continue to the customer lookup. (Product owner, account servicing) On APPA-BR-165, APPA-BR-167.
- SME-074: On the account view screen, the error message says the account number must be a non-zero 11-digit number, but only numeric and non-zero are checked. Should exactly 11 digits be required, and should the message keep its current wording, including the double space? (Product owner, account servicing) On APPA-BR-165, APPA-BR-167.
- SME-075: On the account view screen, when no account number is entered, the system sets two different messages: 'Account number not provided' and 'No input received'. Which one should the operator see? (Business analyst) On APPA-BR-165, APPA-BR-167.
- SME-076: On the account view screen, should account details be shown only when the account record is found? Today they also show when only the customer record is found, and they show next to a 'customer not found' or customer-file error message. (Product owner, account servicing) On APPA-BR-165, APPA-BR-167.
- SME-079: When a user leaves the account view screen with PF3, the system resets their user type to regular user. Is that intended, or should an administrator stay an administrator? (Security administrator) On APPA-BR-168.

### Decision table gaps

None.
