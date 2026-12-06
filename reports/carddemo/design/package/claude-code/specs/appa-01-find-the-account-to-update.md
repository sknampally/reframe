# Find the account to update (APPA-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk high

## Introduction

Gives staff operators a clean starting point for updating an account: an empty search form that asks only for the account number. It must never carry over an account or entries from an earlier session, and must never act on anything other than the account number until that account has been found.

**User story:** As a staff operator, I want to enter the account number on a blank account update screen, so that I can bring up the account and customer details I need to change.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C01-N-01**: The system shall start every account update with an empty search form that holds no account from an earlier session, prompting 'Enter or update id of account to update' until an account's details have been retrieved, including after an update has completed or failed. (restates APPA-REQ-F-001, APPA-REQ-F-002, APPA-REQ-F-005)
- **APPA-C01-N-02**: The system shall, until an account has been found, take only the account number from the operator, treating an account number entered as '*' or left blank as not supplied. (restates APPA-REQ-F-003, APPA-REQ-F-004)

## Requirements

### Requirement 1: APPA-REQ-F-001 (formatting)

**Business need (APPA-C01-N-01):** The system shall start every account update with an empty search form that holds no account from an earlier session, prompting 'Enter or update id of account to update' until an account's details have been retrieved, including after an update has completed or failed.

**As built today:** When the operator did not press PF3 and either is entering account update fresh with no account fetched or arrives from the main menu ('COMEN01C') for the first time, the system shall clear its working data, show the blank account search screen and wait for the operator's account number.

#### Acceptance criteria

1. When the operator did not press PF3 and either is entering account update fresh with no account fetched or arrives from the main menu ('COMEN01C') for the first time, the system shall clear its working data, show the blank account search screen and wait for the operator's account number. (rules APPA-BR-001)
2. GIVEN Came from: 'COMEN01C'; Key pressed: Enter WHEN the Account Update screen processes these inputs THEN Blank account search screen is shown with 'Enter or update id of account to update' (APPA-C01-AC-01; APPA-BR-001) *Legacy interaction: PF3, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: APPA-REQ-F-002 (formatting)

**Business need (APPA-C01-N-01):** The system shall start every account update with an empty search form that holds no account from an earlier session, prompting 'Enter or update id of account to update' until an account's details have been retrieved, including after an update has completed or failed.

**As built today:** When the account update screen is shown on first entry, including after a completed or failed update resets it, or before an account's details have been retrieved, the system shall show the information message 'Enter or update id of account to update'.

#### Acceptance criteria

1. When the account update screen is shown on first entry, including after a completed or failed update resets it, or before an account's details have been retrieved, the system shall show the information message 'Enter or update id of account to update'. (rules APPA-BR-002, APPA-BR-003)
2. GIVEN Entry: first time from the menu WHEN the Account Update screen processes these inputs THEN Message 'Enter or update id of account to update' is shown (APPA-C01-AC-02; APPA-BR-002) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Entry: from the main menu, option 2 WHEN the Account Update screen processes these inputs THEN Screen shows 'Enter or update id of account to update' (APPA-C01-AC-03; APPA-BR-003) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN Account details: not yet retrieved; Key pressed: Enter WHEN the Account Update screen processes these inputs THEN Screen shows 'Enter or update id of account to update' (APPA-C01-AC-04; APPA-BR-003) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: APPA-REQ-F-003 (design note)

**Business need (APPA-C01-N-02):** The system shall, until an account has been found, take only the account number from the operator, treating an account number entered as '*' or left blank as not supplied.

**As built today:** When the operator submits the account update screen with the account number entered as '*' or left blank, the system shall treat the account number as not supplied, and otherwise take the entered number as the account to look up.

#### Acceptance criteria

1. When the operator submits the account update screen with the account number entered as '*' or left blank, the system shall treat the account number as not supplied, and otherwise take the entered number as the account to look up. (rules APPA-BR-004)
2. GIVEN Account number entered: '*' WHEN the account update screen processes these inputs THEN The account number is treated as not supplied (the later account check reports it). (APPA-C01-AC-05; APPA-BR-004)

### Requirement 4: APPA-REQ-F-004 (design note)

**Business need (APPA-C01-N-02):** The system shall, until an account has been found, take only the account number from the operator, treating an account number entered as '*' or left blank as not supplied.

**As built today:** While account details have not yet been fetched, the system shall read only the account number and ignore every other field on the screen.

#### Acceptance criteria

1. While account details have not yet been fetched, the system shall read only the account number and ignore every other field on the screen. (rules APPA-BR-005)
2. GIVEN No account details have been fetched yet and the operator has typed account number 00000000001 and also typed values into other fields (for example a first name and a credit limit) WHEN the operator submits the account update screen THEN only the account number 00000000001 is read and used; the values typed into every other field are ignored and not staged as changes (APPA-C01-AC-07; APPA-BR-005)

### Requirement 5: APPA-REQ-F-005 (formatting)

**Business need (APPA-C01-N-01):** The system shall start every account update with an empty search form that holds no account from an earlier session, prompting 'Enter or update id of account to update' until an account's details have been retrieved, including after an update has completed or failed.

**As built today:** When the screen is sent on a first entry into the program, the system shall not fill the account number or account fields from saved data.

#### Acceptance criteria

1. When the screen is sent on a first entry into the program, the system shall not fill the account number or account fields from saved data. (rules APPA-BR-006)
2. GIVEN Arrival: from main menu WHEN the account update screen processes these inputs THEN The screen is sent without prefilled account values. (APPA-C01-AC-06; APPA-BR-006)

## Screens and components

### Update account (S-ACCOUNT-UPDATE)

Change an account and its customer in one form: fetch, edit, review the changes (every check runs and each failing field shows its own message), then confirm to save. Replaces the Enter / F5 / F12 state cycle with Review, Save and Discard buttons.

Prototype: `ui-reference/index.html#/S-ACCOUNT-UPDATE`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Find account | form | Only the account number is read until an account is fetched |  |  | APPA-REQ-F-001, APPA-REQ-F-004, APPA-REQ-F-005 |
| Account number | search | 11-digit account number; prefilled when opened from the account view and read-only once fetched | Blank: 'No input received'; not 11 digits or zero: 'Account Number if supplied must be a 11 digit Non-Zero Number' |  | APPA-REQ-F-003 |
| Status | message | Information: 'Enter or update id of account to display' before fetch, then 'Update account details presented above.' |  |  | APPA-REQ-F-002 |
| Account and customer details | form | Only fields the operator may change are editable; account number, customer ID and country are read-only; tab order follows the sections |  |  |  |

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
| APPA-BR-001 | Show blank search screen on first entry | formatting | WHEN the operator did not press PF3 and either is entering account update fresh with no account fetched or arrives from the main menu ('COMEN01C') for the first time, THE Account Update screen SHALL clear its working data, show the blank account search screen and wait for the operator's account number. | medium | app/cbl/COACTUPC.cbl:880-886, app/cbl/COACTUPC.cbl:921, app/cbl/COACTUPC.cbl:964-973, app/cbl/COACTUPC.cbl:1007-1019 |
| APPA-BR-002 | Prompt for account key on first entry | formatting | WHEN the account update screen is shown on first entry, including after a completed or failed update resets it, THE Account Update screen SHALL show the information message 'Enter or update id of account to update'. | medium | app/cbl/COACTUPC.cbl:2955-2959, app/cbl/COACTUPC.cbl:468-469, app/cbl/COACTUPC.cbl:964-973, app/cbl/COACTUPC.cbl:978-990 |
| APPA-BR-003 | Prompt for account key before details fetched | formatting | WHEN the account update screen is shown on first entry, or before an account's details have been retrieved, THE Account Update screen SHALL show the information message 'Enter or update id of account to update'. | medium | app/cbl/COACTUPC.cbl:2955-2961, app/cbl/COACTUPC.cbl:468-469, app/cbl/COACTUPC.cbl:2976 |
| APPA-BR-004 | Interpret entered account number | design note | WHEN the operator submits the account update screen with the account number entered as '*' or left blank, THE account update screen SHALL treat the account number as not supplied; otherwise it SHALL take the entered number as the account to look up. | medium | app/cbl/COACTUPC.cbl:1047, app/cbl/COACTUPC.cbl:1051-1058, app/cbl/COACTUPC.cbl:1060-1062 |
| APPA-BR-005 | Interpret entered account number | design note | WHEN account details have not yet been fetched, THE account update screen SHALL read only the account number and ignore every other field on the screen. | medium | app/cbl/COACTUPC.cbl:1047, app/cbl/COACTUPC.cbl:1051-1058, app/cbl/COACTUPC.cbl:1060-1062 |
| APPA-BR-006 | Choose which account values to display | formatting | WHEN the screen is sent on a first entry into the program, THE account update screen SHALL not fill the account number or account fields from saved data. | medium | app/cbl/COACTUPC.cbl:2649-2653, app/cbl/COACTUPC.cbl:2698-2725, app/cbl/COACTUPC.cbl:656-666, app/cbl/COACTUPC.cbl:2890-2895 |

### Worked examples

- APPA-BR-001: Came from = 'COMEN01C'; Key pressed = Enter → Blank account search screen is shown with 'Enter or update id of account to update'
- APPA-BR-002: Entry = first time from the menu → Message 'Enter or update id of account to update' is shown
- APPA-BR-003: Entry = from the main menu, option 2 → Screen shows 'Enter or update id of account to update'
- APPA-BR-003: Account details = not yet retrieved; Key pressed = Enter → Screen shows 'Enter or update id of account to update'
- APPA-BR-004: Account number entered = '*' → The account number is treated as not supplied (the later account check reports it).
- APPA-BR-006: Arrival = from main menu → The screen is sent without prefilled account values.

## Decision tables

None.

## Design notes

- APPA-BR-004: The search request needs one account-number input; a blank value or the placeholder '*' is normalised to 'no account number' before validation, any other value becomes the lookup key.
- APPA-BR-005: While the update is in its 'awaiting account' state the request model binds only the account number; the search form shows no editable detail fields, and any other submitted fields are dropped server-side.

## Open questions

- SME-062: When the account update screen cannot find the customer record for an account, should it stop retrieving details and block the operator from editing that account? (Business analyst, account servicing) On APPA-BR-002, APPA-BR-006, APPA-BR-003.
- SME-063: When an account update is saved, the account record is written first and then the customer record. If the customer write fails, must the account change be undone too, so that both are saved together or neither is? (Solution architect) On APPA-BR-002, APPA-BR-006, APPA-BR-003.
- SME-064: Which state and ZIP-code prefix combinations are valid (for example 'CA90', 'NY10'), what is the full list, and who maintains it? (Data governance) On APPA-BR-002, APPA-BR-006, APPA-BR-003.
- SME-065: Which telephone area codes are valid (the list runs from '201' to '989'), what is the full list, and how is it kept up to date? (Data governance) On APPA-BR-002, APPA-BR-006, APPA-BR-003.
- SME-066: When the date-checking service reports a problem with a date, the legacy system still marks the date as valid, so later checks such as 'date of birth cannot be in the future' still run. Should a date the service rejects be treated as invalid, or is accepting it intended? (Business analyst, account servicing) On APPA-BR-002, APPA-BR-006, APPA-BR-003.
- SME-067: Should operators be able to change an account's customer identifier on the account update screen? The legacy screen collects it and checks it for changes, but a note in the source says it is not editable. (Product owner, account administration) On APPA-BR-002, APPA-BR-006, APPA-BR-003.
- SME-068: On the account update screen, the error message says the account number must be an 11-digit non-zero number, but only blank, non-numeric and zero values are rejected. Should exactly 11 digits be required? (Business analyst, account servicing) On APPA-BR-002, APPA-BR-006, APPA-BR-003.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (7 in all).
