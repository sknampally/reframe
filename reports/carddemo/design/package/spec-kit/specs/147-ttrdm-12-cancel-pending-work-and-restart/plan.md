# Implementation plan: Cancel pending work and restart (TTRDM-C12)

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
| Find | button |  | Unknown code: 'No record found for this key in database'; the page then offers to add it. |  |  |
| Cancel | button | Drops the pending change or delete and shows the stored values |  |  |  |
| Page message | message | Information and errors saying what to fix | Only the actions enabled for the current step work; any other key processes nothing and the page says 'Invalid key pressed'. |  |  |

Also in its journeys, with nothing of this capability: Transaction types (S-TRAN-TYPE-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- TTRDM-BR-140 Cancel pending change or delete: an exit key.
- TTRDM-BR-143 Cancel pending change or delete: an exit key.
- TTRDM-BR-144 Restart after completed or cancelled work: an exit key.
- TTRDM-BR-146 Restart after completed or cancelled work: an unsupported key.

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

None.

## Decision tables

#### Effect of F12 by current step

| Current state | Transaction type stored in table | Entered code marked valid | F12 effect | Rule |
|---|---|---|---|---|
| 'N' (changes await confirmation) | Yes | Yes | Changes discarded, 'Update was cancelled', stored code and description redisplayed, description open for editing | TTRDM-BR-140 |
| 'N' (changes await confirmation) | Yes | Yes | Pending action discarded, transaction type re-read and shown as held (state 'S') | TTRDM-BR-141 |
| 'N' (changes await confirmation) | No | any | 'Update was cancelled', fields cleared, prompt 'Enter transaction type to be maintained' | TTRDM-BR-142 |
| 'N' (changes await confirmation) | any | No | 'Update was cancelled' (state 'B') | TTRDM-BR-145 |
| '9' (delete confirmation) | Yes | Yes | Not deleted, 'Delete was cancelled', empty search screen | TTRDM-BR-143 |
| '9' (delete confirmation) | Yes | Yes | Pending delete discarded, transaction type re-read and shown (state 'S') | TTRDM-BR-141 |
| '9' (delete confirmation) | any | No | 'Delete was cancelled', return to search step | TTRDM-BR-145 |
| 'S', 'X' or 'R' | any | any | Anything typed discarded, empty search screen prompting 'Enter transaction type to be maintained' | TTRDM-BR-144 |
| '9' (delete confirmation) | Yes | Yes | **Gap:** R18 returns to an empty search screen while R25 re-reads the type and shows it in state 'S'; an expert must say which applies. | |
| 'N' (changes await confirmation) | Yes | Yes | **Gap:** R16 and R25 both apply; R25 says state 'S' and re-read, R16 says 'Update was cancelled' with description open for editing — confirm they describe one outcome. | |

