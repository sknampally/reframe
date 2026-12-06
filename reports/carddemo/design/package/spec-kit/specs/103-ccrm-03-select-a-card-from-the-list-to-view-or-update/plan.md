# Implementation plan: Select a card from the list to view or update (CCRM-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Cards (S-CARD-LIST)

Filter cards by account and/or card number, page through them and view or edit one from its row.

Prototype: `ui-reference/index.html#/S-CARD-LIST`. Replaces the legacy screens CCRDLIA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| View | button | Row action; replaces typing S, one row at a time | No action code is typed, so 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE' and 'INVALID ACTION CODE' cannot arise; row actions are offered only while the filters are valid. | S-CARD-VIEW | CCRM-REQ-F-030, CCRM-REQ-F-031, CCRM-REQ-F-032, CCRM-REQ-F-033 |
| Edit | button | Row action; replaces typing U |  | S-CARD-EDIT | CCRM-REQ-F-034 |

Also in its journeys, with nothing of this capability: Card details (S-CARD-VIEW), Edit card (S-CARD-EDIT).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CCRM-BR-035 Selected card routes to detail view (S) or update (U) with its account and card number: session plumbing.
- CCRM-BR-036 Selected card routes to detail view (S) or update (U) with its account and card number: session plumbing.

## Data model

#### CVACT02Y

File record of COCRDLIC. Source: `app/cpy/CVACT02Y.cpy`.

Record `CARD-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| CARD-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| CARD-CVV-CD |  | 9(03) | unsigned integer, 3 digits (zoned decimal) | int | INTEGER |  |
| CARD-EMBOSSED-NAME |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CARD-EXPIRAION-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CARD-ACTIVE-STATUS |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| FILLER |  | X(59) | text, 59 characters | string | VARCHAR(59) |  |

- COCOM01Y (working storage of COCRDLIC): see data-contracts.md.
- COTTL01Y (working storage of COCRDLIC): see data-contracts.md.
- CSDAT01Y (working storage of COCRDLIC): see data-contracts.md.
- CSMSG01Y (working storage of COCRDLIC): see data-contracts.md.
- CSSTRPFY (working storage of COCRDLIC): see data-contracts.md.
- CSUSR01Y (working storage of COCRDLIC): see data-contracts.md.
- CVCRD01Y (working storage of COCRDLIC): see data-contracts.md.

## Design notes

None.

## Decision tables

#### Row selection on the card list

| Filters valid | Rows marked 'S' or 'U' | Any row with a code other than 'S', 'U' or blank | Selection result | Rule |
|---|---|---|---|---|
| no | any | any | Row selection codes not checked | CCRM-BR-032 |
| yes | more than one | any | Rejected with 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE'; every selected row in red | CCRM-BR-033 |
| yes | any | yes | Offending row in red; 'INVALID ACTION CODE' unless another message is already set | CCRM-BR-034 |
| yes | exactly one 'S' (Enter) | no | Account and card number passed to card detail (COCRDSLC) with the card list as caller | CCRM-BR-035 |
| yes | exactly one 'U' (Enter) | no | Account and card number passed to card update (COCRDUPC) with the card list as caller | CCRM-BR-036 |
| yes | none | no | Current page re-read and displayed |  |
| yes | exactly one 'S' or 'U' | yes | **Gap:** R25 says a single 'S' or 'U' row is taken as the selected card, but does not say whether the transfer to detail or update still happens while another row is flagged 'INVALID ACTION CODE'. | |
| yes | exactly one 'S' or 'U' (with PF7 or PF8 rather than Enter) | no | **Gap:** The rules do not say whether a paging key or the selection takes precedence when both are given on the same submission. | |

