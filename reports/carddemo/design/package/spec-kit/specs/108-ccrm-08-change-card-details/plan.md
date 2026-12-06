# Implementation plan: Change card details (CCRM-C08)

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
| Find card | button |  |  |  | CCRM-REQ-F-089 |
| Card details | form |  |  |  |  |
| Name on card | text |  | Required: 'Card name not provided'. Letters and spaces only: 'Card name can only contain alphabets and spaces'. |  | CCRM-REQ-F-095, CCRM-REQ-F-096 |
| Card active | radio | Yes / No | Choose Yes or No ('Card Active Status must be Y or N'). |  | CCRM-REQ-F-097 |
| Errors to fix | message | Field errors listed together, each linked to its field, in the order name, active, month, year | 'No change detected with respect to values fetched.' when nothing changed; the first failing field's message is shown first. |  | CCRM-REQ-F-098 |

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

- CCRM-BR-097: At fetch, capture a snapshot of the card's name (upper-cased), expiry date, status and CVV (or a version number) in the update's state, for change detection and the optimistic concurrency check at save.
- CCRM-BR-101: Normalise expiry month input: blank or '*' becomes null before validation; otherwise take the entered month.
- CCRM-BR-102: Normalise embossed name input: blank or '*' becomes null before validation; otherwise take the entered name.
- CCRM-BR-103: One form-binding step maps blank or '*' to null for name, status, month and year, and carries the expiry day from the stored card, never from user input.
- CCRM-BR-104: Normalise expiry year input: blank or '*' becomes null before validation; otherwise take the entered year.
- CCRM-BR-105: Normalise active status input: blank or '*' becomes null before validation; otherwise take the entered value.
- CCRM-BR-112: In the validated-awaiting-confirmation and saved states the form is read-only, so skip field validation and treat the held values as valid.

## Decision tables

#### Checks on entered card changes

| Entered values vs stored (ignoring case) | Embossed name | Active status | Result of the checks | Rule |
|---|---|---|---|---|
| match | any | any | Show 'No change detected with respect to values fetched.'; skip checks; no confirmation asked | CCRM-BR-107 |
| changed | blank, '*' or all zeros | any | Input error; show 'Card name not provided' | CCRM-BR-108 |
| changed | contains other than A-Z, a-z and spaces | any | Input error; show 'Card name can only contain alphabets and spaces' | CCRM-BR-109 |
| changed | only letters and spaces | blank, '*', '0' or other than upper-case 'Y' or 'N' | Input error; show 'Card Active Status must be Y or N' | CCRM-BR-110 |
| changed | name in error | blank, '*', '0' or other than upper-case 'Y' or 'N' | Input error; the earlier name message is kept | CCRM-BR-110 |
| changed | only letters and spaces | 'Y' or 'N' | **Gap:** No rule gives the checks on the entered expiry month and expiry year, nor states the outcome when all entered changes pass (moving to await F5 confirmation is implied by state 'N' only). | |

#### Field editability by update stage

| Update stage | Which fields the user may type in | Rule |
|---|---|---|
| no card details fetched yet | Account and card number editable; name, status, expiry month and year protected |  |
| details shown (state 'S') or changes failed validation (state 'E') | Account and card number protected; name, status, expiry month and year editable; expiry day never editable | CCRM-BR-100 |
| awaiting F5 confirmation (state 'N') or just saved (state 'C') | All account, card and card-detail fields protected |  |
| lock failed (state 'L') or rewrite failed (state 'F') | Account and card number editable; card-detail fields protected |  |

