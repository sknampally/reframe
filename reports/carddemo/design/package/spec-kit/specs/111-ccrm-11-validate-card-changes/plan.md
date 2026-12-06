# Implementation plan: Validate card changes (CCRM-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Edit card (S-CARD-EDIT)

Change a card's name, active status and expiry; the card comes from the card list or is found here by account and card number.

Prototype: `ui-reference/index.html#/S-CARD-EDIT`. Replaces the legacy screens CCRDUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Card details | form |  |  |  | CCRM-REQ-F-112, CCRM-REQ-F-116 |
| Expiry month | select | 01–12 | 'Card expiry month must be between 1 and 12'. |  | CCRM-REQ-F-113 |
| Expiry year | number | 4 digits | 1950 to 2099: 'Invalid card expiry year'. |  | CCRM-REQ-F-114 |
| Errors to fix | message | Field errors listed together, each linked to its field, in the order name, active, month, year | 'No change detected with respect to values fetched.' when nothing changed; the first failing field's message is shown first. |  | CCRM-REQ-F-111, CCRM-REQ-F-115 |
| Save changes | button | Checks the changes then asks to confirm; saves only if nobody changed the card meanwhile |  |  | CCRM-REQ-F-117 |

Also in its journeys, with nothing of this capability: Cards (S-CARD-LIST).

## Data model

#### CSMSG02Y

File record of COCRDUPC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters | string | VARCHAR(4) |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters | string | VARCHAR(8) |  |
| ABEND-REASON |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| ABEND-MSG |  | X(72) | text, 72 characters | string | VARCHAR(72) |  |

#### CVACT02Y

File record of COCRDUPC. Source: `app/cpy/CVACT02Y.cpy`.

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

- COCOM01Y (working storage of COCRDUPC): see data-contracts.md.
- COTTL01Y (working storage of COCRDUPC): see data-contracts.md.
- CSDAT01Y (working storage of COCRDUPC): see data-contracts.md.
- CSMSG01Y (working storage of COCRDUPC): see data-contracts.md.
- CSSTRPFY (working storage of COCRDUPC): see data-contracts.md.
- CSUSR01Y (working storage of COCRDUPC): see data-contracts.md.
- CVCRD01Y (working storage of COCRDUPC): see data-contracts.md.
- CVCUS01Y (working storage of COCRDUPC): see data-contracts.md.

## Design notes

None.

## Decision tables

#### Outcome of submitted card changes

| Values differ from those fetched | Name and active status checks | Expiry month | Expiry year | Result shown on the card update screen | Rule |
|---|---|---|---|---|---|
| No (same, ignoring case) | - | - | - | No change; keep showing details with 'No change detected with respect to values fetched.' | CCRM-BR-123 |
| Yes | Fail | - | - | State 'E'; details shown again with the failing check's message (first failure only, name checked before active status) | CCRM-BR-124 |
| Yes | Pass | Blank, '*' or '00' | - | State 'E'; 'Card expiry month must be between 1 and 12' | CCRM-BR-125 |
| Yes | Pass | Not a number from 1 to 12 | - | State 'E'; 'Card expiry month must be between 1 and 12' | CCRM-BR-126 |
| Yes | Pass | Number from 1 to 12 | Blank, '*' or '0000' | State 'E'; 'Invalid card expiry year' | CCRM-BR-127 |
| Yes | Pass | Number from 1 to 12 | Not a number from 1950 to 2099 | State 'E'; 'Invalid card expiry year' | CCRM-BR-128 |
| Yes | Pass | Number from 1 to 12 | Number from 1950 to 2099 | State 'N'; 'Changes validated.Press F5 to save' | CCRM-BR-130 |
| Yes | Fail | - | - | **Gap:** The rules do not state what the name and active status checks require, nor the messages they show when they fail. | |

