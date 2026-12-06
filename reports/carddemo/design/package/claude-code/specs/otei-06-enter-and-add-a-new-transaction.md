# Enter and add a new transaction (OTEI-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Online Transaction Entry and Inquiry · runs as online · risk high

## Introduction

The add-transaction flow: the user enters a new card transaction (or copies the most recent one as a starting point), the system checks it, and it is stored only after the user confirms with 'Y'. The new transaction gets the next transaction ID. It must never store an unchecked or unconfirmed entry, or a transaction whose ID already exists.

**User story:** As a card operations user, I want to enter, check and confirm a new card transaction online, so that the transaction master is kept current with real-time entries.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **OTEI-C06-N-01**: The system shall open the add-transaction screen empty, ready for the account ID. (restates OTEI-REQ-F-051)
- **OTEI-C06-N-02**: The system shall check the account or card and every transaction field before it looks at the confirmation. (restates OTEI-REQ-F-052, OTEI-REQ-F-053)
- **OTEI-C06-N-03**: The system shall store a checked transaction only when the user confirms with 'Y' or 'y'; 'N', 'n' or blank shall store nothing and ask 'Confirm to add this transaction...', and any other value shall store nothing and show 'Invalid value. Valid values are (Y/N)...'. (restates OTEI-REQ-F-054, OTEI-REQ-F-055, OTEI-REQ-F-056)
- **OTEI-C06-N-04**: The system shall give each confirmed transaction the next transaction ID (the highest existing ID plus one), and shall never overwrite an existing transaction, showing 'Tran ID already exist...' if the ID is already taken. (restates OTEI-REQ-F-057, OTEI-REQ-F-058)
- **OTEI-C06-N-05**: The system shall let the user copy the most recent transaction's details into the entry as a starting point, once the account or card is valid. (restates OTEI-REQ-F-059)
- **OTEI-C06-N-06**: The system shall let the user clear the whole entry without adding anything. (restates OTEI-REQ-F-060)

## Requirements

### Requirement 1: OTEI-REQ-F-051 (legacy interaction)

**Business need (OTEI-C06-N-01):** The system shall open the add-transaction screen empty, ready for the account ID.

**As built today:** When the add-transaction function is entered for the first time in a session, the system shall show the Transaction Entry screen empty with the cursor on the Account ID field.

#### Acceptance criteria

1. When the add-transaction function is entered for the first time in a session, the system shall show the Transaction Entry screen empty with the cursor on the Account ID field. (rules OTEI-BR-051)
2. GIVEN a signed-on user on the main menu WHEN the user opens Add transaction THEN every field is empty and focus is on the Account ID field (OTEI-C06-AC-11; OTEI-BR-051)

### Requirement 2: OTEI-REQ-F-052 (business rule)

**Business need (OTEI-C06-N-02):** The system shall check the account or card and every transaction field before it looks at the confirmation.

**As built today:** When the operator presses Enter on the add-transaction screen, the system shall check the account or card and all transaction fields before looking at the confirmation.

#### Acceptance criteria

1. When the operator presses Enter on the add-transaction screen, the system shall check the account or card and all transaction fields before looking at the confirmation. (rules OTEI-BR-052)
2. GIVEN key: Enter; Card Number: (blank); Account ID: (blank); Confirm: Y WHEN the Transaction Entry function processes these inputs THEN Nothing is added; 'Account or Card Number must be entered...' is shown. (OTEI-C06-AC-01; OTEI-BR-052) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: OTEI-REQ-F-053 (business rule)

**Business need (OTEI-C06-N-02):** The system shall check the account or card and every transaction field before it looks at the confirmation.

**As built today:** When type code, category code, source, description, amount, original date, processing date, merchant ID, merchant name, merchant city and merchant ZIP are all filled in, the system shall go on to check that the codes are numeric and that the amount and dates have the right format.

#### Acceptance criteria

1. When type code, category code, source, description, amount, original date, processing date, merchant ID, merchant name, merchant city and merchant ZIP are all filled in, the system shall go on to check that the codes are numeric and that the amount and dates have the right format. (rules OTEI-BR-053)
2. GIVEN all eleven detail fields: filled in; Type CD: AB WHEN the Transaction Entry function processes these inputs THEN The required-field check passes, and the next check rejects the entry with 'Type CD must be Numeric...'. (OTEI-C06-AC-02; OTEI-BR-053)

### Requirement 4: OTEI-REQ-F-054 (business rule)

**Business need (OTEI-C06-N-03):** The system shall store a checked transaction only when the user confirms with 'Y' or 'y'; 'N', 'n' or blank shall store nothing and ask 'Confirm to add this transaction...', and any other value shall store nothing and show 'Invalid value. Valid values are (Y/N)...'.

**As built today:** When all checks pass and the confirmation is 'Y' or 'y', the system shall add the transaction.

#### Acceptance criteria

1. When all checks pass and the confirmation is 'Y' or 'y', the system shall add the transaction. (rules OTEI-BR-054)
2. GIVEN a valid account and all transaction fields valid, with Confirm 'y' WHEN the user submits the entry THEN the transaction is added (OTEI-C06-AC-12; OTEI-BR-054)

### Requirement 5: OTEI-REQ-F-055 (business rule)

**Business need (OTEI-C06-N-03):** The system shall store a checked transaction only when the user confirms with 'Y' or 'y'; 'N', 'n' or blank shall store nothing and ask 'Confirm to add this transaction...', and any other value shall store nothing and show 'Invalid value. Valid values are (Y/N)...'.

**As built today:** When all checks pass and the confirmation is 'N', 'n' or blank, the system shall not add the transaction and shall show 'Confirm to add this transaction...' with the cursor on Confirm.

#### Acceptance criteria

1. When all checks pass and the confirmation is 'N', 'n' or blank, the system shall not add the transaction and shall show 'Confirm to add this transaction...' with the cursor on Confirm. (rules OTEI-BR-055)
2. GIVEN all fields: valid; Confirm: (blank) WHEN the Transaction Entry function processes these inputs THEN Nothing is added; 'Confirm to add this transaction...' is shown. (OTEI-C06-AC-03; OTEI-BR-055) *Legacy interaction: cursor, (Y/N). The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: OTEI-REQ-F-056 (business rule)

**Business need (OTEI-C06-N-03):** The system shall store a checked transaction only when the user confirms with 'Y' or 'y'; 'N', 'n' or blank shall store nothing and ask 'Confirm to add this transaction...', and any other value shall store nothing and show 'Invalid value. Valid values are (Y/N)...'.

**As built today:** If every entry check passes and the Confirm field holds anything other than 'Y', 'y', 'N', 'n' or blank, then the system shall write nothing and show 'Invalid value. Valid values are (Y/N)...' with the cursor on the Confirm field.

#### Acceptance criteria

1. If every entry check passes and the Confirm field holds anything other than 'Y', 'y', 'N', 'n' or blank, then the system shall write nothing and show 'Invalid value. Valid values are (Y/N)...' with the cursor on the Confirm field. (rules OTEI-BR-056, OTEI-BR-055)
2. GIVEN all fields: valid; Confirm: X WHEN the Transaction Entry function processes these inputs THEN Nothing is added; 'Invalid value. Valid values are (Y/N)...' is shown. (OTEI-C06-AC-04; OTEI-BR-055) *Legacy interaction: cursor, (Y/N). The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN All fields: valid; Confirm: 'X' WHEN the Transaction Add screen processes these inputs THEN 'Invalid value. Valid values are (Y/N)...' is shown; nothing is written (OTEI-C06-AC-05; OTEI-BR-056) *Legacy interaction: (Y/N), cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: OTEI-REQ-F-057 (business rule)

**Business need (OTEI-C06-N-04):** The system shall give each confirmed transaction the next transaction ID (the highest existing ID plus one), and shall never overwrite an existing transaction, showing 'Tran ID already exist...' if the ID is already taken.

**As built today:** When a validated transaction entry is confirmed, the system shall assign the new transaction ID as the highest existing ID plus one, build the transaction record from the entered data and store it.

#### Acceptance criteria

1. When a validated transaction entry is confirmed, the system shall assign the new transaction ID as the highest existing ID plus one, build the transaction record from the entered data and store it. (rules OTEI-BR-057)
2. GIVEN Highest existing transaction ID: 0000000000000500; Confirm: 'Y'; Amount: -00000025.00; Card Number: 4111111111111111 WHEN the Transaction Creation processes these inputs THEN A transaction with ID 0000000000000501 is written for card 4111111111111111 with amount -25.00, and 'Transaction added successfully. ' is shown (OTEI-C06-AC-06; OTEI-BR-057)
3. GIVEN Confirm: 'N' WHEN the Transaction Creation processes these inputs THEN No transaction is created; the message 'Confirm to add this transaction...' is shown (OTEI-C06-AC-07; OTEI-BR-057)

### Requirement 8: OTEI-REQ-F-058 (error handling)

**Business need (OTEI-C06-N-04):** The system shall give each confirmed transaction the next transaction ID (the highest existing ID plus one), and shall never overwrite an existing transaction, showing 'Tran ID already exist...' if the ID is already taken.

**As built today:** If writing a confirmed new transaction finds that its transaction ID already exists in the transaction file, then the system shall not add it, shall show 'Tran ID already exist...' and shall put the cursor on Account ID.

#### Acceptance criteria

1. If writing a confirmed new transaction finds that its transaction ID already exists in the transaction file, then the system shall not add it, shall show 'Tran ID already exist...' and shall put the cursor on Account ID. (rules OTEI-BR-058)
2. GIVEN Confirm: Y; new transaction ID (highest + 1): 0000000000001234; transaction file: already holds 0000000000001234 (added by another user at the same moment) WHEN the Transaction Entry function processes these inputs THEN Nothing is written; the message 'Tran ID already exist...' is shown. (OTEI-C06-AC-08; OTEI-BR-058) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 9: OTEI-REQ-F-059 (business rule)

**Business need (OTEI-C06-N-05):** The system shall let the user copy the most recent transaction's details into the entry as a starting point, once the account or card is valid.

**As built today:** When the operator presses PF5 on the add-transaction screen, the system shall validate the account or card, copy the most recent transaction's details into the entry fields when no error is flagged, and then process the entry.

#### Acceptance criteria

1. When the operator presses PF5 on the add-transaction screen, the system shall validate the account or card, copy the most recent transaction's details into the entry fields when no error is flagged, and then process the entry. (rules OTEI-BR-059)
2. GIVEN Account ID: (blank); Card Number: (blank); Key pressed: PF5 WHEN the Transaction Entry Controller processes these inputs THEN Nothing is copied; the message 'Account or Card Number must be entered...' is shown (OTEI-C06-AC-09; OTEI-BR-059) *Legacy interaction: PF5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 10: OTEI-REQ-F-060 (formatting)

**Business need (OTEI-C06-N-06):** The system shall let the user clear the whole entry without adding anything.

**As built today:** When the operator presses PF4 on the add-transaction screen, the system shall blank the account, card and all transaction fields and redisplay the screen with the cursor on Account ID, without adding anything.

#### Acceptance criteria

1. When the operator presses PF4 on the add-transaction screen, the system shall blank the account, card and all transaction fields and redisplay the screen with the cursor on Account ID, without adding anything. (rules OTEI-BR-060)
2. GIVEN key: PF4; Account ID: 00000000001; Amount: +00000050.00 WHEN the Transaction Entry function processes these inputs THEN The screen comes back with every field blank and nothing is written. (OTEI-C06-AC-10; OTEI-BR-060) *Legacy interaction: PF4, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

## Screens and components

### Add transaction (S-TRANSACTION-ADD)

Enter a new transaction for an account or card, check every field, confirm and save it; copy the last transaction to save typing.

Prototype: `ui-reference/index.html#/S-TRANSACTION-ADD`. Replaces the legacy screens COTRN2A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Add transaction | page |  |  |  | OTEI-REQ-F-051 |
| New transaction | form |  | All detail fields are required and checked in tab order; the first error gets focus and all errors are listed above the form. |  | OTEI-REQ-F-052, OTEI-REQ-F-053 |
| Add transaction | button | Checks every field, then asks to confirm |  |  | OTEI-REQ-F-054, OTEI-REQ-F-057 |
| Confirm new transaction | dialog | 'You are about to add this transaction. Please confirm' with account, card, amount and merchant; Add / Go back | Nothing is written until Add is chosen (legacy 'Confirm to add this transaction...', 'Invalid value. Valid values are (Y/N)...'). |  | OTEI-REQ-F-055, OTEI-REQ-F-056 |
| Copy last transaction | button | Fills the form from the last transaction of the entered account or card |  |  | OTEI-REQ-F-059 |
| Clear form | button |  |  |  | OTEI-REQ-F-060 |
| Result | message | Success with the new transaction ID, or the error to fix |  |  | OTEI-REQ-F-058 |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- OTEI-BR-051 Start transaction entry on first display: session plumbing.

## Data models

#### CVACT03Y

File record of COTRN02C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVTRA05Y

File record of COTRN02C. Source: `app/cpy/CVTRA05Y.cpy`.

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

- COCOM01Y (working storage of COTRN02C): see data-contracts.md.
- COTTL01Y (working storage of COTRN02C): see data-contracts.md.
- CSDAT01Y (working storage of COTRN02C): see data-contracts.md.
- CSMSG01Y (working storage of COTRN02C): see data-contracts.md.
- CVACT01Y (working storage of COTRN02C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| OTEI-BR-051 | Start transaction entry on first display | legacy interaction | WHEN the add-transaction function is entered for the first time in a session (not a re-entry), THE Transaction Entry screen SHALL be shown empty with the cursor on the Account ID field. | medium | app/cbl/COTRN02C.cbl:115-130, app/cbl/COTRN02C.cbl:60-80, app/cbl/COMEN01C.cbl:175-187, app/cpy/COCOM01Y.cpy:19-45 |
| OTEI-BR-052 | Process entry on Enter key | business rule | WHEN the operator presses Enter on the add-transaction screen, THE Transaction Entry function SHALL check the account or card and all transaction fields before looking at the confirmation. | medium | app/cbl/COTRN02C.cbl:131-135, app/cbl/COTRN02C.cbl:164-188 |
| OTEI-BR-053 | Proceed when all mandatory fields supplied | business rule | WHEN type code, category code, source, description, amount, original date, processing date, merchant ID, merchant name, merchant city and merchant ZIP are all filled in, THE Transaction Entry function SHALL go on to check that the codes are numeric and that the amount and dates have the right format. | medium | app/cbl/COTRN02C.cbl:251-337 |
| OTEI-BR-054 | Process entry on Enter key | business rule | WHEN all checks pass and the confirmation is 'Y' or 'y', THE Transaction Entry function SHALL add the transaction. | medium | app/cbl/COTRN02C.cbl:131-135, app/cbl/COTRN02C.cbl:164-188 |
| OTEI-BR-055 | Process entry on Enter key | business rule | WHEN all checks pass and the confirmation is 'N', 'n' or blank, THE Transaction Entry function SHALL not add the transaction and SHALL show 'Confirm to add this transaction...' with the cursor on Confirm; any other confirmation value SHALL show 'Invalid value. Valid values are (Y/N)...'. | medium | app/cbl/COTRN02C.cbl:131-135, app/cbl/COTRN02C.cbl:164-188 |
| OTEI-BR-056 | Reject invalid confirmation value | business rule | WHEN every entry check passes and the Confirm field holds anything other than 'Y', 'y', 'N', 'n' or blank, THE Transaction Add screen SHALL write nothing and show 'Invalid value. Valid values are (Y/N)...' with the cursor on the Confirm field. | medium | app/cbl/COTRN02C.cbl:182-188 |
| OTEI-BR-057 | Assign next ID and build transaction | business rule | WHEN a validated transaction entry is confirmed, THE Transaction Creation SHALL assign the new transaction ID as the highest existing ID plus one, build the transaction record from the entered data and store it | medium | app/cbl/COTRN02C.cbl:442,444-466, app/cbl/COTRN02C.cbl:442-451 |
| OTEI-BR-058 | Reject duplicate transaction ID | error handling | WHEN writing a confirmed new transaction finds that its transaction ID already exists in the transaction file, THE Transaction Entry function SHALL not add it, SHALL show 'Tran ID already exist...' and SHALL put the cursor on Account ID. | medium | app/cbl/COTRN02C.cbl:713-741, app/cbl/COTRN02C.cbl:442-451 |
| OTEI-BR-059 | Copy last transaction data onto screen | business rule | WHEN the operator presses PF5 on the add-transaction screen, THE Transaction Entry Controller SHALL validate the account or card, copy the most recent transaction's details into the entry fields when no error is flagged, then process the entry | medium | app/cbl/COTRN02C.cbl:146-147,471,473,475-478,480-493,495, app/cbl/COTRN02C.cbl:471-495 |
| OTEI-BR-060 | Clear the add-transaction screen | formatting | WHEN the operator presses PF4 on the add-transaction screen, THE Transaction Entry function SHALL blank the account, card and all transaction fields and redisplay the screen with the cursor on Account ID, without adding anything. | medium | app/cbl/COTRN02C.cbl:144-145, app/cbl/COTRN02C.cbl:754-774 |

### Worked examples

- OTEI-BR-051: menu option chosen = 8 'Transaction Add' → The add-transaction screen is shown with all fields blank and the cursor on Account ID.
- OTEI-BR-052: key = Enter; Card Number = (blank); Account ID = (blank); Confirm = Y → Nothing is added; 'Account or Card Number must be entered...' is shown.
- OTEI-BR-053: all eleven detail fields = filled in; Type CD = AB → The required-field check passes, and the next check rejects the entry with 'Type CD must be Numeric...'.
- OTEI-BR-055: all fields = valid; Confirm = (blank) → Nothing is added; 'Confirm to add this transaction...' is shown.
- OTEI-BR-055: all fields = valid; Confirm = X → Nothing is added; 'Invalid value. Valid values are (Y/N)...' is shown.
- OTEI-BR-056: All fields = valid; Confirm = 'X' → 'Invalid value. Valid values are (Y/N)...' is shown; nothing is written
- OTEI-BR-057: Highest existing transaction ID = 0000000000000500; Confirm = 'Y'; Amount = -00000025.00; Card Number = 4111111111111111 → A transaction with ID 0000000000000501 is written for card 4111111111111111 with amount -25.00, and 'Transaction added successfully. ' is shown
- OTEI-BR-057: Confirm = 'N' → No transaction is created; the message 'Confirm to add this transaction...' is shown
- OTEI-BR-058: Confirm = Y; new transaction ID (highest + 1) = 0000000000001234; transaction file = already holds 0000000000001234 (added by another user at the same moment) → Nothing is written; the message 'Tran ID already exist...' is shown.
- OTEI-BR-059: Account ID = (blank); Card Number = (blank); Key pressed = PF5 → Nothing is copied; the message 'Account or Card Number must be entered...' is shown
- OTEI-BR-060: key = PF4; Account ID = 00000000001; Amount = +00000050.00 → The screen comes back with every field blank and nothing is written.

## Decision tables

#### Confirmation of a new transaction on Enter

| Account/card and field checks | Confirm field | Add result | Rule |
|---|---|---|---|
| all pass | 'Y' or 'y' | Add the transaction | OTEI-BR-054 |
| all pass | 'N', 'n' or blank | Not added; show 'Confirm to add this transaction...' | OTEI-BR-055 |
| all pass | any other value | Nothing written; show 'Invalid value. Valid values are (Y/N)...' | OTEI-BR-056 |
| a mandatory transaction field missing | any | **Gap:** R47 only says checking goes on when all mandatory fields are filled; no rule gives the message or cursor position when one is missing. | |
| codes not numeric, or amount or dates in the wrong format | any | **Gap:** R47 says these formats are checked, but no rule states the required formats or the message shown when a check fails. | |


## Design notes

None.

## Open questions

- SME-177: On the add-transaction screen, what should pressing PF3 do, and what should happen when the screen is opened directly, without coming from another screen? (Business analyst) On OTEI-BR-059, OTEI-BR-051, OTEI-BR-055, OTEI-BR-060.
- SME-179: What type and length must a newly generated transaction ID have? (Data architect) On OTEI-BR-057, OTEI-BR-056, OTEI-BR-058.
- SME-180: When saving a new transaction fails for a reason other than a duplicate transaction ID, what message should the user see, and what should the system do? (Business analyst) On OTEI-BR-057, OTEI-BR-056, OTEI-BR-058.
- SME-181: New transactions store the entered origination and processing dates (YYYY-MM-DD) as timestamps. What should the time part of those timestamps be? (Data architect) On OTEI-BR-057, OTEI-BR-056, OTEI-BR-058.
- SME-182: On the add-transaction screen, PF5 copies the details of the last transaction in the whole file. Should it copy the last transaction for the selected account or card instead? (Card operations SME) On OTEI-BR-059.
- SME-183: A new transaction ID is the highest existing ID plus one, or the first ID when the file is empty. Reviewers disagreed on whether this rule is critical to the system's core purpose or costly if wrong. Which is it, and should IDs keep being assigned this way? (Application architect) On OTEI-BR-057.
- DEF-137: Is this intended? The prefill branch copies a 'selected transaction' value (16 characters, a transaction ID in the list programs' layout) into the card number and runs the full add validation. No caller ever fills that value: the menu XCTLs with the base commarea only, which is padded with spaces. The branch looks like it was copied from the transaction list pattern and is dead. (Subject-matter expert) On OTEI-BR-051.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (12 in all).
