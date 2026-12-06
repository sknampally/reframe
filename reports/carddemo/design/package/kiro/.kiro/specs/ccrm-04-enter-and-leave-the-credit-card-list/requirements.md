# Requirements: Enter and leave the credit card list (CCRM-C04)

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
