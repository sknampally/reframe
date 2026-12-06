# Requirements: Fetch a card for editing (CCRM-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Credit Card Record Management · runs as online · risk medium

## Introduction

Fetches a card's current details for editing once valid account and card numbers are given, and lets staff reload them to throw away unsaved edits. It must always show what is stored, and stop rather than carry on if the update is in a state it does not recognise.

**User story:** As a staff member, I want to bring up a card's details by account and card number, so that I can review and edit the card's information.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C10-N-01**: The system shall show a card's stored details for editing once valid account and card numbers are given, and on reload read them again, discarding unsaved edits. (restates CCRM-REQ-F-108, CCRM-REQ-F-109)
- **CCRM-C10-N-02**: The system shall stop the card update with 'UNEXPECTED DATA SCENARIO' (code '0001') if it reaches a state it does not recognise. (restates CCRM-REQ-F-110)

## Requirements

### Requirement 1: CCRM-REQ-F-108 (business rule)

**Business need (CCRM-C10-N-01):** The system shall show a card's stored details for editing once valid account and card numbers are given, and on reload read them again, discarding unsaved edits.

**As built today:** When the card details have not yet been fetched and the account and card numbers are valid, the system shall read the card and, if it is found, show its details for editing (state 'S').

#### Acceptance criteria

1. When the card details have not yet been fetched and the account and card numbers are valid, the system shall read the card and, if it is found, show its details for editing (state 'S'). (rules CCRM-BR-121)
2. GIVEN Account number: 00000000011; Card number: 4111111111111111; Card on file: yes WHEN the card update screen processes these inputs THEN Card details are shown with 'Details of selected card shown above' (CCRM-C10-AC-01; CCRM-BR-121) *Legacy interaction: PF12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: CCRM-REQ-F-109 (business rule)

**Business need (CCRM-C10-N-01):** The system shall show a card's stored details for editing once valid account and card numbers are given, and on reload read them again, discarding unsaved edits.

**As built today:** When the user presses PF12 after card details were shown and the account and card numbers are valid, the system shall read the card again and show its details for editing (state 'S'), discarding any unsaved edits.

#### Acceptance criteria

1. When the user presses PF12 after card details were shown and the account and card numbers are valid, the system shall read the card again and show its details for editing (state 'S'), discarding any unsaved edits. (rules CCRM-BR-121)
2. GIVEN Screen state: details shown with unsaved edits; Key: PF12 WHEN the card update screen processes these inputs THEN The card is read again and the stored values replace the edits (CCRM-C10-AC-02; CCRM-BR-121) *Legacy interaction: PF12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: CCRM-REQ-F-110 (error handling)

**Business need (CCRM-C10-N-02):** The system shall stop the card update with 'UNEXPECTED DATA SCENARIO' (code '0001') if it reaches a state it does not recognise.

**As built today:** If the update state matches none of the expected cases, then the system shall abend with code '0001' and message 'UNEXPECTED DATA SCENARIO'.

#### Acceptance criteria

1. If the update state matches none of the expected cases, then the system shall abend with code '0001' and message 'UNEXPECTED DATA SCENARIO'. (rules CCRM-BR-122)
2. GIVEN Update state: unrecognised value WHEN the card update screen processes these inputs THEN Abend '0001' 'UNEXPECTED DATA SCENARIO' (CCRM-C10-AC-03; CCRM-BR-122)
