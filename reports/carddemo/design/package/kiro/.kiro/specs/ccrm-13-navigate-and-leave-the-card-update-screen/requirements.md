# Requirements: Navigate and leave the card update screen (CCRM-C13)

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
