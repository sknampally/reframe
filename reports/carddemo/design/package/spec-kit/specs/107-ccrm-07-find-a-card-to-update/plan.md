# Implementation plan: Find a card to update (CCRM-C07)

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
| Edit card | page |  |  |  | CCRM-REQ-F-069, CCRM-REQ-F-071 |
| Find the card | form | Shown only when the page opens without a card; entered card details are ignored until a card is loaded |  |  | CCRM-REQ-F-077, CCRM-REQ-F-084 |
| Account number | text | 11 digits; read-only once the card is loaded | Required: 'Account number not provided' ('No input received' when both are blank). Digits only: 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'. |  | CCRM-REQ-F-078, CCRM-REQ-F-079, CCRM-REQ-F-080 |
| Card number | text | 16 digits; read-only once the card is loaded | Required: 'Card number not provided'. Exactly 16 digits: 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'. |  | CCRM-REQ-F-081, CCRM-REQ-F-082 |
| Find card | button |  |  |  | CCRM-REQ-F-086 |
| No card found | message |  | 'Did not find cards for this search condition' — check both numbers. |  | CCRM-REQ-F-087 |

Also in its journeys, with nothing of this capability: Cards (S-CARD-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CCRM-BR-075 Show selected card from card list: session plumbing.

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

- CCRM-BR-076: Model the card update as an explicit state machine (search, details shown, errors, validated, saved, lock failed, save failed); a submit that is not exit, reload or a fresh entry is routed to input validation, which picks the next state.
- CCRM-BR-077: Same routing as above: one submit handler that validates the form for the current state and returns the next state and screen; no separate entry point is needed.
- CCRM-BR-081: Normalise the card number input: blank or '*' becomes 'not supplied' (null) before validation; any other value is passed to the 16-digit check.
- CCRM-BR-082: Normalise the account number input: blank or '*' becomes 'not supplied' (null) before validation; any other value is passed to the 11-digit check.
- CCRM-BR-090: Once validated, keep the card number in the update's server-side or form state so the later fetch, edit and save steps use the same card.

## Decision tables

#### Search key checks before a card is fetched

| Account number entered | Card number entered | Message shown and whether the card is read | Rule |
|---|---|---|---|
| blank | blank | Show 'No input received' in place of any other message | CCRM-BR-092 |
| blank, '*' or all zeros | any | Input error; show 'Account number not provided' | CCRM-BR-085 |
| not all digits | any | Input error; show 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' | CCRM-BR-086 |
| 11-digit non-zero number | blank, '*' or all zeros | Input error; show 'Card number not provided' | CCRM-BR-088 |
| 11-digit non-zero number | not exactly 16 digits | Input error; show 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' | CCRM-BR-089 |
| 11-digit non-zero number | 16 digits, not all zeros | Both keys valid; read the card by card number | CCRM-BR-093 |
| '*' or all zeros | '*' or all zeros | **Gap:** On the card update screen 'No input received' is given only when both keys are blank; no rule says whether it also applies when both are '*' or zeros (the card detail screen does so, R1). | |

#### Card file read outcome

| Both search keys valid | Card read result | What the screen shows | Rule |
|---|---|---|---|
| yes | found | Show 'Details of selected card shown above' and keep the original values |  |
| yes | not found | Input error; mark both keys invalid; show 'Did not find cards for this search condition' | CCRM-BR-095 |
| yes | other failure | Input error; show 'File Error: READ on CARDDAT returned RESP n,RESP2 m' | CCRM-BR-096 |

