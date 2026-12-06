# Implementation plan: Update a transaction type description from the list (TTRDM-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Transaction types (S-TRAN-TYPE-LIST)

Filter and page transaction types, edit a description in its row, delete a type after confirming, or add a new one.

Prototype: `ui-reference/index.html#/S-TRAN-TYPE-LIST`. Replaces the legacy screens CTRTLIA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Save description | button | Asks to confirm, then saves; changing the filters or row first cancels the pending save | The save is honoured only while an update is pending and nothing changed since the prompt. |  | TTRDM-REQ-F-063 |
| Page message | message | Information and errors saying what to fix |  |  |  |


## Data model

#### TRANSACTION_TYPE

Table of COTRTLIC. Source: `app/app-transaction-type-db2/ddl/TRNTYPE.ddl`.

Table `TRANSACTION_TYPE`:

| Column | Key | Declared as | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TR_TYPE | primary | CHAR(2) NOT NULL | text, 2 characters | string | VARCHAR(2) |  |
| TR_DESCRIPTION |  | VARCHAR(50) NOT NULL | text, 50 characters | string | VARCHAR(50) |  |

Host variables: copybook DCLTRTYP, declared as the table is.
Also defined in: `app/app-transaction-type-db2/ctl/DB2CREAT.ctl`.

- COCOM01Y (working storage of COTRTLIC): see data-contracts.md.
- COTTL01Y (working storage of COTRTLIC): see data-contracts.md.
- CSDAT01Y (working storage of COTRTLIC): see data-contracts.md.
- CSDB2RPY (working storage of COTRTLIC): see data-contracts.md.
- CSDB2RWY (working storage of COTRTLIC): see data-contracts.md.
- CSMSG01Y (working storage of COTRTLIC): see data-contracts.md.
- CSSTRPFY (working storage of COTRTLIC): see data-contracts.md.
- CSUSR01Y (working storage of COTRTLIC): see data-contracts.md.
- CVACT02Y (working storage of COTRTLIC): see data-contracts.md.
- CVCRD01Y (working storage of COTRTLIC): see data-contracts.md.

## Design notes

None.

## Decision tables

#### F10 on the list with an update

| Update pending | Filters and row selection unchanged since prompt | Save result | Result | Rule |
|---|---|---|---|---|
| no | any | - | F10 treated as Enter | TTRDM-BR-070 |
| yes | no | - | F10 treated as Enter | TTRDM-BR-070 |
| yes | yes | saved | Description saved and committed; list re-read from first code of page; 'HIGHLIGHTED row was updated'; selection cleared | TTRDM-BR-072 |
| yes | yes | type no longer exists | Update kept pending; 'Record not found. Deleted by others ? ' | TTRDM-BR-073 |
| yes | yes | deadlock | Update kept pending; input error; 'Deadlock. Someone else updating ?' | TTRDM-BR-074 |
| yes | yes | other database error | Update kept pending; 'Update failed with' | TTRDM-BR-075 |

