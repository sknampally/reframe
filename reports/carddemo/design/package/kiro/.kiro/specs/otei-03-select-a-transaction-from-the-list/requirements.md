# Requirements: Select a transaction from the list (OTEI-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Online Transaction Entry and Inquiry · runs as online · risk low

## Introduction

Lets a user pick one transaction on the list by marking it 'S' and open its details. Only the first marked row counts, and any code other than 'S' is rejected with a clear message. It must never open a transaction the user did not select.

**User story:** As a card operations user, I want to mark a transaction on the list with 'S', so that I can open its details.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **OTEI-C03-N-01**: The system shall open the details of the transaction the user marks with 'S' (upper or lower case), taking only the first marked row when several are marked. (restates OTEI-REQ-F-025, OTEI-REQ-F-027)
- **OTEI-C03-N-02**: The system shall reject any selection code other than 'S' with 'Invalid selection. Valid value is S' and show the list again. (restates OTEI-REQ-F-028)
- **OTEI-C03-N-03**: The system shall open no transaction details when no row is marked or the marked row is empty, and simply show the list again. (restates OTEI-REQ-F-026, OTEI-REQ-F-029)

## Requirements

### Requirement 1: OTEI-REQ-F-025 (business rule)

**Business need (OTEI-C03-N-01):** The system shall open the details of the transaction the user marks with 'S' (upper or lower case), taking only the first marked row when several are marked.

**As built today:** When the user presses Enter on the Transaction List with selection codes typed next to one or more of the ten rows, the system shall take the code and Tran ID only from the first marked row, top to bottom, and ignore marks on any later rows.

#### Acceptance criteria

1. When the user presses Enter on the Transaction List with selection codes typed next to one or more of the ten rows, the system shall take the code and Tran ID only from the first marked row, top to bottom, and ignore marks on any later rows. (rules OTEI-BR-025)
2. GIVEN Row 3 selection: 'S'; Row 3 Tran ID: 0000000000000123; Row 7 selection: 'S' WHEN the Transaction List processes these inputs THEN Only row 3 is used: transaction 0000000000000123 is the selected one; the mark on row 7 is ignored. (OTEI-C03-AC-01; OTEI-BR-025) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: OTEI-REQ-F-026 (design note)

**Business need (OTEI-C03-N-03):** The system shall open no transaction details when no row is marked or the marked row is empty, and simply show the list again.

**As built today:** When the user presses Enter and none of the ten rows has a selection code entered, the system shall record that no transaction is selected, clearing the selection code and selected ID, and open no transaction detail.

#### Acceptance criteria

1. When the user presses Enter and none of the ten rows has a selection code entered, the system shall record that no transaction is selected, clearing the selection code and selected ID, and open no transaction detail. (rules OTEI-BR-026)
2. GIVEN Selection codes on rows 1-10: (all blank); Key: Enter WHEN the Transaction List processes these inputs THEN No transaction is selected; the list is rebuilt from the search point. (OTEI-C03-AC-02; OTEI-BR-026) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: OTEI-REQ-F-027 (business rule)

**Business need (OTEI-C03-N-01):** The system shall open the details of the transaction the user marks with 'S' (upper or lower case), taking only the first marked row when several are marked.

**As built today:** When the first marked row carries the code 'S' or 's' and has a Tran ID, the system shall pass that Tran ID to the Transaction View program (COTRN01C) as a fresh entry (context 0), recording this screen (transaction CT00, program COTRN00C) as where the user came from.

#### Acceptance criteria

1. When the first marked row carries the code 'S' or 's' and has a Tran ID, the system shall pass that Tran ID to the Transaction View program (COTRN01C) as a fresh entry (context 0), recording this screen (transaction CT00, program COTRN00C) as where the user came from. (rules OTEI-BR-027)
2. GIVEN Row 3 selection: 's'; Row 3 Tran ID: 0000000000000123 WHEN the Transaction List processes these inputs THEN The user is taken to the Transaction View screen (COTRN01C) for transaction 0000000000000123. (OTEI-C03-AC-03; OTEI-BR-027)
3. GIVEN Row 1 selection: 'S'; Row 1 Tran ID: 0000000000000001 WHEN the Transaction List processes these inputs THEN The Transaction View screen opens for transaction 0000000000000001, and returning from it goes back to the Transaction List. (OTEI-C03-AC-04; OTEI-BR-027)

### Requirement 4: OTEI-REQ-F-028 (business rule)

**Business need (OTEI-C03-N-02):** The system shall reject any selection code other than 'S' with 'Invalid selection. Valid value is S' and show the list again.

**As built today:** If the first marked row carries any code other than 'S' or 's' and has a Tran ID, then the system shall show the message 'Invalid selection. Valid value is S', place the cursor on the Tran ID search field, and display the list again from the start of the search.

#### Acceptance criteria

1. If the first marked row carries any code other than 'S' or 's' and has a Tran ID, then the system shall show the message 'Invalid selection. Valid value is S', place the cursor on the Tran ID search field, and display the list again from the start of the search. (rules OTEI-BR-028)
2. GIVEN Row 3 selection: 'X'; Row 3 Tran ID: 0000000000000123 WHEN the Transaction List processes these inputs THEN The message 'Invalid selection. Valid value is S' is shown and the list is shown again; no detail screen opens. (OTEI-C03-AC-05; OTEI-BR-028) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: OTEI-REQ-F-029 (business rule)

**Business need (OTEI-C03-N-03):** The system shall open no transaction details when no row is marked or the marked row is empty, and simply show the list again.

**As built today:** When the first marked row has no Tran ID, the system shall neither open a detail screen nor show the invalid-selection message, and shall simply display the list again.

#### Acceptance criteria

1. When the first marked row has no Tran ID, the system shall neither open a detail screen nor show the invalid-selection message, and shall simply display the list again. (rules OTEI-BR-029)
2. GIVEN Row 9 selection: 'S'; Row 9 Tran ID: (blank – page has only 8 transactions) WHEN the Transaction List processes these inputs THEN Nothing is selected; the list is redisplayed with no message about the selection. (OTEI-C03-AC-06; OTEI-BR-029)
