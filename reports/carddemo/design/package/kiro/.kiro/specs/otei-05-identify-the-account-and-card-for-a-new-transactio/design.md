# Design: Identify the account and card for a new transaction (OTEI-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Ties every new transaction to a real account and card. The user enters an account ID or a card number, and the system looks up the other in the card cross-reference. A transaction must never be added for an account or card that is not in the cross-reference, or when the lookup fails.

Runs as online. Journeys: J15.

## Screens and components

### Add transaction (S-TRANSACTION-ADD)

Enter a new transaction for an account or card, check every field, confirm and save it; copy the last transaction to save typing.

Prototype: `ui-reference/index.html#/S-TRANSACTION-ADD`. Replaces the legacy screens COTRN2A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Account ID | text | 11 digits; fill this or the card number | 'Account or Card Number must be entered...'; 'Account ID must be Numeric...'; 'Account ID NOT found...'. |  | OTEI-REQ-F-042, OTEI-REQ-F-043, OTEI-REQ-F-045 |
| Card number | text | 16 digits; used when Account ID is blank | 'Card Number must be Numeric...'; 'Card Number NOT found...'. |  | OTEI-REQ-F-047, OTEI-REQ-F-049 |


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
| OTEI-BR-042 | Require account or card number | business rule | WHEN neither an account ID nor a card number is entered, THE Transaction Entry function SHALL reject the entry with 'Account or Card Number must be entered...' and put the cursor on Account ID. | medium | app/cbl/COTRN02C.cbl:193-230, app/cbl/COTRN02C.cbl:516-534 |
| OTEI-BR-043 | Validate account ID and derive card | business rule | WHEN the operator enters an Account ID that is not numeric, THE Add Transaction screen SHALL reject the entry with 'Account ID must be Numeric...' and add nothing. | high | app/cbl/COTRN02C.cbl:193-230, app/cbl/COTRN02C.cbl:576-604, app/cbl/COTRN02C.cbl:609-637, app/cbl/COTRN02C.cbl:516-534 |
| OTEI-BR-044 | Validate account ID and derive card | business rule | WHEN the operator enters a numeric Account ID, THE Add Transaction screen SHALL look the account up in the card cross-reference by account (CXACAIX), put the linked card number in the Card Number field (replacing any card number typed) and record that card on the new transaction. | high | app/cbl/COTRN02C.cbl:193-230, app/cbl/COTRN02C.cbl:576-604, app/cbl/COTRN02C.cbl:609-637, app/cbl/COTRN02C.cbl:516-534 |
| OTEI-BR-045 | Look up card by account ID | business rule | WHEN the entered Account ID is not in the card cross-reference, THE Add Transaction screen SHALL reject the entry with 'Account ID NOT found...' and add nothing. | high | app/cbl/COTRN02C.cbl:193-230, app/cbl/COTRN02C.cbl:576-604, app/cbl/COTRN02C.cbl:609-637, app/cbl/COTRN02C.cbl:516-534 |
| OTEI-BR-046 | Look up card by account ID | error handling | WHEN looking up the Account ID in the card cross-reference fails for any reason other than not found, THE Add Transaction screen SHALL show 'Unable to lookup Acct in XREF AIX file...', log the response codes and add nothing. | high | app/cbl/COTRN02C.cbl:193-230, app/cbl/COTRN02C.cbl:576-604, app/cbl/COTRN02C.cbl:609-637, app/cbl/COTRN02C.cbl:516-534 |
| OTEI-BR-047 | Validate card number and derive account | business rule | WHEN the Account ID is blank and the operator enters a Card Number that is not numeric, THE Add Transaction screen SHALL reject the entry with 'Card Number must be Numeric...' and add nothing. | high | app/cbl/COTRN02C.cbl:193-230, app/cbl/COTRN02C.cbl:576-604, app/cbl/COTRN02C.cbl:609-637, app/cbl/COTRN02C.cbl:516-534 |
| OTEI-BR-048 | Validate card number and derive account | business rule | WHEN the Account ID is blank and the operator enters a numeric Card Number, THE Add Transaction screen SHALL look the card up in the card cross-reference (CCXREF), fill in the Account ID linked to it, and record the entered card on the new transaction. | high | app/cbl/COTRN02C.cbl:193-230, app/cbl/COTRN02C.cbl:576-604, app/cbl/COTRN02C.cbl:609-637, app/cbl/COTRN02C.cbl:516-534 |
| OTEI-BR-049 | Look up account by card number | business rule | WHEN the entered Card Number is not in the card cross-reference, THE Add Transaction screen SHALL reject the entry with 'Card Number NOT found...' and add nothing. | high | app/cbl/COTRN02C.cbl:193-230, app/cbl/COTRN02C.cbl:576-604, app/cbl/COTRN02C.cbl:609-637, app/cbl/COTRN02C.cbl:516-534 |
| OTEI-BR-050 | Look up account by card number | error handling | WHEN looking up the Card Number in the card cross-reference fails for any reason other than not found, THE Add Transaction screen SHALL show 'Unable to lookup Card # in XREF file...', log the response codes and add nothing. | high | app/cbl/COTRN02C.cbl:193-230, app/cbl/COTRN02C.cbl:576-604, app/cbl/COTRN02C.cbl:609-637, app/cbl/COTRN02C.cbl:516-534 |

### Worked examples

- OTEI-BR-042: Account ID = (blank); Card Number = (blank) → Nothing is added; the message 'Account or Card Number must be entered...' is shown.
- OTEI-BR-043: Account ID = ABC12345678 → 'Account ID must be Numeric...' is shown and no transaction is added
- OTEI-BR-044: Account ID = 00000000001; Card Number = (blank); Card linked to account in cross-reference = 4111111111111111 → Card Number shows 4111111111111111 and the transaction is recorded against that card
- OTEI-BR-044: Account ID = 00000000001; Card Number = 5555555555554444; Card linked to account in cross-reference = 4111111111111111 → The typed card number is replaced by 4111111111111111 without any warning
- OTEI-BR-045: Account ID = 99999999999; Account in cross-reference = no → 'Account ID NOT found...' is shown and no transaction is added
- OTEI-BR-046: Account ID = 00000000001; Cross-reference by account file = closed → 'Unable to lookup Acct in XREF AIX file...' is shown and no transaction is added
- OTEI-BR-047: Account ID = (blank); Card Number = 4111-1111-1111 → 'Card Number must be Numeric...' is shown and no transaction is added
- OTEI-BR-048: Account ID = (blank); Card Number = 4111111111111111; Account linked to card in cross-reference = 00000000001 → Account ID shows 00000000001 and the transaction is recorded against card 4111111111111111
- OTEI-BR-049: Account ID = (blank); Card Number = 9999999999999999; Card in cross-reference = no → 'Card Number NOT found...' is shown and no transaction is added
- OTEI-BR-050: Account ID = (blank); Card Number = 4111111111111111; Card cross-reference file = unavailable → 'Unable to lookup Card # in XREF file...' is shown and no transaction is added

## Decision tables

#### Account and card check on a new transaction

| Account ID | Card Number | Card cross-reference lookup | Entry result | Rule |
|---|---|---|---|---|
| blank | blank | - | Reject: 'Account or Card Number must be entered...' | OTEI-BR-042 |
| not numeric | any | - | Reject: 'Account ID must be Numeric...' | OTEI-BR-043 |
| numeric | any | found (by account, CXACAIX) | Fill linked card number, replacing any typed; record card on transaction | OTEI-BR-044 |
| numeric | any | not found (by account) | Reject: 'Account ID NOT found...' | OTEI-BR-045 |
| numeric | any | other failure (by account) | Show 'Unable to lookup Acct in XREF AIX file...'; log response codes | OTEI-BR-046 |
| blank | not numeric | - | Reject: 'Card Number must be Numeric...' | OTEI-BR-047 |
| blank | numeric | found (by card, CCXREF) | Fill linked Account ID; record entered card on transaction | OTEI-BR-048 |
| blank | numeric | not found (by card) | Reject: 'Card Number NOT found...' | OTEI-BR-049 |
| blank | numeric | other failure (by card) | Show 'Unable to lookup Card # in XREF file...'; log response codes | OTEI-BR-050 |


## Design notes

None.

## Open questions

- DEF-017: Is this intended? When both an Account ID and a Card Number are entered, the account wins: the typed card number is overwritten with the card that the cross-reference links to the account, and nothing checks that the typed card belongs to that account. If an account has more than one card, the account path always takes the one card that the alternate-index read returns. (Subject-matter expert) On OTEI-BR-044, OTEI-BR-046, OTEI-BR-048, OTEI-BR-050.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (10 in all).