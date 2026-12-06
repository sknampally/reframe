# Detect changes and decide whether to validate (APPA-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk high

## Introduction

Decides whether the operator actually changed anything before any checking or saving happens. Unchanged details are neither validated nor saved; changed details are checked in full once, and the operator is asked to confirm only when every check passes. It must never treat a difference in letter case or surrounding spaces in text as a change, and must never miss a change to an amount, date, phone, SSN or FICO score.

**User story:** As an operator, I want the system to recognise whether I actually changed anything, so that unchanged details are not validated or saved and changed details are fully checked before I confirm.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C08-N-01**: The system shall recognise when nothing has changed, comparing names, address, state, country, ZIP, group, government ID and primary holder indicator without regard to letter case or surrounding spaces and amounts, dates, phones, SSN and FICO score exactly, and then show 'No change detected with respect to values fetched.' without validating or asking to save. (restates APPA-REQ-F-042, APPA-REQ-F-043)
- **APPA-C08-N-02**: The system shall validate a set of changes in full, starting with Account Status and Open Date, ask the operator to confirm the save only when every field passes, and not validate again changes that are already validated or saved. (restates APPA-REQ-F-044, APPA-REQ-F-045)

## Requirements

### Requirement 1: APPA-REQ-F-042 (business rule)

**Business need (APPA-C08-N-01):** The system shall recognise when nothing has changed, comparing names, address, state, country, ZIP, group, government ID and primary holder indicator without regard to letter case or surrounding spaces and amounts, dates, phones, SSN and FICO score exactly, and then show 'No change detected with respect to values fetched.' without validating or asking to save.

**As built today:** When the user submits the account update screen after details are shown, the system shall compare every account and customer field with the values fetched, ignoring letter case and surrounding spaces for text fields (names, address, state, country, zip, group id, government id, primary holder flag) and comparing amounts, dates, phones, SSN and FICO exactly.

#### Acceptance criteria

1. When the user submits the account update screen after details are shown, the system shall compare every account and customer field with the values fetched, ignoring letter case and surrounding spaces for text fields (names, address, state, country, zip, group id, government id, primary holder flag) and comparing amounts, dates, phones, SSN and FICO exactly. (rules APPA-BR-070)
2. GIVEN Last Name fetched: SMITH; Last Name entered: "smith " WHEN the Account Update screen processes these inputs THEN Treated as no change (APPA-C08-AC-01; APPA-BR-070)
3. GIVEN Credit Limit fetched: 5000.00; Credit Limit entered: 6000.00 WHEN the Account Update screen processes these inputs THEN Treated as a change (APPA-C08-AC-02; APPA-BR-070)

### Requirement 2: APPA-REQ-F-043 (business rule)

**Business need (APPA-C08-N-01):** The system shall recognise when nothing has changed, comparing names, address, state, country, ZIP, group, government ID and primary holder indicator without regard to letter case or surrounding spaces and amounts, dates, phones, SSN and FICO score exactly, and then show 'No change detected with respect to values fetched.' without validating or asking to save.

**As built today:** When no field differs from the fetched values, the system shall skip all field validation, clear any field error flags, show 'No change detected with respect to values fetched.' and not ask for save confirmation.

#### Acceptance criteria

1. When no field differs from the fetched values, the system shall skip all field validation, clear any field error flags, show 'No change detected with respect to values fetched.' and not ask for save confirmation. (rules APPA-BR-071)
2. GIVEN All fields: as fetched; Key pressed: Enter WHEN the Account Update screen processes these inputs THEN Message 'No change detected with respect to values fetched.'; no confirmation prompt; nothing saved (APPA-C08-AC-03; APPA-BR-071) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: APPA-REQ-F-044 (design note)

**Business need (APPA-C08-N-02):** The system shall validate a set of changes in full, starting with Account Status and Open Date, ask the operator to confirm the save only when every field passes, and not validate again changes that are already validated or saved.

**As built today:** While the changes are already validated and waiting for confirmation (status 'N') or already saved (status 'C'), the system shall not validate the fields again and shall clear any field error flags.

#### Acceptance criteria

1. While the changes are already validated and waiting for confirmation (status 'N') or already saved (status 'C'), the system shall not validate the fields again and shall clear any field error flags. (rules APPA-BR-072)
2. GIVEN Update status: 'N' (awaiting confirmation); Key pressed: PF5 WHEN the Account Update screen processes these inputs THEN No field validation is repeated (APPA-C08-AC-04; APPA-BR-072) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: APPA-REQ-F-045 (business rule)

**Business need (APPA-C08-N-02):** The system shall validate a set of changes in full, starting with Account Status and Open Date, ask the operator to confirm the save only when every field passes, and not validate again changes that are already validated or saved.

**As built today:** When at least one field differs and the changes are not yet awaiting confirmation or saved, the system shall validate all fields starting with Account Status and Open Date, and ask the user to confirm the save only if all pass.

#### Acceptance criteria

1. When at least one field differs and the changes are not yet awaiting confirmation or saved, the system shall validate all fields starting with Account Status and Open Date, and ask the user to confirm the save only if all pass. (rules APPA-BR-073)
2. GIVEN Credit Limit: changed to 6000.00; All other fields: valid WHEN the Account Update screen processes these inputs THEN Changes accepted; user asked to confirm (status 'N') (APPA-C08-AC-05; APPA-BR-073)

## Screens and components

### Update account (S-ACCOUNT-UPDATE)

Change an account and its customer in one form: fetch, edit, review the changes (every check runs and each failing field shows its own message), then confirm to save. Replaces the Enter / F5 / F12 state cycle with Review, Save and Discard buttons.

Prototype: `ui-reference/index.html#/S-ACCOUNT-UPDATE`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Review changes | button | Runs every field and cross-field check; when all pass opens the confirm dialog (the dialog replaces 'Changes validated.Press F5 to save') | Nothing changed: 'No change detected with respect to values fetched.' |  | APPA-REQ-F-042, APPA-REQ-F-043, APPA-REQ-F-044, APPA-REQ-F-045 |

Also in its journeys, with nothing of this capability: Account (S-ACCOUNT-VIEW).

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
| APPA-BR-070 | Detect changes between old and new details | business rule | WHEN the user submits the account update screen after details are shown, THE Account Update screen SHALL compare every account and customer field with the values fetched, ignoring letter case and surrounding spaces for text fields (names, address, state, country, zip, group id, government id, primary holder flag) and comparing amounts, dates, phones, SSN and FICO exactly. | high | app/cbl/COACTUPC.cbl:1429-1476, app/cbl/COACTUPC.cbl:1671-1675, app/cbl/COACTUPC.cbl:1681-1779, app/cbl/COACTUPC.cbl:168-170 |
| APPA-BR-071 | Detect changes against fetched values | business rule | WHEN no field differs from the fetched values, THE Account Update screen SHALL skip all field validation, clear any field error flags, show 'No change detected with respect to values fetched.' and not ask for save confirmation. | high | app/cbl/COACTUPC.cbl:1429-1476, app/cbl/COACTUPC.cbl:1671-1675, app/cbl/COACTUPC.cbl:1681-1779, app/cbl/COACTUPC.cbl:168-170 |
| APPA-BR-072 | Skip edits when nothing changed | design note | WHEN the changes are already validated and waiting for confirmation (status 'N') or already saved (status 'C'), THE Account Update screen SHALL not validate the fields again and SHALL clear any field error flags. | high | app/cbl/COACTUPC.cbl:1429-1476, app/cbl/COACTUPC.cbl:1671-1675, app/cbl/COACTUPC.cbl:1681-1779, app/cbl/COACTUPC.cbl:168-170 |
| APPA-BR-073 | Skip editing when nothing to validate | business rule | WHEN at least one field differs and the changes are not yet awaiting confirmation or saved, THE Account Update screen SHALL validate all fields starting with Account Status and Open Date, and only if all pass SHALL ask the user to confirm the save. | high | app/cbl/COACTUPC.cbl:1429-1476, app/cbl/COACTUPC.cbl:1671-1675, app/cbl/COACTUPC.cbl:1681-1779, app/cbl/COACTUPC.cbl:168-170 |

### Worked examples

- APPA-BR-070: Last Name fetched = SMITH; Last Name entered = smith → Treated as no change
- APPA-BR-070: Credit Limit fetched = 5000.00; Credit Limit entered = 6000.00 → Treated as a change
- APPA-BR-071: All fields = as fetched; Key pressed = Enter → Message 'No change detected with respect to values fetched.'; no confirmation prompt; nothing saved
- APPA-BR-072: Update status = 'N' (awaiting confirmation); Key pressed = PF5 → No field validation is repeated
- APPA-BR-073: Credit Limit = changed to 6000.00; All other fields = valid → Changes accepted; user asked to confirm (status 'N')

## Decision tables

#### What happens on submit

| Account details fetched | Any field differs from fetched values | Change status | Validation behaviour | Rule |
|---|---|---|---|---|
| No | any | any | Check only the account number search key |  |
| Yes | No | not 'N' or 'C' | Skip validation, clear error flags, show 'No change detected with respect to values fetched.', no save confirmation | APPA-BR-071 |
| Yes | any | 'N' (awaiting confirmation) or 'C' (saved) | Do not validate again; clear field error flags | APPA-BR-072 |
| Yes | Yes | not 'N' or 'C' | Validate all fields from Account Status and Open Date; ask to confirm save only if all pass | APPA-BR-073 |


## Design notes

- APPA-BR-072: Gate validation on the update state: in 'validated awaiting confirmation' or 'saved' skip the validator and return the form with no field errors.

## Open questions

- DEF-035: Confirm this is deliberate: Because text fields are compared ignoring case and surrounding spaces, a correction that only changes capitalisation (e.g. 'smith' to 'Smith') is reported as 'No change detected' and cannot be saved. (Subject-matter expert) On APPA-BR-071, APPA-BR-072, APPA-BR-073.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (5 in all).
