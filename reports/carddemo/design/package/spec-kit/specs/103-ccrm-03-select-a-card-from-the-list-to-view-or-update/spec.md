# Feature specification: Select a card from the list to view or update

**Feature:** CCRM-C03 · Credit Card Record Management · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CCRM-C03)

As a staff user, I want to mark one card in the list with S or U, so that I can open its details or update it.

Lets staff mark one card in the list with 'S' to view its details or 'U' to update it, and opens the right screen for that card. It must act on exactly one valid selection: never on two marked rows, an unknown code, or a lower-case code, and never while a filter is in error.

**Acceptance scenarios:**

1. **Given** Account filter: 0000012345A; Row 3 selection: X, **when** the card list processes these inputs, **then** Only the account filter message is shown; row 3 is not flagged. (CCRM-C03-AC-01)
2. **Given** Row 2 selection: S; Row 5 selection: U, **when** the card list processes these inputs, **then** Message 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE'; rows 2 and 5 red. (CCRM-C03-AC-02)
3. **Given** Row 3 selection: X, **when** the card list processes these inputs, **then** Row 3 red; message 'INVALID ACTION CODE'. (CCRM-C03-AC-03)
4. **Given** Row 4 selection: s, **when** the card list processes these inputs, **then** Lower-case is not accepted: row 4 red, 'INVALID ACTION CODE'. (CCRM-C03-AC-04)
5. **Given** Row 6 selection: S, **when** the card list processes these inputs, **then** No error; row 6 is the selected card. (CCRM-C03-AC-05)
6. **Given** The card list is shown with valid filters and only the row for account 00000000011, card 4111111111111111 is marked 'U', **when** The user submits the list, **then** The Edit card screen opens for account 00000000011 and card 4111111111111111, with the card list recorded as the caller (CCRM-C03-AC-06)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C03-N-01**: The system shall act on a card selection only when the filters are valid and exactly one row is marked with 'S' or 'U', rejecting more than one with 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE' and any other code with 'INVALID ACTION CODE', and highlighting the rows at fault. (restates CCRM-REQ-F-030, CCRM-REQ-F-031, CCRM-REQ-F-032)
- **CCRM-C03-N-02**: The system shall open the selected card's details for 'S' and the card update for 'U', for that row's account and card number, and remember that the user came from the card list. (restates CCRM-REQ-F-033, CCRM-REQ-F-034)

## Requirements

### Functional requirements

- **CCRM-REQ-F-030** (business rule): The system shall act on a card selection only when the filters are valid and exactly one row is marked with 'S' or 'U', rejecting more than one with 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE' and any other code with 'INVALID ACTION CODE', and highlighting the rows at fault. *As built today:* When either filter is in error, the system shall skip checking the row selection codes. Rules: CCRM-BR-032.
- **CCRM-REQ-F-031** (business rule): The system shall act on a card selection only when the filters are valid and exactly one row is marked with 'S' or 'U', rejecting more than one with 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE' and any other code with 'INVALID ACTION CODE', and highlighting the rows at fault. *As built today:* If the filters are valid and more than one row carries 'S' or 'U', then the system shall reject the request with 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE' and show every selected row in red. Rules: CCRM-BR-033.
- **CCRM-REQ-F-032** (business rule): The system shall act on a card selection only when the filters are valid and exactly one row is marked with 'S' or 'U', rejecting more than one with 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE' and any other code with 'INVALID ACTION CODE', and highlighting the rows at fault. *As built today:* If the filters are valid and a row carries any code other than 'S', 'U' or blank, then the system shall flag that row in red and show 'INVALID ACTION CODE' unless another message is already set. Rules: CCRM-BR-034.
- **CCRM-REQ-F-033** (business rule): The system shall open the selected card's details for 'S' and the card update for 'U', for that row's account and card number, and remember that the user came from the card list. *As built today:* When the user presses Enter with 'S' typed against exactly one listed card, the system shall pass that row's account number and card number to the card detail program (COCRDSLC), recording the card list (COCRDLIC, transaction CCLI) as the caller. Rules: CCRM-BR-035, CCRM-BR-034.
- **CCRM-REQ-F-034** (business rule): The system shall open the selected card's details for 'S' and the card update for 'U', for that row's account and card number, and remember that the user came from the card list. *As built today:* When the user presses Enter with 'U' typed against exactly one listed card, the system shall pass that row's account number and card number to the card update program (COCRDUPC), recording the card list (COCRDLIC, transaction CCLI) as the caller. Rules: CCRM-BR-036, CCRM-BR-034.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CCRM-BR-032 | Reject multiple row selections | business rule | WHEN either filter is in error, THE card list SHALL skip checking the row selection codes. | high | app/cbl/COCRDLIC.cbl:1073-1117, app/cbl/COCRDLIC.cbl:72-88, app/cbl/COCRDLIC.cbl:118-126, app/cbl/COCRDLIC.cbl:748-831 |
| CCRM-BR-033 | Reject multiple row selections | business rule | WHEN the filters are valid and more than one row carries 'S' or 'U', THE card list SHALL reject the request with 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE' and show every selected row in red. | high | app/cbl/COCRDLIC.cbl:1073-1117, app/cbl/COCRDLIC.cbl:72-88, app/cbl/COCRDLIC.cbl:118-126, app/cbl/COCRDLIC.cbl:748-831 |
| CCRM-BR-034 | Validate each row action code | business rule | WHEN the filters are valid and a row carries any code other than 'S', 'U' or blank, THE card list SHALL flag that row in red and show 'INVALID ACTION CODE' unless another message is already set; a single 'S' or 'U' row is taken as the selected card. | high | app/cbl/COCRDLIC.cbl:1073-1117, app/cbl/COCRDLIC.cbl:72-88, app/cbl/COCRDLIC.cbl:118-126, app/cbl/COCRDLIC.cbl:748-831 |
| CCRM-BR-035 | Selected card routes to detail view (S) or update (U) with its account and card number | legacy interaction | WHEN the user presses Enter with 'S' typed against exactly one listed card, THE card list SHALL pass that row's account number and card number to the card detail program (COCRDSLC), recording the card list (COCRDLIC, transaction CCLI) as the caller. | medium | app/cbl/COCRDLIC.cbl:515-569, app/cbl/COCRDLIC.cbl:1073-1117, app/cbl/COCRDLIC.cbl:195-210, app/cbl/COCRDLIC.cbl:419-421 |
| CCRM-BR-036 | Selected card routes to detail view (S) or update (U) with its account and card number | legacy interaction | WHEN the user presses Enter with 'U' typed against exactly one listed card, THE card list SHALL pass that row's account number and card number to the card update program (COCRDUPC), recording the card list (COCRDLIC, transaction CCLI) as the caller. | medium | app/cbl/COCRDLIC.cbl:515-569, app/cbl/COCRDLIC.cbl:1073-1117, app/cbl/COCRDLIC.cbl:195-210, app/cbl/COCRDLIC.cbl:419-421 |

### Key entities

- CVACT02Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CVCRD01Y (working storage)

### Needs clarification

- SME-097: On the card list screen, PF3 goes back to the main menu only when the session started from the card list function. Otherwise it restarts the list at the first page. Should the new system keep this difference? (Product owner) On CCRM-BR-033, CCRM-BR-034.
- SME-098: The card list has two end-of-data messages: 'NO MORE RECORDS (CARDDAT) TO SHOW' and 'NO MORE RECORDS TO SHOW'. Should the new system use one message, without the internal file name? (Product owner) On CCRM-BR-033, CCRM-BR-034.
- SME-099: While paging through the card list, what should the user see when a read fails, for example when the first backward read fails? (Application team) On CCRM-BR-033, CCRM-BR-034.
- SME-100: When a user selects a card in the list with 'S' (view) or 'U' (update), what data must be passed to the view or update screen, and under what conditions does the transfer happen? (Application team) On CCRM-BR-033, CCRM-BR-034.
- DEF-041: Is this intended? Row 1 is handled differently from rows 2–7: when flagged it does not get the cursor, and it carries a '*' placeholder for a blank flagged row, which can never happen because blank rows are never flagged. (Subject-matter expert) On CCRM-BR-033, CCRM-BR-034.

### Decision table gaps

- Row selection on the card list: R25 says a single 'S' or 'U' row is taken as the selected card, but does not say whether the transfer to detail or update still happens while another row is flagged 'INVALID ACTION CODE'.
- Row selection on the card list: The rules do not say whether a paging key or the selection takes precedence when both are given on the same submission.
