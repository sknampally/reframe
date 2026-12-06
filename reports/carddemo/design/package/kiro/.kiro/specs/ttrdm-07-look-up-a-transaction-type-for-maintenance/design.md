# Design: Look up a transaction type for maintenance (TTRDM-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

On the transaction type maintenance screen, an administrator enters a transaction type code. The code is checked and then looked up, so the type can be viewed, changed, added or deleted. The screen must never look up a missing, non-numeric or zero code, and it must start from a clean search after finished or cancelled work.

Runs as online. Journeys: J17.

## Screens and components

### Transaction type (S-TRAN-TYPE-EDIT)

Look up a transaction type by code to change its description or delete it; add it when the code is new.

Prototype: `ui-reference/index.html#/S-TRAN-TYPE-EDIT`. Replaces the legacy screens CTRTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Transaction type | page |  |  |  | TTRDM-REQ-F-075, TTRDM-REQ-F-076 |
| Type code | text | 1–2 digits, stored as two digits; read-only once a type is loaded | Required: 'Tran Type code must be supplied.' Digits only: 'Tran Type code must be numeric.' Not zero: 'Tran Type code must not be zero.' |  | TTRDM-REQ-F-081, TTRDM-REQ-F-082, TTRDM-REQ-F-083, TTRDM-REQ-F-084 |
| Cancel | button | Drops the pending change or delete and shows the stored values |  |  | TTRDM-REQ-F-079 |

Also in its journeys, with nothing of this capability: Transaction types (S-TRAN-TYPE-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- TTRDM-BR-086 Show initial search screen: an unsupported key.
- TTRDM-BR-087 Show initial search screen: an exit key.

## Data models

#### CSMSG02Y

File record of COTRTUPC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters | string | VARCHAR(4) |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters | string | VARCHAR(8) |  |
| ABEND-REASON |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| ABEND-MSG |  | X(72) | text, 72 characters | string | VARCHAR(72) |  |

#### TRANSACTION_TYPE

Table of COTRTUPC. Source: `app/app-transaction-type-db2/ddl/TRNTYPE.ddl`.

Table `TRANSACTION_TYPE`:

| Column | Key | Declared as | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TR_TYPE | primary | CHAR(2) NOT NULL | text, 2 characters | string | VARCHAR(2) |  |
| TR_DESCRIPTION |  | VARCHAR(50) NOT NULL | text, 50 characters | string | VARCHAR(50) |  |

Host variables: copybook DCLTRTYP, declared as the table is.
Also defined in: `app/app-transaction-type-db2/ctl/DB2CREAT.ctl`.

#### TRANSACTION_TYPE_CATEGORY

Table of COTRTUPC. Source: `app/app-transaction-type-db2/ddl/TRNTYCAT.ddl`.

Table `TRANSACTION_TYPE_CATEGORY`:

| Column | Key | Declared as | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRC_TYPE_CODE | primary | CHAR(2) NOT NULL | text, 2 characters | string | VARCHAR(2) |  |
| TRC_TYPE_CATEGORY | primary | CHAR(4) NOT NULL | text, 4 characters | string | VARCHAR(4) |  |
| TRC_CAT_DATA |  | VARCHAR(50) NOT NULL | text, 50 characters | string | VARCHAR(50) |  |

Host variables: copybook DCLTRCAT, declared as the table is.
Also defined in: `app/app-transaction-type-db2/ctl/DB2CREAT.ctl`.

- COCOM01Y (working storage of COTRTUPC): see data-contracts.md.
- COTTL01Y (working storage of COTRTUPC): see data-contracts.md.
- CSDAT01Y (working storage of COTRTUPC): see data-contracts.md.
- CSMSG01Y (working storage of COTRTUPC): see data-contracts.md.
- CSSETATY (working storage of COTRTUPC): see data-contracts.md.
- CSSTRPFY (working storage of COTRTUPC): see data-contracts.md.
- CSUSR01Y (working storage of COTRTUPC): see data-contracts.md.
- CSUTLDWY (working storage of COTRTUPC): see data-contracts.md.
- CVCRD01Y (working storage of COTRTUPC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-083 | Show initial search screen | formatting | WHEN a user arrives from the admin menu (COADM01C) or the transaction type list (COTRTLIC) and has not yet used this screen, THE Transaction Type Maintenance SHALL clear any earlier maintenance context and show an empty search screen with the prompt 'Enter transaction type to be maintained', then wait for input. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:465-478, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1142-1143, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1213-1215 |
| TTRDM-BR-084 | Prompt for search key on first entry | formatting | WHEN the user first enters Transaction Type Maintenance or is returned to a fresh start, THE Transaction Type Maintenance screen SHALL show the information message 'Enter transaction type to be maintained'. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1210-1215, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:147-148, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:465-478 |
| TTRDM-BR-085 | Leave values unpopulated on first entry | formatting | WHEN the screen is shown on first entry, THE Transaction Type Maintenance screen SHALL leave the code and description blank; on later screens it SHALL choose the values to show from the current maintenance step. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1140-1170, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1110-1111 |
| TTRDM-BR-086 | Show initial search screen | legacy interaction | WHEN the previous screen reported a save result ('C' committed, 'L' or 'F' failed), a delete result ('7' done, '6' failed), or a cancelled add of a type with no stored record ('B'), THE Transaction Type Maintenance SHALL treat the next key other than F3 as a fresh start and show the empty search screen, ignoring anything typed. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:465-478, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1142-1143, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1213-1215 |
| TTRDM-BR-087 | Show initial search screen | legacy interaction | WHEN the user presses F12 while viewing a record ('S'), while being offered to add a type that was not found ('X'), or while entering a new type ('R'), THE Transaction Type Maintenance SHALL return to the empty search screen. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:465-478, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1142-1143, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1213-1215 |
| TTRDM-BR-088 | Treat asterisk or blank entries as not supplied | design note | WHEN the entered transaction type code or description is '*' or blank, THE Transaction Type Maintenance SHALL treat that value as not supplied; otherwise it SHALL keep the entered value with leading and trailing spaces removed. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:663-684 |
| TTRDM-BR-089 | Reject missing transaction type code | business rule | WHEN the user submits the Transaction Type maintenance screen (transaction CTTU) with the type code blank or '*', THE screen SHALL reject the entry with 'Tran Type code must be supplied.' (unless an earlier message is already pending), skip the lookup and stay waiting for a search code. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:667-673, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:712-737, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:820-842, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:907-973 |
| TTRDM-BR-090 | Reject non-numeric transaction type code | business rule | WHEN the type code entered is not a number, THE Transaction Type maintenance screen SHALL reject it with 'Tran Type code must be numeric.' (unless an earlier message is pending), skip the lookup and stay waiting for a search code. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:667-673, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:712-737, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:820-842, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:907-973 |
| TTRDM-BR-091 | Reject zero transaction type code | business rule | WHEN the type code entered is numeric but equal to zero, THE Transaction Type maintenance screen SHALL reject it with 'Tran Type code must not be zero.' (unless an earlier message is pending), skip the lookup and stay waiting for a search code. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:667-673, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:712-737, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:820-842, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:907-973 |
| TTRDM-BR-092 | Edit and normalize transaction type code | business rule | WHEN the type code entered is supplied, numeric and not zero, THE Transaction Type maintenance screen SHALL accept it, store it as two digits with a leading zero where needed, and look up that code in the transaction type table. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:667-673, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:712-737, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:820-842, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:907-973 |
| TTRDM-BR-093 | Transaction type code must be a non-zero number, stored as two digits with a leading zero | formatting | WHEN the type code fails a check, THE Transaction Type maintenance screen SHALL show the code field in red, and when the code was blank on a repeat submission SHALL show a red '*' in it, with the cursor on the code. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:667-673, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:712-737, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:820-842, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:907-973 |
| TTRDM-BR-094 | Validate transaction type search key | business rule | WHEN the screen is adding a new type (state 'R') or waiting for the user to confirm saved changes (state 'N'), THE Transaction Type maintenance screen SHALL not check the type code again. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:667-673, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:712-737, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:820-842, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:907-973 |
| TTRDM-BR-095 | Validate search key outcomes | historical artifact | THE Transaction Type maintenance screen SHALL never show the message 'No input received' for a blank code, nor keep the 'invalid search keys' state ('K') for a bad code: the 'must be supplied.' message is always already set, and the 'K' state is overwritten at once by 'details not fetched'. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:667-673, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:712-737, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:820-842, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:907-973 |
| TTRDM-BR-096 | Handle resubmitted not-found search key | business rule | WHEN the last lookup found no record ('X') and the operator presses Enter again with the same code, THE Transaction Type Maintenance SHALL skip the input checks, treat the code as valid and look it up in the table again, showing the record if now found or the add prompt if still not found. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:698-710, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:984-997, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:503-508 |
| TTRDM-BR-097 | Accept repeated not-found key | business rule | WHEN a type code that was just reported as not found is sent again unchanged with Enter, THE Transaction Type Maintenance SHALL skip re-checking the code and look it up in the database again, showing the record if it now exists or again offering 'Press F05 to add. F12 to cancel'. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:698-710, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:654-658, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:984-997, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:503-508 |
| TTRDM-BR-098 | Skip restaging unchanged not-found key | design note | WHEN the last lookup found no record ('X'), F5 was not pressed and the entered code equals the code already held, THE Transaction Type Maintenance SHALL keep the code and description it already holds instead of taking them again from the screen. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:652-661 |
| TTRDM-BR-099 | Prompt for search key when none fetched | formatting | WHEN no transaction type is currently fetched, including after a blank or invalid code was entered or a delete was cancelled, THE Transaction Type Maintenance SHALL show the information line 'Enter transaction type to be maintained'. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1213-1218, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:720-731, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:296-301, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1000-1002 |
| TTRDM-BR-100 | Blank the code when details not fetched | formatting | WHEN the screen is shown again waiting for a new search (no record fetched, after the first display), THE Transaction Type Maintenance screen SHALL show the type code and description empty so a new code can be entered. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1142-1148, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1176-1179, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1111, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1000-1002 |
| TTRDM-BR-101 | Prompt for search key on shown or reset details | formatting | WHEN a looked-up transaction type is shown (state 'S'), or a new entry with no stored record has just been cancelled (state 'B'), THE Transaction Type Maintenance SHALL show the information line 'Enter transaction type to be maintained'. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1213-1225, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:147-148, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:984-997, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1003-1005 |

### Worked examples

- TTRDM-BR-083: coming from = admin menu option 6 'Transaction Type Maintenance (Db2) ' → An empty search screen appears with 'Enter transaction type to be maintained'.
- TTRDM-BR-084: coming from = admin menu (COADM01C) → The screen shows 'Enter transaction type to be maintained'.
- TTRDM-BR-085: Arrival = from admin menu option 6 → Code and description are blank and the message is 'Enter transaction type to be maintained'
- TTRDM-BR-086: previous message = 'Delete successful.'; key = Enter; typed type code = '05' → The empty search screen is shown; '05' is not looked up.
- TTRDM-BR-086: previous message = 'Changes committed to database'; key = F3 → The user leaves the screen as usual.
- TTRDM-BR-087: screen message = 'Press F05 to add. F12 to cancel'; key = F12 → The empty search screen with 'Enter transaction type to be maintained' is shown.
- TTRDM-BR-092: Tran Type code = '1' → Code becomes '01' and type '01' is looked up
- TTRDM-BR-092: Tran Type code = '12' → Code stays '12' and type '12' is looked up
- TTRDM-BR-093: Tran Type code = (blank), second submission → The code field shows a red '*'
- TTRDM-BR-093: Tran Type code = 'AB' → The code field is shown in red
- TTRDM-BR-094: Screen state = adding a new type ('R'); Tran Type code = '07' → The code is not checked again; the program goes on to check the description
- TTRDM-BR-096: Step = 'X' for code '09'; Key = Enter; Entered code = 09 → Code '09' is looked up again; still missing gives 'Press F05 to add. F12 to cancel'
- TTRDM-BR-097: previous result = type '07' not found; typed type code = '07'; key = Enter → Type '07' is read again; if still absent the screen shows 'Press F05 to add. F12 to cancel'.
- TTRDM-BR-098: Step = 'X' for code '09'; Key = Enter; Entered code = 09 → The held values for '09' are kept and not re-read from the screen
- TTRDM-BR-099: Step = 'Delete this record ? Press F4 to confirm'; Key pressed = F12 → Message 'Delete was cancelled' with the information line 'Enter transaction type to be maintained'.
- TTRDM-BR-100: action = F12 on 'Delete this record ? Press F4 to confirm' → The type code and description fields are empty and 'Enter transaction type to be maintained' is shown.
- TTRDM-BR-101: Code searched = '42' (not found, new entry); Key pressed at save confirmation = F12 → Message 'Update was cancelled' with the information line 'Enter transaction type to be maintained'.

## Decision tables

#### Transaction type code check

| Code supplied (not blank or '*') | Code numeric | Code equal to zero | Result | Rule |
|---|---|---|---|---|
| no | - | - | Rejected: 'Tran Type code must be supplied.'; no lookup | TTRDM-BR-089 |
| yes | no | - | Rejected: 'Tran Type code must be numeric.'; no lookup | TTRDM-BR-090 |
| yes | yes | yes | Rejected: 'Tran Type code must not be zero.'; no lookup | TTRDM-BR-091 |
| yes | yes | no | Accepted, stored as two digits with leading zero, looked up | TTRDM-BR-092 |


## Design notes

- TTRDM-BR-088: Normalise input at the API boundary: trim the code and description, and map '*' or blank to absent before validation, shared with the list screen's normalisation.
- TTRDM-BR-098: When a not-found code is resubmitted unchanged, the service keeps the code and description held from the previous request instead of re-reading them from the form; with a stateless API this just means the request carries the same code and the lookup is repeated.

## Open questions

- SME-195: When a transaction type is edited and the description is missing or contains characters other than letters and numbers, what message should the operator see? (Business analyst) On TTRDM-BR-096, TTRDM-BR-088, TTRDM-BR-098, TTRDM-BR-089, TTRDM-BR-090, TTRDM-BR-091, TTRDM-BR-092, TTRDM-BR-094, TTRDM-BR-095.
- SME-196: On the transaction type maintenance screen, two change outcomes ('L' and 'F') are both labelled only as "changes failed". What different business situations do they represent, and should the new system tell them apart? (Business analyst) On TTRDM-BR-096, TTRDM-BR-088, TTRDM-BR-098, TTRDM-BR-089, TTRDM-BR-090, TTRDM-BR-091, TTRDM-BR-092, TTRDM-BR-094, TTRDM-BR-095.
- SME-197: When looking up a transaction type fails for a reason other than "found" or "not found" (for example, a system error), what should the operator see and be able to do? (Business analyst) On TTRDM-BR-101, TTRDM-BR-099, TTRDM-BR-085, TTRDM-BR-087, TTRDM-BR-084, TTRDM-BR-100.
- DEF-029: Is this intended? The numeric check uses NUMVAL, which accepts a sign or decimal point, so an entry such as '-1' or '1.' passes and is stored as '01'. The 'No input received' message and the 'K' (invalid search keys) state can never take effect. (Subject-matter expert) On TTRDM-BR-089, TTRDM-BR-090, TTRDM-BR-091, TTRDM-BR-092, TTRDM-BR-094, TTRDM-BR-093, TTRDM-BR-095.
- DEF-139: Is this intended? After a successful lookup the info line asks the user to enter a transaction type, although the code field is protected and the declared message 'Selected transaction type shown above' is never used; the card-update screen shows its found message in the same state. (Subject-matter expert) On TTRDM-BR-101.
- DEF-141: Is this intended? The invalid-search-key state is set and immediately overwritten by 'not fetched' in the same field, so every branch testing it is dead; the screen still shows the right prompt. (Subject-matter expert) On TTRDM-BR-099.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (20 in all).