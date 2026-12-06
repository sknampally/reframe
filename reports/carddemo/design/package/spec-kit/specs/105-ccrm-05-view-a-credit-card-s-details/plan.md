# Implementation plan: View a credit card's details (CCRM-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Card details (S-CARD-VIEW)

Show one card's details; look up another card by account and card number.

Prototype: `ui-reference/index.html#/S-CARD-VIEW`. Replaces the legacy screens CCRDSLA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Card details | page |  |  |  | CCRM-REQ-F-038, CCRM-REQ-F-041 |
| Find a card | form |  |  |  | CCRM-REQ-F-043, CCRM-REQ-F-044 |
| Account number | text | 11 digits | Required: 'Account number not provided' ('No input received' when neither field is filled). Digits only: 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'. The field in error is outlined and focused. |  | CCRM-REQ-F-045, CCRM-REQ-F-047, CCRM-REQ-F-048 |
| Card number | text | 16 digits | Required: 'Card number not provided'. Digits only: 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'. |  | CCRM-REQ-F-046, CCRM-REQ-F-050 |
| Find card | button |  |  |  | CCRM-REQ-F-055 |
| No card found | message |  | 'Did not find cards for this search condition' — check both numbers and search again. |  | CCRM-REQ-F-057 |
| Page message | message | Information and errors; a field error names the field to fix |  |  | CCRM-REQ-F-042 |

Also in its journeys, with nothing of this capability: Cards (S-CARD-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CCRM-BR-045 Process operator search on re-entry: session plumbing.
- CCRM-BR-056 Process operator search on re-entry: session plumbing.
- CCRM-BR-058 Process operator search on re-entry: session plumbing.

## Data model

#### CSMSG02Y

File record of COCRDSLC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters | string | VARCHAR(4) |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters | string | VARCHAR(8) |  |
| ABEND-REASON |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| ABEND-MSG |  | X(72) | text, 72 characters | string | VARCHAR(72) |  |

#### CVACT02Y

File record of COCRDSLC. Source: `app/cpy/CVACT02Y.cpy`.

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

- COCOM01Y (working storage of COCRDSLC): see data-contracts.md.
- COTTL01Y (working storage of COCRDSLC): see data-contracts.md.
- CSDAT01Y (working storage of COCRDSLC): see data-contracts.md.
- CSMSG01Y (working storage of COCRDSLC): see data-contracts.md.
- CSSTRPFY (working storage of COCRDSLC): see data-contracts.md.
- CSUSR01Y (working storage of COCRDSLC): see data-contracts.md.
- CVCRD01Y (working storage of COCRDSLC): see data-contracts.md.
- CVCUS01Y (working storage of COCRDSLC): see data-contracts.md.

## Design notes

None.

## Decision tables

#### Card detail search outcome

| Account entered | Card number entered | Card file read | Screen result | Rule |
|---|---|---|---|---|
| not supplied (blank, '*' or all zeros) | not supplied (blank, '*' or all zeros) | not done | Search rejected with 'No input received' | CCRM-BR-048 |
| not supplied (blank, '*' or all zeros) | supplied | not done | 'Account number not provided'; account shown as '*' in red with cursor; account cleared to zero | CCRM-BR-047 |
| all digits and not zero | not supplied (blank, '*' or all zeros) | not done | 'Card number not provided'; card shown as '*' in red with cursor on card field | CCRM-BR-054 |
| not entirely digits (including fewer than 11) | any | not done | Account cleared and in red with cursor; 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' | CCRM-BR-050 |
| all digits and not zero | not entirely digits (including fewer than 16) | not done | Card cleared and in red; 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' | CCRM-BR-052 |
| all digits and not zero | all digits | card found | Card shown with 'Displaying requested details' (account not cross-checked) | CCRM-BR-057 |
| all digits and not zero | all digits | card not found | Both fields in red, cursor on account; 'Did not find cards for this search condition' | CCRM-BR-059 |
| all digits and not zero | all digits | read failed for another reason | Account field in red; 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <reason>' | CCRM-BR-060 |
| not supplied (blank, '*' or all zeros) | not entirely digits (including fewer than 16) | not done | **Gap:** The rules do not settle which message wins: 'Account number not provided' (shown only if no other message is set) or the card number format message (shown unless an account error message is already shown). | |

