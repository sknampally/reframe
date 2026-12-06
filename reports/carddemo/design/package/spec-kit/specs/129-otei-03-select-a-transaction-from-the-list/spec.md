# Feature specification: Select a transaction from the list

**Feature:** OTEI-C03 · Online Transaction Entry and Inquiry · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (OTEI-C03)

As a card operations user, I want to mark a transaction on the list with 'S', so that I can open its details.

Lets a user pick one transaction on the list by marking it 'S' and open its details. Only the first marked row counts, and any code other than 'S' is rejected with a clear message. It must never open a transaction the user did not select.

**Acceptance scenarios:**

1. **Given** Row 3 selection: 'S'; Row 3 Tran ID: 0000000000000123; Row 7 selection: 'S', **when** the Transaction List processes these inputs, **then** Only row 3 is used: transaction 0000000000000123 is the selected one; the mark on row 7 is ignored. (OTEI-C03-AC-01)
2. **Given** Selection codes on rows 1-10: (all blank); Key: Enter, **when** the Transaction List processes these inputs, **then** No transaction is selected; the list is rebuilt from the search point. (OTEI-C03-AC-02)
3. **Given** Row 3 selection: 's'; Row 3 Tran ID: 0000000000000123, **when** the Transaction List processes these inputs, **then** The user is taken to the Transaction View screen (COTRN01C) for transaction 0000000000000123. (OTEI-C03-AC-03)
4. **Given** Row 1 selection: 'S'; Row 1 Tran ID: 0000000000000001, **when** the Transaction List processes these inputs, **then** The Transaction View screen opens for transaction 0000000000000001, and returning from it goes back to the Transaction List. (OTEI-C03-AC-04)
5. **Given** Row 3 selection: 'X'; Row 3 Tran ID: 0000000000000123, **when** the Transaction List processes these inputs, **then** The message 'Invalid selection. Valid value is S' is shown and the list is shown again; no detail screen opens. (OTEI-C03-AC-05)
6. **Given** Row 9 selection: 'S'; Row 9 Tran ID: (blank – page has only 8 transactions), **when** the Transaction List processes these inputs, **then** Nothing is selected; the list is redisplayed with no message about the selection. (OTEI-C03-AC-06)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **OTEI-C03-N-01**: The system shall open the details of the transaction the user marks with 'S' (upper or lower case), taking only the first marked row when several are marked. (restates OTEI-REQ-F-025, OTEI-REQ-F-027)
- **OTEI-C03-N-02**: The system shall reject any selection code other than 'S' with 'Invalid selection. Valid value is S' and show the list again. (restates OTEI-REQ-F-028)
- **OTEI-C03-N-03**: The system shall open no transaction details when no row is marked or the marked row is empty, and simply show the list again. (restates OTEI-REQ-F-026, OTEI-REQ-F-029)

## Requirements

### Functional requirements

- **OTEI-REQ-F-025** (business rule): The system shall open the details of the transaction the user marks with 'S' (upper or lower case), taking only the first marked row when several are marked. *As built today:* When the user presses Enter on the Transaction List with selection codes typed next to one or more of the ten rows, the system shall take the code and Tran ID only from the first marked row, top to bottom, and ignore marks on any later rows. Rules: OTEI-BR-025.
- **OTEI-REQ-F-026** (design note): The system shall open no transaction details when no row is marked or the marked row is empty, and simply show the list again. *As built today:* When the user presses Enter and none of the ten rows has a selection code entered, the system shall record that no transaction is selected, clearing the selection code and selected ID, and open no transaction detail. Rules: OTEI-BR-026.
- **OTEI-REQ-F-027** (business rule): The system shall open the details of the transaction the user marks with 'S' (upper or lower case), taking only the first marked row when several are marked. *As built today:* When the first marked row carries the code 'S' or 's' and has a Tran ID, the system shall pass that Tran ID to the Transaction View program (COTRN01C) as a fresh entry (context 0), recording this screen (transaction CT00, program COTRN00C) as where the user came from. Rules: OTEI-BR-027.
- **OTEI-REQ-F-028** (business rule): The system shall reject any selection code other than 'S' with 'Invalid selection. Valid value is S' and show the list again. *As built today:* If the first marked row carries any code other than 'S' or 's' and has a Tran ID, then the system shall show the message 'Invalid selection. Valid value is S', place the cursor on the Tran ID search field, and display the list again from the start of the search. Rules: OTEI-BR-028.
- **OTEI-REQ-F-029** (business rule): The system shall open no transaction details when no row is marked or the marked row is empty, and simply show the list again. *As built today:* When the first marked row has no Tran ID, the system shall neither open a detail screen nor show the invalid-selection message, and shall simply display the list again. Rules: OTEI-BR-029.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| OTEI-BR-025 | Capture selection from first list row | business rule | WHEN the user presses Enter on the Transaction List with selection codes typed next to one or more of the ten rows, THE Transaction List SHALL take the code and Tran ID only from the first marked row, top to bottom, and ignore marks on any later rows. | high | app/cbl/COTRN00C.cbl:146-182, app/cbl/COTRN00C.cbl:183-204, app/cbl/COTRN00C.cbl:36-37, app/cbl/COTRN00C.cbl:221-229 |
| OTEI-BR-026 | Clear selection when no row marked | design note | WHEN the user presses Enter and none of the ten rows has a selection code entered, THE Transaction List SHALL record that no transaction is selected (selection code and selected ID cleared) and open no transaction detail. | medium | app/cbl/COTRN00C.cbl:148-184 |
| OTEI-BR-027 | Open details for selected transaction | business rule | WHEN the first marked row carries the code 'S' or 's' and has a Tran ID, THE Transaction List SHALL pass that Tran ID to the Transaction View program (COTRN01C) as a fresh entry (context 0), recording this screen (transaction CT00, program COTRN00C) as where the user came from. | high | app/cbl/COTRN00C.cbl:146-182, app/cbl/COTRN00C.cbl:183-204, app/cbl/COTRN00C.cbl:36-37, app/cbl/COTRN00C.cbl:221-229 |
| OTEI-BR-028 | Reject invalid selection code | business rule | WHEN the first marked row carries any code other than 'S' or 's' and has a Tran ID, THE Transaction List SHALL show the message 'Invalid selection. Valid value is S', place the cursor on the Tran ID search field, and display the list again from the start of the search. | high | app/cbl/COTRN00C.cbl:146-182, app/cbl/COTRN00C.cbl:183-204, app/cbl/COTRN00C.cbl:36-37, app/cbl/COTRN00C.cbl:221-229 |
| OTEI-BR-029 | Select one transaction for detail view (S only) | business rule | WHEN the first marked row has no Tran ID (an empty row on the page), THE Transaction List SHALL neither open a detail screen nor show the invalid-selection message, and SHALL simply display the list again. | high | app/cbl/COTRN00C.cbl:146-182, app/cbl/COTRN00C.cbl:183-204, app/cbl/COTRN00C.cbl:36-37, app/cbl/COTRN00C.cbl:221-229 |

### Key entities

- CVTRA05Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)

### Needs clarification

- SME-170: When the user selects a transaction from the list to view its details, which screen should open? (Business analyst) On OTEI-BR-026, OTEI-BR-025, OTEI-BR-027, OTEI-BR-028.
- DEF-045: Is this intended? An invalid selection does not stop processing: the error flag is not set, so the list is re-read from the search start (page 1), not the page the user was on. The 'Invalid selection' message can be overwritten by 'You have reached the bottom of the page...' when the file ends before a full page. The commented-out lines show that an earlier version stopped and redisplayed the screen at this point. (Subject-matter expert) On OTEI-BR-025, OTEI-BR-027, OTEI-BR-028, OTEI-BR-029.

### Decision table gaps

None.
