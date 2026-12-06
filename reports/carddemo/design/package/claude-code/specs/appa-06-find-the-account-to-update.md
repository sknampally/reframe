# Find the account to update (APPA-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk medium

## Introduction

Checks the account number an operator enters before any account or customer is looked up, so work only starts on a properly formed account. It must never fetch details for a missing, non-numeric, short or all-zero account number, and must never keep details from a previous account once a new search starts.

**User story:** As an operator, I want to enter an account number and have it checked before anything is fetched, so that I only work on a valid account and its customer.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C06-N-01**: The system shall, until an account is found, use only the account number entered as the account to look up, treating '*' or blank as not supplied, ignoring all other fields and discarding any account details held from before. (restates APPA-REQ-F-035, APPA-REQ-F-036)
- **APPA-C06-N-02**: The system shall look up an account only for an 11-digit, non-zero account number, showing 'No input received' when none is entered and 'Account Number if supplied must be a 11 digit Non-Zero Number' when the number is not 11 digits or is all zeros, with the account number field highlighted as in error. (restates APPA-REQ-F-037, APPA-REQ-F-038, APPA-REQ-F-039)

## Requirements

### Requirement 1: APPA-REQ-F-035 (design note)

**Business need (APPA-C06-N-01):** The system shall, until an account is found, use only the account number entered as the account to look up, treating '*' or blank as not supplied, ignoring all other fields and discarding any account details held from before.

**As built today:** When the operator submits the account update screen, the system shall treat an account number of '*' or blank as not supplied and otherwise use the entered account number as both the search key and the staged account number.

#### Acceptance criteria

1. When the operator submits the account update screen, the system shall treat an account number of '*' or blank as not supplied and otherwise use the entered account number as both the search key and the staged account number. (rules APPA-BR-061)
2. GIVEN Account number: 00000000001 WHEN the account update screen processes these inputs THEN Account 00000000001 is used as the search key. (APPA-C06-AC-01; APPA-BR-061)
3. GIVEN Account number: '*' WHEN the account update screen processes these inputs THEN The account number is treated as not entered. (APPA-C06-AC-02; APPA-BR-061)

### Requirement 2: APPA-REQ-F-036 (business rule)

**Business need (APPA-C06-N-01):** The system shall, until an account is found, use only the account number entered as the account to look up, treating '*' or blank as not supplied, ignoring all other fields and discarding any account details held from before.

**As built today:** While account details have not yet been fetched, the system shall read and check only the account number entered as the search key, ignore all other fields and clear any account details held from before.

#### Acceptance criteria

1. While account details have not yet been fetched, the system shall read and check only the account number entered as the search key, ignore all other fields and clear any account details held from before. (rules APPA-BR-062, APPA-BR-063, APPA-BR-064)
2. GIVEN Account details fetched: No; Account number: 00000000001; Credit limit: 5000 WHEN the account update screen processes these inputs THEN Only the account number is captured; the credit limit entry is ignored. (APPA-C06-AC-03; APPA-BR-062)
3. GIVEN Account number: (blank) WHEN the Account Update screen processes these inputs THEN Input error; message 'No input received' (APPA-C06-AC-04; APPA-BR-063)
4. GIVEN Account number: 00000000000 WHEN the Account Update screen processes these inputs THEN Input error; account not fetched (APPA-C06-AC-05; APPA-BR-063)
5. GIVEN Screen stage: waiting for an account number; Account number: 00000000001 WHEN the account update processes these inputs THEN Only the account number is checked; no other field is edited (APPA-C06-AC-06; APPA-BR-064) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: APPA-REQ-F-037 (business rule)

**Business need (APPA-C06-N-02):** The system shall look up an account only for an 11-digit, non-zero account number, showing 'No input received' when none is entered and 'Account Number if supplied must be a 11 digit Non-Zero Number' when the number is not 11 digits or is all zeros, with the account number field highlighted as in error.

**As built today:** If the account number is left blank or holds '*', then the system shall reject it, show the message 'No input received' and show '*' in red in the account number field.

#### Acceptance criteria

1. If the account number is left blank or holds '*', then the system shall reject it, show the message 'No input received' and show '*' in red in the account number field. (rules APPA-BR-065)
2. GIVEN Account number: (blank) WHEN the account update processes these inputs THEN Message 'No input received'; the field shows '*' in red (APPA-C06-AC-07; APPA-BR-065)

### Requirement 4: APPA-REQ-F-038 (business rule)

**Business need (APPA-C06-N-02):** The system shall look up an account only for an 11-digit, non-zero account number, showing 'No input received' when none is entered and 'Account Number if supplied must be a 11 digit Non-Zero Number' when the number is not 11 digits or is all zeros, with the account number field highlighted as in error.

**As built today:** If the account number is not all digits (including a number shorter than 11 digits) or is all zeros, then the system shall reject it with 'Account Number if supplied must be a 11 digit Non-Zero Number' and show the field in red.

#### Acceptance criteria

1. If the account number is not all digits (including a number shorter than 11 digits) or is all zeros, then the system shall reject it with 'Account Number if supplied must be a 11 digit Non-Zero Number' and show the field in red. (rules APPA-BR-066)
2. GIVEN Account number: ABC12345678 WHEN the account update processes these inputs THEN Rejected with the same message (APPA-C06-AC-08; APPA-BR-066)

### Requirement 5: APPA-REQ-F-039 (business rule)

**Business need (APPA-C06-N-02):** The system shall look up an account only for an 11-digit, non-zero account number, showing 'No input received' when none is entered and 'Account Number if supplied must be a 11 digit Non-Zero Number' when the number is not 11 digits or is all zeros, with the account number field highlighted as in error.

**As built today:** When the account number is an 11-digit number that is not zero, the system shall accept it and use it to look up the account and its customer.

#### Acceptance criteria

1. When the account number is an 11-digit number that is not zero, the system shall accept it and use it to look up the account and its customer. (rules APPA-BR-067)
2. GIVEN Account number: 00000000001 WHEN the account update processes these inputs THEN Accepted; account 00000000001 is read and its details shown (APPA-C06-AC-09; APPA-BR-067)

## Screens and components

### Update account (S-ACCOUNT-UPDATE)

Change an account and its customer in one form: fetch, edit, review the changes (every check runs and each failing field shows its own message), then confirm to save. Replaces the Enter / F5 / F12 state cycle with Review, Save and Discard buttons.

Prototype: `ui-reference/index.html#/S-ACCOUNT-UPDATE`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Find account | form | Only the account number is read until an account is fetched |  |  | APPA-REQ-F-036 |
| Account number | search | 11-digit account number; prefilled when opened from the account view and read-only once fetched | Blank: 'No input received'; not 11 digits or zero: 'Account Number if supplied must be a 11 digit Non-Zero Number' |  | APPA-REQ-F-035, APPA-REQ-F-037, APPA-REQ-F-038, APPA-REQ-F-039 |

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
| APPA-BR-061 | Interpret entered account number | design note | WHEN the operator submits the account update screen, THE account update screen SHALL treat an account number of '*' or blank as not supplied and otherwise use the entered account number as both the search key and the staged account number. | medium | app/cbl/COACTUPC.cbl:1047, app/cbl/COACTUPC.cbl:1051-1062, app/cbl/COACTUPC.cbl:654-658 |
| APPA-BR-062 | Interpret entered account number | design note | WHEN account details have not yet been fetched, THE account update screen SHALL read only the account number from the screen and ignore all other fields. | medium | app/cbl/COACTUPC.cbl:1047, app/cbl/COACTUPC.cbl:1051-1062, app/cbl/COACTUPC.cbl:654-658 |
| APPA-BR-063 | Skip edits when nothing to validate | business rule | WHEN account details have not yet been fetched, THE Account Update screen SHALL check only the account number entered as the search key and SHALL not check any other field. | high | app/cbl/COACTUPC.cbl:1429-1476, app/cbl/COACTUPC.cbl:1671-1675, app/cbl/COACTUPC.cbl:1681-1779, app/cbl/COACTUPC.cbl:168-170 |
| APPA-BR-064 | Validate search key before fetching | business rule | WHEN no account details have been fetched yet, THE account update SHALL check only the account number entered as the search key and clear any account details held from before. | high | app/cbl/COACTUPC.cbl:1050-1057, app/cbl/COACTUPC.cbl:1429-1447, app/cbl/COACTUPC.cbl:1783-1818, app/cbl/COACTUPC.cbl:479-490 |
| APPA-BR-065 | Validate account number search key | business rule | WHEN the account number is left blank or holds '*', THE account update SHALL reject it, show the message 'No input received' and show '*' in red in the account number field. | high | app/cbl/COACTUPC.cbl:1050-1057, app/cbl/COACTUPC.cbl:1429-1447, app/cbl/COACTUPC.cbl:1783-1818, app/cbl/COACTUPC.cbl:479-490 |
| APPA-BR-066 | Validate account number search key | business rule | WHEN the account number is not all digits (including a number shorter than 11 digits) or is all zeros, THE account update SHALL reject it with 'Account Number if supplied must be a 11 digit Non-Zero Number' and show the field in red. | high | app/cbl/COACTUPC.cbl:1050-1057, app/cbl/COACTUPC.cbl:1429-1447, app/cbl/COACTUPC.cbl:1783-1818, app/cbl/COACTUPC.cbl:479-490 |
| APPA-BR-067 | Validate account number search key | business rule | WHEN the account number is an 11-digit number that is not zero, THE account update SHALL accept it and use it to look up the account and its customer. | high | app/cbl/COACTUPC.cbl:1050-1057, app/cbl/COACTUPC.cbl:1429-1447, app/cbl/COACTUPC.cbl:1783-1818, app/cbl/COACTUPC.cbl:479-490 |

### Worked examples

- APPA-BR-061: Account number = 00000000001 → Account 00000000001 is used as the search key.
- APPA-BR-061: Account number = '*' → The account number is treated as not entered.
- APPA-BR-062: Account details fetched = No; Account number = 00000000001; Credit limit = 5000 → Only the account number is captured; the credit limit entry is ignored.
- APPA-BR-063: Account number = (blank) → Input error; message 'No input received'
- APPA-BR-063: Account number = 00000000000 → Input error; account not fetched
- APPA-BR-064: Screen stage = waiting for an account number; Account number = 00000000001 → Only the account number is checked; no other field is edited
- APPA-BR-065: Account number = (blank) → Message 'No input received'; the field shows '*' in red
- APPA-BR-066: Account number = ABC12345678 → Rejected with the same message
- APPA-BR-067: Account number = 00000000001 → Accepted; account 00000000001 is read and its details shown

## Decision tables

#### Account number search key

| Account number entered | Result | Rule |
|---|---|---|
| blank or '*' | Reject: 'No input received', '*' shown in red | APPA-BR-065 |
| not all digits (including shorter than 11 digits) | Reject: 'Account Number if supplied must be a 11 digit Non-Zero Number', field in red | APPA-BR-066 |
| all zeros | Reject: 'Account Number if supplied must be a 11 digit Non-Zero Number', field in red | APPA-BR-066 |
| 11-digit number, not zero | Accept and look up the account and its customer | APPA-BR-067 |


## Design notes

- APPA-BR-061: Normalise blank or '*' to 'no account number'; otherwise the entered value is both the lookup key and the account number held in the update session.
- APPA-BR-062: In the 'awaiting account' state bind only the account number from the request and reset the session's account and customer snapshot before the lookup.

## Open questions

- SME-067: Should operators be able to change an account's customer identifier on the account update screen? The legacy screen collects it and checks it for changes, but a note in the source says it is not editable. (Product owner, account administration) On APPA-BR-062.
- SME-070: On the account update screen, is the account number mandatory? The error text says it is checked only 'if supplied', yet a blank entry is rejected. Which message should a blank entry show? (Business analyst) On APPA-BR-067.
- DEF-035: Confirm this is deliberate: Because text fields are compared ignoring case and surrounding spaces, a correction that only changes capitalisation (e.g. 'smith' to 'Smith') is reported as 'No change detected' and cannot be saved. (Subject-matter expert) On APPA-BR-063.
- DEF-036: Is this intended? For a blank account number, the specific message 'Account number not provided' is always overwritten by the general 'No input received' before the screen is sent, so the specific message never shows. (Subject-matter expert) On APPA-BR-065, APPA-BR-067.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (9 in all).
