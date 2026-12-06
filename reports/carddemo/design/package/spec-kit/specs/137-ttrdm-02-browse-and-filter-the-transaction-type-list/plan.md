# Implementation plan: Browse and filter the transaction type list (TTRDM-C02)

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
| Transaction types | page |  |  |  | TTRDM-REQ-F-013 |
| Filter | form |  |  |  | TTRDM-REQ-F-026, TTRDM-REQ-F-027 |
| Type code | text | Optional, 2 digits; blank or 00 means all | If supplied, 2 digits: 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER'. |  | TTRDM-REQ-F-023, TTRDM-REQ-F-024 |
| Apply filter | button |  | When no type matches, the filters are marked and the page says no records were found — change the filter. |  | TTRDM-REQ-F-028 |
| Transaction types | table | Type code, Description; 7 rows a page with Previous / Next and page number | Next is disabled on the last page with a note that there are no more pages. |  | TTRDM-REQ-F-011, TTRDM-REQ-F-018 |
| Page message | message | Information and errors saying what to fix |  |  | TTRDM-REQ-F-033 |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- TTRDM-BR-015 Restart listing when arriving fresh: an exit key.
- TTRDM-BR-021 Flag last page after full page: a paging key.
- TTRDM-BR-022 Page forward on PF8: a paging key.
- TTRDM-BR-023 Handle end of matching types: a paging key.
- TTRDM-BR-024 Show action hint on final page: a paging key.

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

- TTRDM-BR-014: The page query returns the matching types ordered by code with the page number (starting at 1) and the first code of the page; the client keeps that first code as the anchor for redisplaying the same page and for paging backward (keyset pagination, not offsets).
- TTRDM-BR-020: Fetch one row more than the page size (8 for a page of 7) so the service can tell whether a next page exists and where it starts, and return a hasNext flag instead of the client reading on until the data runs out.

## Decision tables

#### Type code and description filter handling

| Type code filter entered | Any filter accepted as valid | Matching transaction types found | List screen result | Rule |
|---|---|---|---|---|
| Blank or '00' | - | - | No type code filter applied | TTRDM-BR-028 |
| Empty, all spaces or all zeros | - | - | Type code filter treated as not supplied; list without type code filtering | TTRDM-BR-027 |
| Not two digits | - | - | Reject with 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER'; field red; row selections protected; list not re-read | TTRDM-BR-029 |
| Two-digit number | Yes | Yes | List only the transaction type with exactly that code | TTRDM-BR-030 |
| - | No | - | Skip the check that filters match at least one transaction type | TTRDM-BR-032 |
| - | Yes | No | Input in error; supplied filters red; row selections protected; show 'No Records found for these filter conditions' | TTRDM-BR-033 |
| - | Yes | Count failed in database | Input in error; 'Error reading TRANSACTION_TYPE table ' replaced by 'No Records found for these filter conditions' | TTRDM-BR-034 |

#### Page down (PF8) handling

| PF8 pressed | Next page exists | Last page already shown | Paging result | Rule |
|---|---|---|---|---|
| Yes | Yes | - | Add 1 to page number; load next page from remembered code; clear row action selections | TTRDM-BR-022 |
| Yes | No | No | Show 'Type U to update, D to delete any record' if no other prompt set; record last page shown | TTRDM-BR-024 |
| Yes | No | - | Show 'No more pages for these search conditions' if no other message pending | TTRDM-BR-023 |
| Yes | No | No | **Gap:** R19 and R21 both apply to the first PF8 past the end; the rules do not say which message the user finally sees. | |

