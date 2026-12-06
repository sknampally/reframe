# Implementation plan: Delete a transaction type from the list (TTRDM-C06)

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
| Delete | button |  |  |  | TTRDM-REQ-F-068 |
| Delete transaction type? | dialog | Names the type; Delete / Cancel; a type other records still use cannot be deleted and the dialog says so | Delete is carried out only while a delete is pending and the filters and row are unchanged since it was asked. |  | TTRDM-REQ-F-070, TTRDM-REQ-F-071, TTRDM-REQ-F-073 |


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

- TTRDM-BR-080: After a successful delete the service returns a cleared list state (no page anchor, page number, next-page flag or selection), so the client's next request loads the first page.

## Decision tables

#### F10 on the list with a delete

| Delete pending | Type filter, description filter and selected row unchanged since marked | Delete result | Result | Rule |
|---|---|---|---|---|
| no | any | - | Key treated as Enter; nothing deleted | TTRDM-BR-078 |
| yes | no | - | Key treated as Enter; nothing deleted | TTRDM-BR-078 |
| yes | yes | deleted | Type deleted and committed; 'HIGHLIGHTED row deleted.Hit Enter to continue' | TTRDM-BR-079 |
| yes | yes | refused: other records refer to the type | 'Please delete associated child records first:' with error details; nothing deleted; delete kept pending | TTRDM-BR-081 |
| yes | yes | other database error | 'Delete failed with message:' with error details; row not reported as deleted | TTRDM-BR-082 |

