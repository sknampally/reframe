# Requirements: Navigate the Account View screen (APPA-C22)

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
