# Implementation plan: Browse and filter the transaction type list (TTRDM-C04)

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
| Description contains | text | Optional; matches any part of the description |  |  | TTRDM-REQ-F-053 |
| Transaction types | table | Type code, Description; 7 rows a page with Previous / Next and page number | Next is disabled on the last page with a note that there are no more pages. |  | TTRDM-REQ-F-057 |
| Add transaction type | button |  |  | S-TRAN-TYPE-EDIT | TTRDM-REQ-F-061 |
| Back to main navigation | link |  |  | S-APP-SHELL | TTRDM-REQ-F-060 |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- TTRDM-BR-064 Refresh first page on PF7 at top: a paging key.
- TTRDM-BR-065 Page backward on PF7: a paging key.
- TTRDM-BR-067 Warn no more pages after last: a paging key.
- TTRDM-BR-068 Exit to calling program on PF3: an exit key, session plumbing.
- TTRDM-BR-069 Open add screen on PF2: an exit key.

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

- TTRDM-BR-066: The previous-page query selects matching codes below the current page's first code in descending order with a limit of 7, then reverses the result so the page is shown in ascending code order.

## Decision tables

#### Transaction type list filters

| Type code filter supplied | Description filter supplied (not blank) | Transaction types shown | Rule |
|---|---|---|---|
| any | yes | Only types whose description contains the entered text (trimmed, matched as '%text%' with LIKE) | TTRDM-BR-061 |
| any | no (blank) | No description restriction applied | TTRDM-BR-062 |
| yes | yes | Only types that match both filters | TTRDM-BR-063 |
| yes | no (blank) | **Gap:** No rule states how the type code filter alone is matched (exact code, starting code or other). | |

