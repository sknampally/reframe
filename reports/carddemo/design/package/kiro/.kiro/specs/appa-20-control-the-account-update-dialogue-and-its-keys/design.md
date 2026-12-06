# Design: Control the account update dialogue and its keys (APPA-C20)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Controls which actions are available at each stage of updating an account, so that a save can happen only after validated changes are explicitly confirmed. After a save succeeds or fails, the screen starts again empty, ready for the next account. It must never save by accident, and must stop safely if the update reaches a stage it does not recognise.

Runs as online. Journeys: J03.

## Screens and components

### Update account (S-ACCOUNT-UPDATE)

Change an account and its customer in one form: fetch, edit, review the changes (every check runs and each failing field shows its own message), then confirm to save. Replaces the Enter / F5 / F12 state cycle with Review, Save and Discard buttons.

Prototype: `ui-reference/index.html#/S-ACCOUNT-UPDATE`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Review changes | button | Runs every field and cross-field check; when all pass opens the confirm dialog (the dialog replaces 'Changes validated.Press F5 to save') | Nothing changed: 'No change detected with respect to values fetched.' |  | APPA-REQ-F-116, APPA-REQ-F-118 |
| Discard changes | button | Re-reads the account and customer and shows the stored values |  |  | APPA-REQ-F-117 |
| Save result | message | Success: 'Changes committed to database'. Errors: 'Could not lock account record for update', 'Could not lock customer record for update', 'Update of record failed' with 'Changes unsuccessful. Please try again' |  |  | APPA-REQ-F-119, APPA-REQ-F-120 |

Also in its journeys, with nothing of this capability: Account (S-ACCOUNT-VIEW).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- APPA-BR-151 Restrict allowed keys by update state: an unsupported key.
- APPA-BR-152 Restart dialogue after completed or failed save: an unsupported key.

## Data models

#### CSMSG02Y

File record of COACTUPC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters | string | VARCHAR(4) |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters | string | VARCHAR(8) |  |
| ABEND-REASON |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| ABEND-MSG |  | X(72) | text, 72 characters | string | VARCHAR(72) |  |

#### CVACT01Y

File record of COACTUPC. Source: `app/cpy/CVACT01Y.cpy`.

Record `ACCOUNT-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| ACCT-ACTIVE-STATUS |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| ACCT-CURR-BAL |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CASH-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-OPEN-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-EXPIRAION-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-REISSUE-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-CURR-CYC-CREDIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CURR-CYC-DEBIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-ADDR-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-GROUP-ID |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| FILLER |  | X(178) | text, 178 characters | string | VARCHAR(178) |  |

#### CVACT03Y

File record of COACTUPC. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVCUS01Y

File record of COACTUPC. Source: `app/cpy/CVCUS01Y.cpy`.

Record `CUSTOMER-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| CUST-FIRST-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-MIDDLE-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-LAST-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-ADDR-LINE-1 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-LINE-2 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-LINE-3 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-STATE-CD |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| CUST-ADDR-COUNTRY-CD |  | X(03) | text, 3 characters | string | VARCHAR(3) |  |
| CUST-ADDR-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-PHONE-NUM-1 |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| CUST-PHONE-NUM-2 |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| CUST-SSN |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| CUST-GOVT-ISSUED-ID |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |
| CUST-DOB-YYYY-MM-DD |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-EFT-ACCOUNT-ID |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-PRI-CARD-HOLDER-IND |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| CUST-FICO-CREDIT-SCORE |  | 9(03) | unsigned integer, 3 digits (zoned decimal) | int | INTEGER |  |
| FILLER |  | X(168) | text, 168 characters | string | VARCHAR(168) |  |

- COCOM01Y (working storage of COACTUPC): see data-contracts.md.
- COTTL01Y (working storage of COACTUPC): see data-contracts.md.
- CSDAT01Y (working storage of COACTUPC): see data-contracts.md.
- CSLKPCDY (working storage of COACTUPC): see data-contracts.md.
- CSMSG01Y (working storage of COACTUPC): see data-contracts.md.
- CSSETATY (working storage of COACTUPC): see data-contracts.md.
- CSSTRPFY (working storage of COACTUPC): see data-contracts.md.
- CSUSR01Y (working storage of COACTUPC): see data-contracts.md.
- CSUTLDPY (working storage of COACTUPC): see data-contracts.md.
- CSUTLDWY (working storage of COACTUPC): see data-contracts.md.
- CVCRD01Y (working storage of COACTUPC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-149 | Restrict allowed keys by update state | business rule | WHEN the user presses F5 and the changes have not yet been validated and awaiting confirmation (stage 'N'), THE account update SHALL treat F5 as Enter and not save; only in stage 'N' does F5 save the changes. | high | app/cbl/COACTUPC.cbl:904-916, app/cbl/COACTUPC.cbl:656-664, app/cbl/COACTUPC.cbl:2602-2605 |
| APPA-BR-150 | Restrict allowed keys by update state | business rule | WHEN the user presses F12 before any account details have been fetched, THE account update SHALL treat it as Enter; after details are fetched F12 is accepted. | high | app/cbl/COACTUPC.cbl:904-916, app/cbl/COACTUPC.cbl:656-664, app/cbl/COACTUPC.cbl:2602-2605 |
| APPA-BR-151 | Restrict allowed keys by update state | legacy interaction | WHEN the user presses any key other than Enter, F3, F5 or F12, THE account update SHALL treat it as Enter; Enter and F3 are always accepted. | high | app/cbl/COACTUPC.cbl:904-916, app/cbl/COACTUPC.cbl:656-664, app/cbl/COACTUPC.cbl:2602-2605 |
| APPA-BR-152 | Restart dialogue after completed or failed save | legacy interaction | WHEN the user presses any key other than F3 after a save completed (state 'C') or failed (state 'L' or 'F'), THE account update screen SHALL clear the working data and selected account number, and show an empty screen prompting 'Enter or update id of account to update'. | high | app/cbl/COACTUPC.cbl:654-668, app/cbl/COACTUPC.cbl:897-910, app/cbl/COACTUPC.cbl:975-1016, app/cbl/COACTUPC.cbl:1429-1475 |
| APPA-BR-153 | Return to details after save or abend | error handling | WHEN the update decision meets a screen state it does not recognise, THE account update screen SHALL end abnormally with code '0001' and message 'UNEXPECTED DATA SCENARIO'. | high | app/cbl/COACTUPC.cbl:654-668, app/cbl/COACTUPC.cbl:897-910, app/cbl/COACTUPC.cbl:975-1016, app/cbl/COACTUPC.cbl:1429-1475 |

### Worked examples

- APPA-BR-149: Stage = 'S' (details shown); Key = F5 → Handled as Enter; nothing is saved
- APPA-BR-149: Stage = 'N' (validated, awaiting confirmation); Key = F5 → The changes are saved
- APPA-BR-150: Stage = no account fetched; Key = F12 → Handled as Enter
- APPA-BR-150: Stage = details shown; Key = F12 → F12 accepted
- APPA-BR-151: Key = F7 → Handled as Enter
- APPA-BR-151: Key = F3 → Accepted (exit)
- APPA-BR-152: Screen state = 'C'; Key = Enter → Account number cleared; blank search screen with 'Enter or update id of account to update'.
- APPA-BR-152: Screen state = 'L'; Key = Enter → Same reset to a fresh search; the user must enter the account again.
- APPA-BR-153: Screen state = 'X' (not a defined state) → Program abends with code '0001', 'UNEXPECTED DATA SCENARIO'.

## Decision tables

#### Account update key handling by state

| Update state | Key pressed | Action taken | Rule |
|---|---|---|---|
| No details fetched | F12 | Treated as Enter | APPA-BR-150 |
| Details shown | F12 | Re-read records, show details for editing (state 'S'), drop unsaved edits |  |
| Not 'N' | F5 | Treated as Enter, nothing saved | APPA-BR-149 |
| 'N' | F5 | Lock, check and save the changes |  |
| 'N' | Any key other than F5, F3 or F12 | Nothing saved, keep state 'N', 'Changes validated.Press F5 to save' |  |
| 'C', 'L' or 'F' | Any key other than F3 | Clear working data and account number, prompt 'Enter or update id of account to update' | APPA-BR-152 |
| Any | Key other than Enter, F3, F5 or F12 | Treated as Enter | APPA-BR-151 |
| Unrecognised state | - | Abnormal end code '0001', 'UNEXPECTED DATA SCENARIO' | APPA-BR-153 |
| Any | F3 | **Gap:** No rule says where F3 takes the user from the account update screen, or what happens to unsaved changes. | |


## Design notes

None.

## Open questions

- SME-072: Do the stages of an account update as described (find the account, edit, validate, confirm, save) and the moves between them match how account updates should work? (Business analyst) On APPA-BR-152.
- DEF-056: Is this intended? When F5 save cannot lock the customer record (or any save error arrives while another message is already set), the save outcome matches none of the lock, update-failed or changed-by-someone cases and falls to 'otherwise', so the screen is marked 'C' and shows 'Changes committed to database' although nothing was rewritten. Separately, the decision's branch for state 'C' is unreachable because the main program resets 'C' first. (Subject-matter expert) On APPA-BR-153, APPA-BR-152.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (5 in all).