# Requirements: Select a card from the list to view or update (CCRM-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Credit Card Record Management · runs as online · risk medium

## Introduction

Lets staff mark one card in the list with 'S' to view its details or 'U' to update it, and opens the right screen for that card. It must act on exactly one valid selection: never on two marked rows, an unknown code, or a lower-case code, and never while a filter is in error.

**User story:** As a staff user, I want to mark one card in the list with S or U, so that I can open its details or update it.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C03-N-01**: The system shall act on a card selection only when the filters are valid and exactly one row is marked with 'S' or 'U', rejecting more than one with 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE' and any other code with 'INVALID ACTION CODE', and highlighting the rows at fault. (restates CCRM-REQ-F-030, CCRM-REQ-F-031, CCRM-REQ-F-032)
- **CCRM-C03-N-02**: The system shall open the selected card's details for 'S' and the card update for 'U', for that row's account and card number, and remember that the user came from the card list. (restates CCRM-REQ-F-033, CCRM-REQ-F-034)

## Requirements

### Requirement 1: CCRM-REQ-F-030 (business rule)

**Business need (CCRM-C03-N-01):** The system shall act on a card selection only when the filters are valid and exactly one row is marked with 'S' or 'U', rejecting more than one with 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE' and any other code with 'INVALID ACTION CODE', and highlighting the rows at fault.

**As built today:** When either filter is in error, the system shall skip checking the row selection codes.

#### Acceptance criteria

1. When either filter is in error, the system shall skip checking the row selection codes. (rules CCRM-BR-032)
2. GIVEN Account filter: 0000012345A; Row 3 selection: X WHEN the card list processes these inputs THEN Only the account filter message is shown; row 3 is not flagged. (CCRM-C03-AC-01; CCRM-BR-032)

### Requirement 2: CCRM-REQ-F-031 (business rule)

**Business need (CCRM-C03-N-01):** The system shall act on a card selection only when the filters are valid and exactly one row is marked with 'S' or 'U', rejecting more than one with 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE' and any other code with 'INVALID ACTION CODE', and highlighting the rows at fault.

**As built today:** If the filters are valid and more than one row carries 'S' or 'U', then the system shall reject the request with 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE' and show every selected row in red.

#### Acceptance criteria

1. If the filters are valid and more than one row carries 'S' or 'U', then the system shall reject the request with 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE' and show every selected row in red. (rules CCRM-BR-033)
2. GIVEN Row 2 selection: S; Row 5 selection: U WHEN the card list processes these inputs THEN Message 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE'; rows 2 and 5 red. (CCRM-C03-AC-02; CCRM-BR-033)

### Requirement 3: CCRM-REQ-F-032 (business rule)

**Business need (CCRM-C03-N-01):** The system shall act on a card selection only when the filters are valid and exactly one row is marked with 'S' or 'U', rejecting more than one with 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE' and any other code with 'INVALID ACTION CODE', and highlighting the rows at fault.

**As built today:** If the filters are valid and a row carries any code other than 'S', 'U' or blank, then the system shall flag that row in red and show 'INVALID ACTION CODE' unless another message is already set.

#### Acceptance criteria

1. If the filters are valid and a row carries any code other than 'S', 'U' or blank, then the system shall flag that row in red and show 'INVALID ACTION CODE' unless another message is already set. (rules CCRM-BR-034)
2. GIVEN Row 3 selection: X WHEN the card list processes these inputs THEN Row 3 red; message 'INVALID ACTION CODE'. (CCRM-C03-AC-03; CCRM-BR-034)
3. GIVEN Row 4 selection: s WHEN the card list processes these inputs THEN Lower-case is not accepted: row 4 red, 'INVALID ACTION CODE'. (CCRM-C03-AC-04; CCRM-BR-034)

### Requirement 4: CCRM-REQ-F-033 (business rule)

**Business need (CCRM-C03-N-02):** The system shall open the selected card's details for 'S' and the card update for 'U', for that row's account and card number, and remember that the user came from the card list.

**As built today:** When the user presses Enter with 'S' typed against exactly one listed card, the system shall pass that row's account number and card number to the card detail program (COCRDSLC), recording the card list (COCRDLIC, transaction CCLI) as the caller.

#### Acceptance criteria

1. When the user presses Enter with 'S' typed against exactly one listed card, the system shall pass that row's account number and card number to the card detail program (COCRDSLC), recording the card list (COCRDLIC, transaction CCLI) as the caller. (rules CCRM-BR-035, CCRM-BR-034)
2. GIVEN Row 6 selection: S WHEN the card list processes these inputs THEN No error; row 6 is the selected card. (CCRM-C03-AC-05; CCRM-BR-034)

### Requirement 5: CCRM-REQ-F-034 (business rule)

**Business need (CCRM-C03-N-02):** The system shall open the selected card's details for 'S' and the card update for 'U', for that row's account and card number, and remember that the user came from the card list.

**As built today:** When the user presses Enter with 'U' typed against exactly one listed card, the system shall pass that row's account number and card number to the card update program (COCRDUPC), recording the card list (COCRDLIC, transaction CCLI) as the caller.

#### Acceptance criteria

1. When the user presses Enter with 'U' typed against exactly one listed card, the system shall pass that row's account number and card number to the card update program (COCRDUPC), recording the card list (COCRDLIC, transaction CCLI) as the caller. (rules CCRM-BR-036, CCRM-BR-034)
2. GIVEN The card list is shown with valid filters and only the row for account 00000000011, card 4111111111111111 is marked 'U' WHEN The user submits the list THEN The Edit card screen opens for account 00000000011 and card 4111111111111111, with the card list recorded as the caller (CCRM-C03-AC-06; CCRM-BR-036, CCRM-BR-034)
