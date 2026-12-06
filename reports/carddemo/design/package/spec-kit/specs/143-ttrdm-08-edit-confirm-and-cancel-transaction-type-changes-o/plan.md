# Implementation plan: Edit, confirm and cancel transaction type changes on the maintenance screen (TTRDM-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Transaction type (S-TRAN-TYPE-EDIT)

Look up a transaction type by code to change its description or delete it; add it when the code is new.

Prototype: `ui-reference/index.html#/S-TRAN-TYPE-EDIT`. Replaces the legacy screens CTRTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Transaction type | page |  |  |  |  |
| Description | text | Up to 50 characters | Required: 'Transaction Desc must be supplied.' Letters, digits and spaces only: 'Transaction Desc can have numbers or alphabets only.' Unchanged: 'No change detected with respect to database values.' |  | TTRDM-REQ-F-094, TTRDM-REQ-F-096 |
| Save | button | Saves the change, or adds the type when the code is new; enabled only when validated changes await saving or the code was not found |  |  |  |

Also in its journeys, with nothing of this capability: Transaction types (S-TRAN-TYPE-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- TTRDM-BR-114 Route request by key and update state: an exit key.

## Data model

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

## Design notes

- TTRDM-BR-102: Model the maintenance screen as an explicit state machine (search, shown, not found, new entry, changes not OK, awaiting confirmation, saved, save failed, delete pending, deleted, delete failed); the default submit action normalises and validates the entered values and returns the next state with the values to display.
- TTRDM-BR-103: Same handler as the default submit: exit, delete, add/save and cancel are their own endpoints or actions, and every other submission goes through one validate-and-transition operation.

## Decision tables

#### Code and description shown by maintenance step

| Maintenance step | Code and description shown | Rule |
|---|---|---|
| first entry | Blank |  |
| no record fetched (after first display) | Empty, ready for a new code |  |
| 'E', 'N', 'L', 'F', 'X', 'R' or 'C' | As the operator entered them | TTRDM-BR-118 |
| 'S', '9', '7', '6' or 'B' (pending update cancelled) | As last read from the database, typed changes discarded | TTRDM-BR-119 |
| any other step (in practice '8') | As originally fetched | TTRDM-BR-120 |

#### F12 by maintenance step

| Maintenance step when F12 pressed | Result | Rule |
|---|---|---|
| 'S', 'X' or 'R' | Return to empty search screen |  |
| 'N' | Update cancelled; 'Update was cancelled'; stored values restored; 'Update transaction type details shown.' | TTRDM-BR-113 |
| '9' | Delete cancelled; 'Delete was cancelled'; empty search screen with 'Enter transaction type to be maintained' | TTRDM-BR-114 |
| 'E' | **Gap:** No rule says what F12 does while changes are not OK. | |
| '8' | **Gap:** No rule says what F12 does after a delete blocked by dependent records. | |

#### Entered changes compared with fetched values

| Entered code and description match fetched (ignoring case and surrounding spaces) | Description blank or '*' | Result | Rule |
|---|---|---|---|
| yes | - | 'No change detected with respect to values fetched.'; no save offered; step unchanged | TTRDM-BR-105 |
| no | yes | 'Transaction Desc must be supplied.'; description red with '*'; step 'E' | TTRDM-BR-107 |
| no | no | Treated as a change; description validated before offering F5 save | TTRDM-BR-106 |
| no | no | **Gap:** No rule states any description check beyond 'must be supplied' before the step moves to awaiting confirmation ('N'). | |

