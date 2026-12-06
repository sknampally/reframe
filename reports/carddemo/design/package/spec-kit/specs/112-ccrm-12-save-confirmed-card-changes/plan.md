# Implementation plan: Save confirmed card changes (CCRM-C12)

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
| Save changes | button | Checks the changes then asks to confirm; saves only if nobody changed the card meanwhile |  |  |  |
| Confirm card changes | dialog | Old and new values; Save / Keep editing |  |  |  |
| Save result | message | 'Changes committed to database', or the failure: could not lock, record changed by someone else, update failed |  |  | CCRM-REQ-F-123, CCRM-REQ-F-124 |

Also in its journeys, with nothing of this capability: Cards (S-CARD-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CCRM-BR-132 Keep state when errors or unconfirmed: an unsupported key.
- CCRM-BR-134 Save confirmed changes and record outcome: an exit key.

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

#### Saving card changes

| Update state | Key pressed | Record read and locked | Stored record matches fetched values | Rewrite succeeds | Save result | Rule |
|---|---|---|---|---|---|---|
| 'E' | Any | - | - | - | Save nothing; show details again | CCRM-BR-132 |
| 'N' | Other than PF5 | - | - | - | Save nothing; show details again | CCRM-BR-132 |
| 'N' | PF5 | No | - | - | Save nothing; state 'L'; 'Could not lock record for update' with 'Changes unsuccessful. Please try again' | CCRM-BR-133 |
| 'N' | PF5 | Yes | No | - | Save nothing; refresh values from file; state 'S'; 'Record changed by some one else. Please review' | CCRM-BR-134 |
| 'N' | PF5 | Yes | Yes | - | Rewrite card with new name, active status and expiry date, keeping card number, account and CVV | CCRM-BR-135 |
| 'N' | PF5 | Yes | Yes | Yes | State 'C'; 'Changes committed to database' | CCRM-BR-136 |
| 'N' | PF5 | Yes | Yes | No | State 'F'; 'Update of record failed' with 'Changes unsuccessful. Please try again' | CCRM-BR-137 |

