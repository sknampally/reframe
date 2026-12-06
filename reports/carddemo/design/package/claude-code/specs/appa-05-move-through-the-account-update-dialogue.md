# Move through the account update dialogue (APPA-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk high

## Introduction

Drives the account update as a sequence of steps — find, review, change, confirm, saved — so each operator action moves the update to the right next step and the screen shows the right values for it. It must never mix up what is on file with what the operator typed: stored values while reviewing, the operator's own entries once changes are in progress.

**User story:** As a staff operator, I want each key I press to take me to the right next step and the screen to show the right values, so that I can see what is on file and what I have entered as I work through an update.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C05-N-01**: The system shall treat each operator action on the account update screen as the next step of the same update, checking the entries and showing the result, and shall treat any action not available at that step as a plain submit. (restates APPA-REQ-F-030, APPA-REQ-F-031)
- **APPA-C05-N-02**: The system shall show the account fields blank before an account is found, the values on file while the operator reviews them, and the operator's own entries once changes have been entered or processed, with valid amounts formatted as currency and invalid amounts shown as typed. (restates APPA-REQ-F-032, APPA-REQ-F-033, APPA-REQ-F-034)

## Requirements

### Requirement 1: APPA-REQ-F-030 (design note)

**Business need (APPA-C05-N-01):** The system shall treat each operator action on the account update screen as the next step of the same update, checking the entries and showing the result, and shall treat any action not available at that step as a plain submit.

**As built today:** When the operator presses a key other than PF3, the screen is not a first entry awaiting an account number, and no update has just completed or failed (change status not 'C', 'L' or 'F'), the system shall read and check the operator's entries, decide the next update step, and redisplay the account update screen.

#### Acceptance criteria

1. When the operator presses a key other than PF3, the screen is not a first entry awaiting an account number, and no update has just completed or failed (change status not 'C', 'L' or 'F'), the system shall read and check the operator's entries, decide the next update step, and redisplay the account update screen. (rules APPA-BR-053, APPA-BR-054, APPA-BR-055)
2. GIVEN Key: Enter; Change status: 'S' (details shown) WHEN the screen is not a first entry awaiting an account number, and no update has just completed or failed (change status not 'C', 'L' or 'F'), THE account update program processes these inputs THEN Entries are read and checked, the next step is decided and the screen is sent again. (APPA-C05-AC-01; APPA-BR-053) *Legacy interaction: PF3. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Key: PF3 WHEN the screen is not a first entry awaiting an account number, and no update has just completed or failed (change status not 'C', 'L' or 'F'), THE account update program processes these inputs THEN Not this path: the program returns to the calling program or main menu. (APPA-C05-AC-02; APPA-BR-053) *Legacy interaction: PF3. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN Key pressed: Enter; Account details: already shown WHEN the Account Update Dialogue processes these inputs THEN Inputs are checked, the next step is decided and the screen is shown again (APPA-C05-AC-03; APPA-BR-054) *Legacy interaction: PF3. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
5. GIVEN Key pressed: Enter; Update status: 'S' (details shown) WHEN the session is not a first entry still needing an account number, and no save has just completed ('C') or failed ('L', 'F'), THE Account Update Request Router processes these inputs THEN Screen input is received and checked (APPA-C05-AC-04; APPA-BR-055) *Legacy interaction: PF3. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: APPA-REQ-F-031 (design note)

**Business need (APPA-C05-N-01):** The system shall treat each operator action on the account update screen as the next step of the same update, checking the entries and showing the result, and shall treat any action not available at that step as a plain submit.

**As built today:** When the operator presses a key that is not valid at that point (anything other than Enter, PF3, PF5 while changes await confirmation, or PF12 once details are fetched), the system shall treat it as Enter.

#### Acceptance criteria

1. When the operator presses a key that is not valid at that point (anything other than Enter, PF3, PF5 while changes await confirmation, or PF12 once details are fetched), the system shall treat it as Enter. (rules APPA-BR-056, APPA-BR-057)
2. GIVEN Key: PF7; Change status: 'S' WHEN the account update program processes these inputs THEN Handled as Enter: entries are read and checked again. (APPA-C05-AC-05; APPA-BR-056) *Legacy interaction: Enter, PF3, PF5, PF12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Key pressed: PF7 WHEN the Account Update Request Router processes these inputs THEN Handled as Enter (APPA-C05-AC-06; APPA-BR-057) *Legacy interaction: Enter, PF3, PF5, PF12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: APPA-REQ-F-032 (formatting)

**Business need (APPA-C05-N-02):** The system shall show the account fields blank before an account is found, the values on file while the operator reviews them, and the operator's own entries once changes have been entered or processed, with valid amounts formatted as currency and invalid amounts shown as typed.

**As built today:** When the account update screen is redisplayed and no account details have been fetched or the account number is zero, the system shall show the account fields blank.

#### Acceptance criteria

1. When the account update screen is redisplayed and no account details have been fetched or the account number is zero, the system shall show the account fields blank. (rules APPA-BR-058)
2. GIVEN Details fetched: No WHEN the account update screen processes these inputs THEN All account and customer fields are shown blank. (APPA-C05-AC-07; APPA-BR-058)

### Requirement 4: APPA-REQ-F-033 (formatting)

**Business need (APPA-C05-N-02):** The system shall show the account fields blank before an account is found, the values on file while the operator reviews them, and the operator's own entries once changes have been entered or processed, with valid amounts formatted as currency and invalid amounts shown as typed.

**As built today:** When the account update screen is redisplayed with details shown (status 'S') or any status other than a change status, the system shall show the values as stored on file.

#### Acceptance criteria

1. When the account update screen is redisplayed with details shown (status 'S') or any status other than a change status, the system shall show the values as stored on file. (rules APPA-BR-059)
2. GIVEN Change status: 'S' WHEN the account update screen processes these inputs THEN The account's stored values are shown. (APPA-C05-AC-08; APPA-BR-059)

### Requirement 5: APPA-REQ-F-034 (formatting)

**Business need (APPA-C05-N-02):** The system shall show the account fields blank before an account is found, the values on file while the operator reviews them, and the operator's own entries once changes have been entered or processed, with valid amounts formatted as currency and invalid amounts shown as typed.

**As built today:** When the account update screen is redisplayed after changes were entered or processed (status 'E', 'N', 'C', 'L' or 'F'), the system shall show the operator's new values, with valid amounts formatted as currency and invalid amounts shown as typed.

#### Acceptance criteria

1. When the account update screen is redisplayed after changes were entered or processed (status 'E', 'N', 'C', 'L' or 'F'), the system shall show the operator's new values, with valid amounts formatted as currency and invalid amounts shown as typed. (rules APPA-BR-060)
2. GIVEN Change status: 'E'; Current balance entered: '12A' WHEN the account update screen processes these inputs THEN The balance field shows '12A' as typed. (APPA-C05-AC-09; APPA-BR-060)

## Screens and components

### Update account (S-ACCOUNT-UPDATE)

Change an account and its customer in one form: fetch, edit, review the changes (every check runs and each failing field shows its own message), then confirm to save. Replaces the Enter / F5 / F12 state cycle with Review, Save and Discard buttons.

Prototype: `ui-reference/index.html#/S-ACCOUNT-UPDATE`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Account and customer details | form | Only fields the operator may change are editable; account number, customer ID and country are read-only; tab order follows the sections |  |  | APPA-REQ-F-032, APPA-REQ-F-033, APPA-REQ-F-034 |
| Back to account | link | Leaves without saving; asks first if there are unsaved changes |  | S-ACCOUNT-VIEW | APPA-REQ-F-030, APPA-REQ-F-031 |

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
| APPA-BR-053 | Route ongoing update to input processing | design note | WHEN the operator presses a key other than PF3, the screen is not a first entry awaiting an account number, and no update has just completed or failed (change status not 'C', 'L' or 'F'), THE account update program SHALL read and check the operator's entries, decide the next update step, and redisplay the screen. | medium | app/cbl/COACTUPC.cbl:905-916, app/cbl/COACTUPC.cbl:921-1004, app/cbl/COACTUPC.cbl:659-666 |
| APPA-BR-054 | Process input, decide action, redisplay | design note | WHEN the operator has not pressed PF3, this is not a first entry needing an account number, and no save has just completed or failed, THE Account Update Dialogue SHALL process the screen input, decide the next step and show the account update screen again. | medium | app/cbl/COACTUPC.cbl:921-1004 |
| APPA-BR-055 | Route to input processing by default | design note | WHEN the key is not PF3, the session is not a first entry still needing an account number, and no save has just completed ('C') or failed ('L', 'F'), THE Account Update Request Router SHALL receive the operator's screen input and then check the entered account and customer data. | medium | app/cbl/COACTUPC.cbl:903-914, app/cbl/COACTUPC.cbl:921-1004, app/cbl/COACTUPC.cbl:1024-1028, app/cbl/COACTUPC.cbl:654-668 |
| APPA-BR-056 | Route ongoing update to input processing | design note | WHEN the operator presses a key that is not valid at that point (anything other than Enter, PF3, PF5 while changes await confirmation, or PF12 once details are fetched), THE account update program SHALL treat it as Enter. | medium | app/cbl/COACTUPC.cbl:905-916, app/cbl/COACTUPC.cbl:921-1004, app/cbl/COACTUPC.cbl:659-666 |
| APPA-BR-057 | Route to input processing by default | design note | WHEN the operator presses a key other than Enter, PF3, PF5 while changes await confirmation, or PF12 after details are shown, THE Account Update Request Router SHALL treat it as Enter. | medium | app/cbl/COACTUPC.cbl:903-914, app/cbl/COACTUPC.cbl:921-1004, app/cbl/COACTUPC.cbl:1024-1028, app/cbl/COACTUPC.cbl:654-668 |
| APPA-BR-058 | Choose which account values to display | formatting | WHEN the account update screen is redisplayed and no account details have been fetched or the account number is zero, THE account update screen SHALL show the account fields blank. | medium | app/cbl/COACTUPC.cbl:2649-2653, app/cbl/COACTUPC.cbl:2698-2725, app/cbl/COACTUPC.cbl:656-666, app/cbl/COACTUPC.cbl:2890-2895 |
| APPA-BR-059 | Choose which account values to display | formatting | WHEN the account update screen is redisplayed with details shown (status 'S') or any status other than a change status, THE account update screen SHALL show the values as stored on file. | medium | app/cbl/COACTUPC.cbl:2649-2653, app/cbl/COACTUPC.cbl:2698-2725, app/cbl/COACTUPC.cbl:656-666, app/cbl/COACTUPC.cbl:2890-2895 |
| APPA-BR-060 | Choose which account values to display | formatting | WHEN the account update screen is redisplayed after changes were entered or processed (status 'E', 'N', 'C', 'L' or 'F'), THE account update screen SHALL show the operator's new values, with valid amounts formatted as currency and invalid amounts shown as typed. | medium | app/cbl/COACTUPC.cbl:2649-2653, app/cbl/COACTUPC.cbl:2698-2725, app/cbl/COACTUPC.cbl:656-666, app/cbl/COACTUPC.cbl:2890-2895 |

### Worked examples

- APPA-BR-053: Key = Enter; Change status = 'S' (details shown) → Entries are read and checked, the next step is decided and the screen is sent again.
- APPA-BR-053: Key = PF3 → Not this path: the program returns to the calling program or main menu.
- APPA-BR-054: Key pressed = Enter; Account details = already shown → Inputs are checked, the next step is decided and the screen is shown again
- APPA-BR-055: Key pressed = Enter; Update status = 'S' (details shown) → Screen input is received and checked
- APPA-BR-056: Key = PF7; Change status = 'S' → Handled as Enter: entries are read and checked again.
- APPA-BR-057: Key pressed = PF7 → Handled as Enter
- APPA-BR-058: Details fetched = No → All account and customer fields are shown blank.
- APPA-BR-059: Change status = 'S' → The account's stored values are shown.
- APPA-BR-060: Change status = 'E'; Current balance entered = '12A' → The balance field shows '12A' as typed.

## Decision tables

#### Which account values the redisplayed screen shows

| Account details fetched and account number not zero | Change status | Values shown | Rule |
|---|---|---|---|
| No | Any | Show the account fields blank | APPA-BR-058 |
| Yes | 'S' or any status other than a change status | Show the values as stored on file | APPA-BR-059 |
| Yes | 'E', 'N', 'C', 'L' or 'F' | Show the operator's new values, valid amounts as currency, invalid amounts as typed | APPA-BR-060 |

#### Where a key press is routed

| Key pressed is PF3 | First entry still needing an account number | Update just completed or failed (status 'C', 'L' or 'F') | Next step | Rule |
|---|---|---|---|---|
| No | No | No | Read and check the entries, decide the next update step, redisplay the screen | APPA-BR-053 |
| No | Yes | Any | Clear working data, show the blank account search screen and wait for an account number |  |
| Any | Any | Yes | Screen reset, showing 'Enter or update id of account to update' |  |
| Yes | Any | Any | **Gap:** No rule says what happens when the operator presses PF3 (e.g. where control returns to). | |


## Design notes

- APPA-BR-053: Model the update as an explicit state machine (awaiting account, details shown, changes in error, validated awaiting confirmation, saved, save failed); a submit in any open state runs input binding and checks, computes the next state and re-renders the form. After a completed or failed save the next action starts a fresh search.
- APPA-BR-054: One submit handler per update session: bind input, validate, decide the next state, return the redrawn form; Back/Exit bypasses it.
- APPA-BR-055: The default route for a submit is input capture followed by account and customer data checks; only exit and save/cancel actions take other routes.
- APPA-BR-056: Offer only the actions valid in the current state: Submit always, Back/Exit always, Save only while changes await confirmation, Cancel only once details are fetched; the server treats any other action as Submit.
- APPA-BR-057: Server-side guard: an action not permitted in the current state (e.g. Save before validation) is handled as Submit rather than rejected.

## Open questions

- SME-062: When the account update screen cannot find the customer record for an account, should it stop retrieving details and block the operator from editing that account? (Business analyst, account servicing) On APPA-BR-060.
- SME-063: When an account update is saved, the account record is written first and then the customer record. If the customer write fails, must the account change be undone too, so that both are saved together or neither is? (Solution architect) On APPA-BR-060.
- SME-064: Which state and ZIP-code prefix combinations are valid (for example 'CA90', 'NY10'), what is the full list, and who maintains it? (Data governance) On APPA-BR-060.
- SME-065: Which telephone area codes are valid (the list runs from '201' to '989'), what is the full list, and how is it kept up to date? (Data governance) On APPA-BR-060.
- SME-066: When the date-checking service reports a problem with a date, the legacy system still marks the date as valid, so later checks such as 'date of birth cannot be in the future' still run. Should a date the service rejects be treated as invalid, or is accepting it intended? (Business analyst, account servicing) On APPA-BR-060.
- SME-067: Should operators be able to change an account's customer identifier on the account update screen? The legacy screen collects it and checks it for changes, but a note in the source says it is not editable. (Product owner, account administration) On APPA-BR-060.
- SME-068: On the account update screen, the error message says the account number must be an 11-digit non-zero number, but only blank, non-numeric and zero values are rejected. Should exactly 11 digits be required? (Business analyst, account servicing) On APPA-BR-060.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (9 in all).
