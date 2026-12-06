# Select a card from the list to view or update (CCRM-C03)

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

## Screens and components

### Cards (S-CARD-LIST)

Filter cards by account and/or card number, page through them and view or edit one from its row.

Prototype: `ui-reference/index.html#/S-CARD-LIST`. Replaces the legacy screens CCRDLIA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| View | button | Row action; replaces typing S, one row at a time | No action code is typed, so 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE' and 'INVALID ACTION CODE' cannot arise; row actions are offered only while the filters are valid. | S-CARD-VIEW | CCRM-REQ-F-030, CCRM-REQ-F-031, CCRM-REQ-F-032, CCRM-REQ-F-033 |
| Edit | button | Row action; replaces typing U |  | S-CARD-EDIT | CCRM-REQ-F-034 |

Also in its journeys, with nothing of this capability: Card details (S-CARD-VIEW), Edit card (S-CARD-EDIT).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CCRM-BR-035 Selected card routes to detail view (S) or update (U) with its account and card number: session plumbing.
- CCRM-BR-036 Selected card routes to detail view (S) or update (U) with its account and card number: session plumbing.

## Data models

#### CVACT02Y

File record of COCRDLIC. Source: `app/cpy/CVACT02Y.cpy`.

Record `CARD-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| CARD-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| CARD-CVV-CD |  | 9(03) | unsigned integer, 3 digits (zoned decimal) | int | INTEGER |  |
| CARD-EMBOSSED-NAME |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CARD-EXPIRAION-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CARD-ACTIVE-STATUS |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| FILLER |  | X(59) | text, 59 characters | string | VARCHAR(59) |  |

- COCOM01Y (working storage of COCRDLIC): see data-contracts.md.
- COTTL01Y (working storage of COCRDLIC): see data-contracts.md.
- CSDAT01Y (working storage of COCRDLIC): see data-contracts.md.
- CSMSG01Y (working storage of COCRDLIC): see data-contracts.md.
- CSSTRPFY (working storage of COCRDLIC): see data-contracts.md.
- CSUSR01Y (working storage of COCRDLIC): see data-contracts.md.
- CVCRD01Y (working storage of COCRDLIC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CCRM-BR-032 | Reject multiple row selections | business rule | WHEN either filter is in error, THE card list SHALL skip checking the row selection codes. | high | app/cbl/COCRDLIC.cbl:1073-1117, app/cbl/COCRDLIC.cbl:72-88, app/cbl/COCRDLIC.cbl:118-126, app/cbl/COCRDLIC.cbl:748-831 |
| CCRM-BR-033 | Reject multiple row selections | business rule | WHEN the filters are valid and more than one row carries 'S' or 'U', THE card list SHALL reject the request with 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE' and show every selected row in red. | high | app/cbl/COCRDLIC.cbl:1073-1117, app/cbl/COCRDLIC.cbl:72-88, app/cbl/COCRDLIC.cbl:118-126, app/cbl/COCRDLIC.cbl:748-831 |
| CCRM-BR-034 | Validate each row action code | business rule | WHEN the filters are valid and a row carries any code other than 'S', 'U' or blank, THE card list SHALL flag that row in red and show 'INVALID ACTION CODE' unless another message is already set; a single 'S' or 'U' row is taken as the selected card. | high | app/cbl/COCRDLIC.cbl:1073-1117, app/cbl/COCRDLIC.cbl:72-88, app/cbl/COCRDLIC.cbl:118-126, app/cbl/COCRDLIC.cbl:748-831 |
| CCRM-BR-035 | Selected card routes to detail view (S) or update (U) with its account and card number | legacy interaction | WHEN the user presses Enter with 'S' typed against exactly one listed card, THE card list SHALL pass that row's account number and card number to the card detail program (COCRDSLC), recording the card list (COCRDLIC, transaction CCLI) as the caller. | medium | app/cbl/COCRDLIC.cbl:515-569, app/cbl/COCRDLIC.cbl:1073-1117, app/cbl/COCRDLIC.cbl:195-210, app/cbl/COCRDLIC.cbl:419-421 |
| CCRM-BR-036 | Selected card routes to detail view (S) or update (U) with its account and card number | legacy interaction | WHEN the user presses Enter with 'U' typed against exactly one listed card, THE card list SHALL pass that row's account number and card number to the card update program (COCRDUPC), recording the card list (COCRDLIC, transaction CCLI) as the caller. | medium | app/cbl/COCRDLIC.cbl:515-569, app/cbl/COCRDLIC.cbl:1073-1117, app/cbl/COCRDLIC.cbl:195-210, app/cbl/COCRDLIC.cbl:419-421 |

### Worked examples

- CCRM-BR-032: Account filter = 0000012345A; Row 3 selection = X → Only the account filter message is shown; row 3 is not flagged.
- CCRM-BR-033: Row 2 selection = S; Row 5 selection = U → Message 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE'; rows 2 and 5 red.
- CCRM-BR-034: Row 3 selection = X → Row 3 red; message 'INVALID ACTION CODE'.
- CCRM-BR-034: Row 4 selection = s → Lower-case is not accepted: row 4 red, 'INVALID ACTION CODE'.
- CCRM-BR-034: Row 6 selection = S → No error; row 6 is the selected card.
- CCRM-BR-035: row 4 = account 00000000005 / card 4111111111110004; row 4 action = S; key pressed = Enter → Card detail opens for account 00000000005, card 4111111111110004
- CCRM-BR-036: row 4 = account 00000000005 / card 4111111111110004; row 4 action = U; key pressed = Enter → Card update opens for account 00000000005, card 4111111111110004
- CCRM-BR-036: row 2 action = S; row 5 action = U → No transfer; 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE' is shown

## Decision tables

#### Row selection on the card list

| Filters valid | Rows marked 'S' or 'U' | Any row with a code other than 'S', 'U' or blank | Selection result | Rule |
|---|---|---|---|---|
| no | any | any | Row selection codes not checked | CCRM-BR-032 |
| yes | more than one | any | Rejected with 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE'; every selected row in red | CCRM-BR-033 |
| yes | any | yes | Offending row in red; 'INVALID ACTION CODE' unless another message is already set | CCRM-BR-034 |
| yes | exactly one 'S' (Enter) | no | Account and card number passed to card detail (COCRDSLC) with the card list as caller | CCRM-BR-035 |
| yes | exactly one 'U' (Enter) | no | Account and card number passed to card update (COCRDUPC) with the card list as caller | CCRM-BR-036 |
| yes | none | no | Current page re-read and displayed |  |
| yes | exactly one 'S' or 'U' | yes | **Gap:** R25 says a single 'S' or 'U' row is taken as the selected card, but does not say whether the transfer to detail or update still happens while another row is flagged 'INVALID ACTION CODE'. | |
| yes | exactly one 'S' or 'U' (with PF7 or PF8 rather than Enter) | no | **Gap:** The rules do not say whether a paging key or the selection takes precedence when both are given on the same submission. | |


## Design notes

None.

## Open questions

- SME-097: On the card list screen, PF3 goes back to the main menu only when the session started from the card list function. Otherwise it restarts the list at the first page. Should the new system keep this difference? (Product owner) On CCRM-BR-033, CCRM-BR-034.
- SME-098: The card list has two end-of-data messages: 'NO MORE RECORDS (CARDDAT) TO SHOW' and 'NO MORE RECORDS TO SHOW'. Should the new system use one message, without the internal file name? (Product owner) On CCRM-BR-033, CCRM-BR-034.
- SME-099: While paging through the card list, what should the user see when a read fails, for example when the first backward read fails? (Application team) On CCRM-BR-033, CCRM-BR-034.
- SME-100: When a user selects a card in the list with 'S' (view) or 'U' (update), what data must be passed to the view or update screen, and under what conditions does the transfer happen? (Application team) On CCRM-BR-033, CCRM-BR-034.
- DEF-041: Is this intended? Row 1 is handled differently from rows 2–7: when flagged it does not get the cursor, and it carries a '*' placeholder for a blank flagged row, which can never happen because blank rows are never flagged. (Subject-matter expert) On CCRM-BR-033, CCRM-BR-034.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (6 in all).
