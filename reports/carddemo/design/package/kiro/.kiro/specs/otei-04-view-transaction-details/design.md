# Design: View transaction details (OTEI-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Shows every detail of one card transaction (card, type, category, source, amount, description, dates and merchant), looked up by its 16-digit ID or opened from the transaction list. Staff use it to answer questions about a transaction. It must never show details from another transaction, and it must say clearly when an ID is empty, not on file or cannot be looked up.

Runs as online. Journeys: J14.

## Screens and components

### Transaction details (S-TRANSACTION-VIEW)

Show one transaction in full; look up another by its ID.

Prototype: `ui-reference/index.html#/S-TRANSACTION-VIEW`. Replaces the legacy screens COTRN1A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Transaction details | page |  |  |  | OTEI-REQ-F-030 |
| Transaction ID | search | Pre-filled when opened from the list | Required: 'Tran ID can NOT be empty...'. Unknown: 'Transaction ID NOT found...'; the field keeps focus. |  | OTEI-REQ-F-032, OTEI-REQ-F-036 |
| Look up | button |  |  |  | OTEI-REQ-F-031, OTEI-REQ-F-037 |
| Clear | button |  |  |  | OTEI-REQ-F-038 |
| Transaction ID | display |  |  |  | OTEI-REQ-F-034 |
| Amount | display | Signed, two decimals |  |  | OTEI-REQ-F-035 |
| Back to transactions | link |  |  | S-TRANSACTION-LIST | OTEI-REQ-F-039, OTEI-REQ-F-040 |
| Page message | message | Errors and notices saying what to fix | Only the shortcuts shown act; any other key changes nothing and the page says 'Invalid key pressed. Please see below...'. |  | OTEI-REQ-F-041 |

Also in its journeys, with nothing of this capability: Transactions (S-TRANSACTION-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- OTEI-BR-030 Show preselected transaction on first display: session plumbing.
- OTEI-BR-031 Route operator key on re-entry: session plumbing.
- OTEI-BR-038 Route operator key on re-entry: session plumbing.
- OTEI-BR-039 Transaction View screen navigation keys: an exit key, session plumbing.
- OTEI-BR-040 Transaction View screen navigation keys: an exit key.
- OTEI-BR-041 Reject unsupported key: an unsupported key.

## Data models

#### CVTRA05Y

File record of COTRN01C. Source: `app/cpy/CVTRA05Y.cpy`.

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

- COCOM01Y (working storage of COTRN01C): see data-contracts.md.
- COTTL01Y (working storage of COTRN01C): see data-contracts.md.
- CSDAT01Y (working storage of COTRN01C): see data-contracts.md.
- CSMSG01Y (working storage of COTRN01C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| OTEI-BR-030 | Show preselected transaction on first display | legacy interaction | WHILE caller data is present and the view is being entered for the first time (not a re-entry, `CDEMO-PGM-REENTER`), WHEN a transaction was preselected on a prior screen (`CDEMO-CT01-TRN-SELECTED` is not spaces or low-values), THE Transaction View SHALL load the preselected transaction ID into the entry field, look up and show that transaction, and then display the view screen | medium | app/cbl/COTRN01C.cbl:86,88,91-92,94,97-99,101-109, app/cbl/COTRN01C.cbl:94-109 |
| OTEI-BR-031 | Route operator key on re-entry | legacy interaction | WHEN the user presses Enter on the Transaction View screen, THE Transaction View SHALL look up and display the transaction whose ID was entered. | medium | app/cbl/COTRN01C.cbl:110-114, app/cbl/COTRN01C.cbl:123-124, app/cbl/COTRN01C.cbl:301-326 |
| OTEI-BR-032 | Require transaction ID entry | business rule | IF the transaction ID entry (`TRNIDINI`) is spaces or low-values, THEN THE Transaction Lookup Validation SHALL flag an error, redisplay the screen with the message 'Tran ID can NOT be empty...', and skip the lookup | medium | app/cbl/COTRN01C.cbl:144,146-154,156, app/cbl/COTRN01C.cbl:144-174 |
| OTEI-BR-033 | Retrieve transaction record by ID | business rule | WHEN a transaction ID is entered and Enter is pressed, or the screen is opened with a transaction already selected on the Transaction List, THE Transaction View SHALL clear the detail fields and read the transaction file (TRANSACT) by that 16-character ID. | high | app/cbl/COTRN01C.cbl:99-109, app/cbl/COTRN01C.cbl:144-192, app/cbl/COTRN01C.cbl:267-296, app/cpy/CVTRA05Y.cpy:5 |
| OTEI-BR-034 | Display retrieved transaction details | formatting | WHEN the transaction is found, THE Transaction View SHALL show its transaction ID, card number, type code, category code, source, amount, description, origination and processing timestamps, and merchant ID, name, city and ZIP. | high | app/cbl/COTRN01C.cbl:99-109, app/cbl/COTRN01C.cbl:144-192, app/cbl/COTRN01C.cbl:267-296, app/cpy/CVTRA05Y.cpy:5 |
| OTEI-BR-035 | Transaction amount display format and capacity | formatting | THE Transaction View SHALL show the transaction amount with a leading sign ('+' or '-'), eight whole-number digits with leading zeros, a decimal point and two decimals. | medium | app/cbl/COTRN01C.cbl:49, app/cbl/COTRN01C.cbl:177, app/cbl/COTRN01C.cbl:183, app/cpy/CVTRA05Y.cpy:10 |
| OTEI-BR-036 | Report transaction not found | business rule | WHEN no transaction exists for the entered ID, THE Transaction View SHALL redisplay the screen with the message 'Transaction ID NOT found...', leave the detail fields blank and place the cursor on the Tran ID field. | high | app/cbl/COTRN01C.cbl:99-109, app/cbl/COTRN01C.cbl:144-192, app/cbl/COTRN01C.cbl:267-296, app/cpy/CVTRA05Y.cpy:5 |
| OTEI-BR-037 | Retrieve transaction record by ID | error handling | WHEN the transaction file read fails for any reason other than not found, THE Transaction View SHALL write the response and reason codes to the system log and redisplay the screen with the message 'Unable to lookup Transaction...' and blank detail fields. | high | app/cbl/COTRN01C.cbl:99-109, app/cbl/COTRN01C.cbl:144-192, app/cbl/COTRN01C.cbl:267-296, app/cpy/CVTRA05Y.cpy:5 |
| OTEI-BR-038 | Route operator key on re-entry | legacy interaction | WHEN the user presses PF4 on the Transaction View screen, THE Transaction View SHALL clear the Tran ID, all detail fields and the message and redisplay the screen with the cursor on the Tran ID field. | medium | app/cbl/COTRN01C.cbl:110-114, app/cbl/COTRN01C.cbl:123-124, app/cbl/COTRN01C.cbl:301-326 |
| OTEI-BR-039 | Transaction View screen navigation keys | legacy interaction | WHEN the user presses PF3 on the Transaction View screen, THE Transaction View SHALL return to the program that called it, or to the main menu (COMEN01C) if no caller is recorded, recording itself as the calling program and resetting the program context to zero. | medium | app/cbl/COTRN01C.cbl:94-96, app/cbl/COTRN01C.cbl:115-127, app/cbl/COTRN01C.cbl:197-208 |
| OTEI-BR-040 | Transaction View screen navigation keys | legacy interaction | WHEN the user presses PF5 on the Transaction View screen, THE Transaction View SHALL go to the Transaction List (COTRN00C). | medium | app/cbl/COTRN01C.cbl:94-96, app/cbl/COTRN01C.cbl:115-127, app/cbl/COTRN01C.cbl:197-208 |
| OTEI-BR-041 | Reject unsupported key | legacy interaction | WHEN the user presses any key other than Enter, PF3, PF4 or PF5 on the Transaction View screen, THE Transaction View SHALL redisplay the screen with the message 'Invalid key pressed. Please see below...'. | medium | app/cbl/COTRN01C.cbl:112-131, app/cpy/CSMSG01Y.cpy:20-21 |

### Worked examples

- OTEI-BR-030: Selection on transaction list = S; Selected transaction ID = 0000000000000123; Transaction 0000000000000123 on file = yes → The Transaction View opens with 0000000000000123 in the ID field and shows its card number, type, category, source, amount, description, dates and merchant details.
- OTEI-BR-030: Selection on transaction list = s; Selected transaction ID = 0000000000009999; Transaction 0000000000009999 on file = no → The Transaction View opens with 'Transaction ID NOT found...'.
- OTEI-BR-030: Arrived from = main menu option 7; Selected transaction ID = none → The Transaction View opens with an empty ID field and no transaction shown.
- OTEI-BR-032: Transaction ID (TRNIDINI) = (blank); Key pressed = ENTER → The screen is shown again with the message 'Tran ID can NOT be empty...' and no transaction is looked up
- OTEI-BR-032: Transaction ID (TRNIDINI) = 0000000000000123; Key pressed = ENTER → No error; the transaction is looked up and its details are shown
- OTEI-BR-036: Tran ID = 0000000000000099; Record exists = no → Message 'Transaction ID NOT found...' is shown and all detail fields are blank
- OTEI-BR-037: Tran ID = 0000000000000001; File status = file closed / disabled → Message 'Unable to lookup Transaction...' is shown and 'RESP:… REAS:…' is written to the log
- OTEI-BR-038: Screen = showing transaction 0000000000000001; Key = PF4 → All fields are blank and the cursor is in Tran ID
- OTEI-BR-039: Reached from = main menu (COMEN01C); Key = PF3 → Control returns to COMEN01C
- OTEI-BR-039: Reached from = Transaction List (COTRN00C); Key = PF3 → Control returns to COTRN00C
- OTEI-BR-040: Key = PF5 → Control passes to the Transaction List COTRN00C
- OTEI-BR-041: Key = PF7 → Screen redisplayed with 'Invalid key pressed. Please see below...'

## Decision tables

#### Transaction lookup outcome

| Tran ID entered | Transaction file read result | Screen result | Rule |
|---|---|---|---|
| spaces or low-values | - | Show 'Tran ID can NOT be empty...'; lookup skipped | OTEI-BR-032 |
| entered | found | Show all transaction details | OTEI-BR-034 |
| entered | not found | Show 'Transaction ID NOT found...'; details blank | OTEI-BR-036 |
| entered | other failure | Log response and reason codes; show 'Unable to lookup Transaction...'; details blank | OTEI-BR-037 |

#### Transaction View key handling

| Key pressed | Screen action | Rule |
|---|---|---|
| Enter | Look up and display the entered transaction | OTEI-BR-031 |
| PF3 | Return to calling program, or main menu (COMEN01C) if none | OTEI-BR-039 |
| PF4 | Clear Tran ID, details and message | OTEI-BR-038 |
| PF5 | Go to Transaction List (COTRN00C) | OTEI-BR-040 |
| any other key | Show 'Invalid key pressed. Please see below...' | OTEI-BR-041 |


## Design notes

None.

## Open questions

- SME-174: What should the transaction detail screen do when it is opened directly, without coming from another screen? (Business analyst) On OTEI-BR-032, OTEI-BR-030, OTEI-BR-038, OTEI-BR-041, OTEI-BR-036, OTEI-BR-037, OTEI-BR-034.
- SME-175: On the transaction detail screen, what should pressing PF3 and PF5 each do? (Business analyst) On OTEI-BR-032, OTEI-BR-030, OTEI-BR-038, OTEI-BR-041, OTEI-BR-036, OTEI-BR-037, OTEI-BR-034.
- SME-176: When the transaction detail screen opens without a transaction already chosen, should it just show an empty screen waiting for a transaction ID? (Business analyst) On OTEI-BR-032, OTEI-BR-030, OTEI-BR-038, OTEI-BR-041, OTEI-BR-036, OTEI-BR-037, OTEI-BR-034.
- DEF-047: Is this intended? The view-only lookup reads the transaction with UPDATE, taking an exclusive record lock it never uses (no REWRITE or UNLOCK); the lock is held until the task ends, so concurrent updaters of the same transaction can be blocked. (Subject-matter expert) On OTEI-BR-036, OTEI-BR-037, OTEI-BR-034.
- DEF-158: Is this intended? The stored amount has nine whole-number digits (S9(09)V99) but the display holds only eight, so an amount of 100,000,000.00 or more loses its leading digit on screen (e.g. 123,456,789.00 shows '+23456789.00'). (Subject-matter expert) On OTEI-BR-035.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (12 in all).