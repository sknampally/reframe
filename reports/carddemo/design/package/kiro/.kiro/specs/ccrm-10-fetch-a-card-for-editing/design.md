# Design: Fetch a card for editing (CCRM-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Fetches a card's current details for editing once valid account and card numbers are given, and lets staff reload them to throw away unsaved edits. It must always show what is stored, and stop rather than carry on if the update is in a state it does not recognise.

Runs as online. Journeys: J13.

## Screens and components

### Edit card (S-CARD-EDIT)

Change a card's name, active status and expiry; the card comes from the card list or is found here by account and card number.

Prototype: `ui-reference/index.html#/S-CARD-EDIT`. Replaces the legacy screens CCRDUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Find card | button |  |  |  |  |
| Cancel changes | button |  |  |  | CCRM-REQ-F-109 |

Also in its journeys, with nothing of this capability: Cards (S-CARD-LIST).

## Data models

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

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CCRM-BR-121 | Fetch card when search keys valid | business rule | WHEN the card details have not yet been fetched, or the user presses PF12 after details were shown, and the account and card numbers are valid, THE card update screen SHALL read the card and, if it is found, show its details for editing (state 'S'); PF12 thereby discards unsaved edits. | high | app/cbl/COCRDUPC.cbl:948-1027, app/cbl/COCRDUPC.cbl:641-714, app/cbl/COCRDUPC.cbl:413-424, app/cbl/COCRDUPC.cbl:429-476 |
| CCRM-BR-122 | Card update screen lifecycle (fetch, edit, validate, confirm, commit) | error handling | WHEN the update state matches none of the expected cases, THE card update screen SHALL abend with code '0001' and message 'UNEXPECTED DATA SCENARIO'. | high | app/cbl/COCRDUPC.cbl:948-1027, app/cbl/COCRDUPC.cbl:641-714, app/cbl/COCRDUPC.cbl:413-424, app/cbl/COCRDUPC.cbl:429-476 |

### Worked examples

- CCRM-BR-121: Account number = 00000000011; Card number = 4111111111111111; Card on file = yes → Card details are shown with 'Details of selected card shown above'
- CCRM-BR-121: Screen state = details shown with unsaved edits; Key = PF12 → The card is read again and the stored values replace the edits
- CCRM-BR-122: Update state = unrecognised value → Abend '0001' 'UNEXPECTED DATA SCENARIO'

## Decision tables

None.

## Design notes

None.

## Open questions

- SME-119: Is the card update flow (fetch, edit, validate, confirm with PF5, save, and the check that no one else changed the record in the meantime) correctly described by its rule, and is it top priority (P0)? (Mainframe application SME) On CCRM-BR-122.
- DEF-059: Is this intended? In 9200 the lock-failure message and outcome are set only when no message is already pending. If the user changed the fields back to the fetched values while in state 'N' and pressed PF5 ('No change detected...' is pending) and the lock then fails, the outcome falls to the default and is reported as 'Changes committed to database'. The 'C' branch of 2000-DECIDE-ACTION is also dead code. (Subject-matter expert) On CCRM-BR-121, CCRM-BR-122.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (3 in all).