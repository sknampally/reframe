# Select a transaction from the list (OTEI-C03)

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

## Screens and components

### Transactions (S-TRANSACTION-LIST)

Browse transactions from an optional starting ID, page through them and open one from its row.

Prototype: `ui-reference/index.html#/S-TRANSACTION-LIST`. Replaces the legacy screens COTRN0A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| View | button | Row action on rows holding a transaction; replaces typing S | No selection letter is typed (legacy 'Invalid selection. Valid value is S'); empty rows have no action. | S-TRANSACTION-VIEW | OTEI-REQ-F-027, OTEI-REQ-F-028, OTEI-REQ-F-029 |

Also in its journeys, with nothing of this capability: Transaction details (S-TRANSACTION-VIEW).

## Data models

#### CVTRA05Y

File record of COTRN00C. Source: `app/cpy/CVTRA05Y.cpy`.

Record `TRAN-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-ID |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| TRAN-TYPE-CD |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| TRAN-CAT-CD |  | 9(04) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER |  |
| TRAN-SOURCE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| TRAN-DESC |  | X(100) | text, 100 characters | string | VARCHAR(100) |  |
| TRAN-AMT |  | S9(09)V99 | signed decimal, 9 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(11,2) |  |
| TRAN-MERCHANT-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| TRAN-MERCHANT-NAME |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| TRAN-MERCHANT-CITY |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| TRAN-MERCHANT-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| TRAN-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| TRAN-ORIG-TS |  | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| TRAN-PROC-TS |  | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| FILLER |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |

- COCOM01Y (working storage of COTRN00C): see data-contracts.md.
- COTTL01Y (working storage of COTRN00C): see data-contracts.md.
- CSDAT01Y (working storage of COTRN00C): see data-contracts.md.
- CSMSG01Y (working storage of COTRN00C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| OTEI-BR-025 | Capture selection from first list row | business rule | WHEN the user presses Enter on the Transaction List with selection codes typed next to one or more of the ten rows, THE Transaction List SHALL take the code and Tran ID only from the first marked row, top to bottom, and ignore marks on any later rows. | high | app/cbl/COTRN00C.cbl:146-182, app/cbl/COTRN00C.cbl:183-204, app/cbl/COTRN00C.cbl:36-37, app/cbl/COTRN00C.cbl:221-229 |
| OTEI-BR-026 | Clear selection when no row marked | design note | WHEN the user presses Enter and none of the ten rows has a selection code entered, THE Transaction List SHALL record that no transaction is selected (selection code and selected ID cleared) and open no transaction detail. | medium | app/cbl/COTRN00C.cbl:148-184 |
| OTEI-BR-027 | Open details for selected transaction | business rule | WHEN the first marked row carries the code 'S' or 's' and has a Tran ID, THE Transaction List SHALL pass that Tran ID to the Transaction View program (COTRN01C) as a fresh entry (context 0), recording this screen (transaction CT00, program COTRN00C) as where the user came from. | high | app/cbl/COTRN00C.cbl:146-182, app/cbl/COTRN00C.cbl:183-204, app/cbl/COTRN00C.cbl:36-37, app/cbl/COTRN00C.cbl:221-229 |
| OTEI-BR-028 | Reject invalid selection code | business rule | WHEN the first marked row carries any code other than 'S' or 's' and has a Tran ID, THE Transaction List SHALL show the message 'Invalid selection. Valid value is S', place the cursor on the Tran ID search field, and display the list again from the start of the search. | high | app/cbl/COTRN00C.cbl:146-182, app/cbl/COTRN00C.cbl:183-204, app/cbl/COTRN00C.cbl:36-37, app/cbl/COTRN00C.cbl:221-229 |
| OTEI-BR-029 | Select one transaction for detail view (S only) | business rule | WHEN the first marked row has no Tran ID (an empty row on the page), THE Transaction List SHALL neither open a detail screen nor show the invalid-selection message, and SHALL simply display the list again. | high | app/cbl/COTRN00C.cbl:146-182, app/cbl/COTRN00C.cbl:183-204, app/cbl/COTRN00C.cbl:36-37, app/cbl/COTRN00C.cbl:221-229 |

### Worked examples

- OTEI-BR-025: Row 3 selection = 'S'; Row 3 Tran ID = 0000000000000123; Row 7 selection = 'S' → Only row 3 is used: transaction 0000000000000123 is the selected one; the mark on row 7 is ignored.
- OTEI-BR-026: Selection codes on rows 1-10 = (all blank); Key = Enter → No transaction is selected; the list is rebuilt from the search point.
- OTEI-BR-027: Row 3 selection = 's'; Row 3 Tran ID = 0000000000000123 → The user is taken to the Transaction View screen (COTRN01C) for transaction 0000000000000123.
- OTEI-BR-027: Row 1 selection = 'S'; Row 1 Tran ID = 0000000000000001 → The Transaction View screen opens for transaction 0000000000000001, and returning from it goes back to the Transaction List.
- OTEI-BR-028: Row 3 selection = 'X'; Row 3 Tran ID = 0000000000000123 → The message 'Invalid selection. Valid value is S' is shown and the list is shown again; no detail screen opens.
- OTEI-BR-029: Row 9 selection = 'S'; Row 9 Tran ID = (blank – page has only 8 transactions) → Nothing is selected; the list is redisplayed with no message about the selection.

## Decision tables

#### Row selection on Enter

| Any row marked | Code on first marked row | First marked row has Tran ID | Selection result | Rule |
|---|---|---|---|---|
| No | - | - | No transaction selected; no detail opened | OTEI-BR-026 |
| Yes | 'S' or 's' | Yes | Open Transaction View (COTRN01C) for that Tran ID | OTEI-BR-027 |
| Yes | other than 'S' or 's' | Yes | Show 'Invalid selection. Valid value is S'; redisplay list | OTEI-BR-028 |
| Yes | any | No | Redisplay list; no detail, no message | OTEI-BR-029 |


## Design notes

- OTEI-BR-026: Each submission of the list carries the selection afresh. When no row is selected the selected transaction ID is cleared, so that no earlier selection is passed on to the details screen.

## Open questions

- SME-170: When the user selects a transaction from the list to view its details, which screen should open? (Business analyst) On OTEI-BR-026, OTEI-BR-025, OTEI-BR-027, OTEI-BR-028.
- DEF-045: Is this intended? An invalid selection does not stop processing: the error flag is not set, so the list is re-read from the search start (page 1), not the page the user was on. The 'Invalid selection' message can be overwritten by 'You have reached the bottom of the page...' when the file ends before a full page. The commented-out lines show that an earlier version stopped and redisplayed the screen at this point. (Subject-matter expert) On OTEI-BR-025, OTEI-BR-027, OTEI-BR-028, OTEI-BR-029.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (6 in all).
