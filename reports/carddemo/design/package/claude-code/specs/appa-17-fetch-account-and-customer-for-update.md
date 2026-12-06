# Fetch account and customer for update (APPA-C17)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk high

## Introduction

Loads an account and its customer by account number for editing. It goes from the account to its customer and card, then reads the account and the customer. Cancelling reloads the stored values and drops unsaved edits. It must never show details for an account with no customer link or with a missing customer, and must say clearly which lookup failed.

**User story:** As a staff user, I want to bring up an account and its customer by account number on the account update screen, so that I can review and edit their profile.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C17-N-01**: The system shall find an account's customer and card from the account number, then load the account and that customer, so that their details can be shown for editing. (restates APPA-REQ-F-090)
- **APPA-C17-N-02**: The system shall reload the stored account and customer details whenever a new account number is entered or the user cancels their changes, dropping any unsaved edits. (restates APPA-REQ-F-091)
- **APPA-C17-N-03**: The system shall not show details for an account that has no customer link, and shall report it with 'Account:<account number> not found in Cross ref file. Resp:<code> Reas:<code>'. (restates APPA-REQ-F-092)
- **APPA-C17-N-04**: The system shall report an account missing from the account records with 'Account:<account number> not found in Acct Master file.Resp:<code> Reas:<code>', and still show the details if the customer is found. (restates APPA-REQ-F-093)
- **APPA-C17-N-05**: The system shall not show details when the linked customer is missing, and shall report it with 'CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>' unless an earlier message is already shown. (restates APPA-REQ-F-094)
- **APPA-C17-N-06**: The system shall treat any other failure to read the customer link, account or customer as a failed lookup, and report it with 'File Error: READ on <file> returned RESP <code>,RESP2 <code>'. (restates APPA-REQ-F-095)

## Requirements

### Requirement 1: APPA-REQ-F-090 (business rule)

**Business need (APPA-C17-N-01):** The system shall find an account's customer and card from the account number, then load the account and that customer, so that their details can be shown for editing.

**As built today:** When a valid account number is submitted to fetch an account for update, or the user presses F12 to cancel changes, the system shall look up the card cross-reference by account number to get the customer id and card number, then read the account master, then read the customer master by that customer id.

#### Acceptance criteria

1. When a valid account number is submitted to fetch an account for update, or the user presses F12 to cancel changes, the system shall look up the card cross-reference by account number to get the customer id and card number, then read the account master, then read the customer master by that customer id. (rules APPA-BR-121)
2. GIVEN Account number: 00000000042; Cross-reference: customer 000000042, card 4111111111111111; Account and customer records: both exist WHEN the Account Update screen processes these inputs THEN The account and customer details are fetched, kept as the snapshot that later edits are compared against, and shown for update. (APPA-C17-AC-01; APPA-BR-121) *Legacy interaction: F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: APPA-REQ-F-091 (business rule)

**Business need (APPA-C17-N-02):** The system shall reload the stored account and customer details whenever a new account number is entered or the user cancels their changes, dropping any unsaved edits.

**As built today:** When no account is yet on screen and the user enters a valid account number, or the user presses F12 after details were shown, the system shall read the account and customer records again and, when the customer is found, show the details for editing (state 'S'), dropping any unsaved edits.

#### Acceptance criteria

1. When no account is yet on screen and the user enters a valid account number, or the user presses F12 after details were shown, the system shall read the account and customer records again and, when the customer is found, show the details for editing (state 'S'), dropping any unsaved edits. (rules APPA-BR-122)
2. GIVEN Screen state: no account fetched; Account number: 00000000001 (exists, customer found); Key: Enter WHEN the account update screen processes these inputs THEN Account and customer details are shown for editing (state 'S'). (APPA-C17-AC-02; APPA-BR-122) *Legacy interaction: F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Screen state: 'N' (changes validated, awaiting F5); Key: F12 WHEN the account update screen processes these inputs THEN The stored account and customer are re-read and shown unchanged in state 'S'; the pending edits are discarded. (APPA-C17-AC-03; APPA-BR-122) *Legacy interaction: F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: APPA-REQ-F-092 (business rule)

**Business need (APPA-C17-N-03):** The system shall not show details for an account that has no customer link, and shall report it with 'Account:<account number> not found in Cross ref file. Resp:<code> Reas:<code>'.

**As built today:** If the account number is not in the card cross-reference, then the system shall show 'Account:<account number> not found in Cross ref file. Resp:<code> Reas:<code>', stop the lookup and not show the details.

#### Acceptance criteria

1. If the account number is not in the card cross-reference, then the system shall show 'Account:<account number> not found in Cross ref file. Resp:<code> Reas:<code>', stop the lookup and not show the details. (rules APPA-BR-123)
2. GIVEN Account number 00000000099 has no card cross-reference entry WHEN The user enters 00000000099 on the Update account screen to fetch it THEN The message 'Account:00000000099 not found in Cross ref file. Resp:<code> Reas:<code>' is shown, no account or customer is read, and no details are shown (APPA-C17-AC-04; APPA-BR-123)

### Requirement 4: APPA-REQ-F-093 (business rule)

**Business need (APPA-C17-N-04):** The system shall report an account missing from the account records with 'Account:<account number> not found in Acct Master file.Resp:<code> Reas:<code>', and still show the details if the customer is found.

**As built today:** If the account number is not in the account master, then the system shall show 'Account:<account number> not found in Acct Master file.Resp:<code> Reas:<code>', still read the customer and, if the customer is found, show the details screen.

#### Acceptance criteria

1. If the account number is not in the account master, then the system shall show 'Account:<account number> not found in Acct Master file.Resp:<code> Reas:<code>', still read the customer and, if the customer is found, show the details screen. (rules APPA-BR-124)
2. GIVEN Account number 00000000011 has a cross-reference entry for a customer that exists, but no account record WHEN The user fetches account 00000000011 for update THEN 'Account:00000000011 not found in Acct Master file.Resp:<code> Reas:<code>' is shown, the customer is still read, and the details are shown (APPA-C17-AC-05; APPA-BR-124)

### Requirement 5: APPA-REQ-F-094 (business rule)

**Business need (APPA-C17-N-05):** The system shall not show details when the linked customer is missing, and shall report it with 'CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>' unless an earlier message is already shown.

**As built today:** If the customer named in the cross-reference is not in the customer master, then the system shall show 'CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>' (unless an earlier message is already set) and not show the details.

#### Acceptance criteria

1. If the customer named in the cross-reference is not in the customer master, then the system shall show 'CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>' (unless an earlier message is already set) and not show the details. (rules APPA-BR-125)
2. GIVEN Account 00000000011 is in the cross-reference and the account records, but its customer id 000000050 is not in the customer records WHEN The user fetches account 00000000011 for update THEN 'CustId:000000050 not found in customer master.Resp: <code> REAS:<code>' is shown and the details are not shown (APPA-C17-AC-06; APPA-BR-125)
3. GIVEN Neither the account record nor the customer record is found, so the account not-found message is already set WHEN The user fetches the account for update THEN The account not-found message stays as the message shown, and the details are not shown (APPA-C17-AC-07; APPA-BR-125)

### Requirement 6: APPA-REQ-F-095 (error handling)

**Business need (APPA-C17-N-06):** The system shall treat any other failure to read the customer link, account or customer as a failed lookup, and report it with 'File Error: READ on <file> returned RESP <code>,RESP2 <code>'.

**As built today:** If a read of the cross-reference (CXACAIX), account master (ACCTDAT) or customer master (CUSTDAT) fails for a reason other than not found, then the system shall show 'File Error: READ on <file> returned RESP <code>,RESP2 <code>' and treat the lookup as failed.

#### Acceptance criteria

1. If a read of the cross-reference (CXACAIX), account master (ACCTDAT) or customer master (CUSTDAT) fails for a reason other than not found, then the system shall show 'File Error: READ on <file> returned RESP <code>,RESP2 <code>' and treat the lookup as failed. (rules APPA-BR-126)
2. GIVEN Reading the account records fails for a reason other than not found WHEN The user fetches an account for update THEN 'File Error: READ on ACCTDAT returned RESP <code>,RESP2 <code>' is shown and the lookup is treated as failed (APPA-C17-AC-08; APPA-BR-126)

## Screens and components

### Update account (S-ACCOUNT-UPDATE)

Change an account and its customer in one form: fetch, edit, review the changes (every check runs and each failing field shows its own message), then confirm to save. Replaces the Enter / F5 / F12 state cycle with Review, Save and Discard buttons.

Prototype: `ui-reference/index.html#/S-ACCOUNT-UPDATE`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Fetch account | button | Reads the cross-reference, account and customer for editing |  |  | APPA-REQ-F-090, APPA-REQ-F-091 |
| Lookup error | message | Error: 'Account:<account number> not found in Cross ref file.', 'Account:<account number> not found in Acct Master file.', 'CustId:<customer id> not found in customer master.' or 'File Error: READ on <file> ...' |  |  | APPA-REQ-F-092, APPA-REQ-F-093, APPA-REQ-F-094, APPA-REQ-F-095 |
| Discard changes | button | Re-reads the account and customer and shows the stored values |  |  | APPA-REQ-F-090, APPA-REQ-F-091 |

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
| APPA-BR-121 | Retrieve account and customer for update | business rule | WHEN a valid account number is submitted to fetch an account for update (or the user presses F12 to cancel changes), THE Account Update screen SHALL look up the card cross-reference by account number to get the customer id and card number, then read the account master, then read the customer master by that customer id. | high | app/cbl/COACTUPC.cbl:3608-3649, app/cbl/COACTUPC.cbl:3650-3699, app/cbl/COACTUPC.cbl:3700-3749, app/cbl/COACTUPC.cbl:3751-3798 |
| APPA-BR-122 | Fetch account details for editing | business rule | WHEN no account is yet on screen and the user enters a valid account number, or the user presses F12 after details were shown, THE account update screen SHALL read the account and customer records again and, when the customer is found, show the details for editing (state 'S'), dropping any unsaved edits. | high | app/cbl/COACTUPC.cbl:654-668, app/cbl/COACTUPC.cbl:897-910, app/cbl/COACTUPC.cbl:975-1016, app/cbl/COACTUPC.cbl:1429-1475 |
| APPA-BR-123 | Look up customer via card cross-reference | business rule | WHEN the account number is not in the card cross-reference, THE Account Update screen SHALL show 'Account:<account number> not found in Cross ref file. Resp:<code> Reas:<code>', stop the lookup and not show the details. | high | app/cbl/COACTUPC.cbl:3608-3649, app/cbl/COACTUPC.cbl:3650-3699, app/cbl/COACTUPC.cbl:3700-3749, app/cbl/COACTUPC.cbl:3751-3798 |
| APPA-BR-124 | Read account master record | business rule | WHEN the account number is not in the account master, THE Account Update screen SHALL show 'Account:<account number> not found in Acct Master file.Resp:<code> Reas:<code>', but it SHALL still read the customer and, if the customer is found, show the details screen. | high | app/cbl/COACTUPC.cbl:3608-3649, app/cbl/COACTUPC.cbl:3650-3699, app/cbl/COACTUPC.cbl:3700-3749, app/cbl/COACTUPC.cbl:3751-3798 |
| APPA-BR-125 | Read customer master record | business rule | WHEN the customer named in the cross-reference is not in the customer master, THE Account Update screen SHALL show 'CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>' (unless an earlier message is already set) and not show the details. | high | app/cbl/COACTUPC.cbl:3608-3649, app/cbl/COACTUPC.cbl:3650-3699, app/cbl/COACTUPC.cbl:3700-3749, app/cbl/COACTUPC.cbl:3751-3798 |
| APPA-BR-126 | Look up customer via card cross-reference | error handling | WHEN a read of the cross-reference (CXACAIX), account master (ACCTDAT) or customer master (CUSTDAT) fails for a reason other than not found, THE Account Update screen SHALL show 'File Error: READ on <file> returned RESP <code>,RESP2 <code>' and treat the lookup as failed. | high | app/cbl/COACTUPC.cbl:3608-3649, app/cbl/COACTUPC.cbl:3650-3699, app/cbl/COACTUPC.cbl:3700-3749, app/cbl/COACTUPC.cbl:3751-3798 |

### Worked examples

- APPA-BR-121: Account number = 00000000042; Cross-reference = customer 000000042, card 4111111111111111; Account and customer records = both exist → The account and customer details are fetched, kept as the snapshot that later edits are compared against, and shown for update.
- APPA-BR-122: Screen state = no account fetched; Account number = 00000000001 (exists, customer found); Key = Enter → Account and customer details are shown for editing (state 'S').
- APPA-BR-122: Screen state = 'N' (changes validated, awaiting F5); Key = F12 → The stored account and customer are re-read and shown unchanged in state 'S'; the pending edits are discarded.

## Decision tables

#### Account update fetch outcome by record found

| Account in card cross-reference | Account in account master | Customer in customer master | What the account update screen shows | Rule |
|---|---|---|---|---|
| No | - | - | Show 'Account:<account number> not found in Cross ref file...', stop the lookup, details not shown | APPA-BR-123 |
| Yes | No | Yes | Show 'Account:<account number> not found in Acct Master file...' and still show the details screen | APPA-BR-124 |
| Yes | - | No | Show 'CustId:<customer id> not found in customer master...' unless an earlier message is set; details not shown | APPA-BR-125 |
| Yes | Yes | Yes | Show the details for editing (state 'S') | APPA-BR-122 |


## Design notes

None.

## Open questions

- SME-072: Do the stages of an account update as described (find the account, edit, validate, confirm, save) and the moves between them match how account updates should work? (Business analyst) On APPA-BR-122.
- DEF-039: Is this intended? After the account master read fails, the lookup does not stop: the check tests a message ('Did not find this account in account master file') whose SET is commented out, so the customer is still read and, if found, the fetched data is stored and the details screen is shown for an account that is not in the account master. The same dead check follows the customer read, so the store step runs even when the customer is missing (details are then hidden because the customer-found flag is not set). (Subject-matter expert) On APPA-BR-125, APPA-BR-126.
- DEF-056: Is this intended? When F5 save cannot lock the customer record (or any save error arrives while another message is already set), the save outcome matches none of the lock, update-failed or changed-by-someone cases and falls to 'otherwise', so the screen is marked 'C' and shows 'Changes committed to database' although nothing was rewritten. Separately, the decision's branch for state 'C' is unreachable because the main program resets 'C' first. (Subject-matter expert) On APPA-BR-122.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (8 in all).
