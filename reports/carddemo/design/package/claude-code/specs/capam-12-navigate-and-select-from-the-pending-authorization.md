# Navigate and select from the pending authorization list (CAPAM-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Card Authorization and Pending Authorization Management · runs as online · risk medium

## Introduction

Lets the customer service operator search for an account, page the list, open the details of one listed authorization by selecting it with 'S', or go back to the main menu from the Pending authorizations screen. Only a valid selection on a listed authorization may open Authorization details. Any other selection must be rejected with a clear message.

**User story:** As a customer service operator, I want to use function keys and a selection code on the summary screen, so that I can open an authorization's details or leave to the main menu.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C12-N-01**: The system shall let the operator leave the pending authorizations screen for the main menu, clearing the screen's context. (restates CAPAM-REQ-F-099)
- **CAPAM-C12-N-02**: The system shall let the operator search for an account, which validates the account and any selection, and move to the previous or next page. Any other action shall be rejected with 'Invalid key pressed. Please see below...' and the focus on the account number. (restates CAPAM-REQ-F-100, CAPAM-REQ-F-101)
- **CAPAM-C12-N-03**: The system shall open Authorization details for the first listed authorization the operator marks with 'S' or 's', and for a numeric account remember that account for the session. (restates CAPAM-REQ-F-102, CAPAM-REQ-F-103)
- **CAPAM-C12-N-04**: The system shall reject any selection value other than 'S' or 's' with 'Invalid selection. Valid value is S' and show the account's authorization list again. (restates CAPAM-REQ-F-104)

## Requirements

### Requirement 1: CAPAM-REQ-F-099 (legacy interaction)

**Business need (CAPAM-C12-N-01):** The system shall let the operator leave the pending authorizations screen for the main menu, clearing the screen's context.

**As built today:** When the operator presses PF3 on the pending authorization summary screen, the system shall transfer to the main menu, recording transaction 'CPVS' and program 'COPAUS0C' as where it came from and resetting the context to 0.

#### Acceptance criteria

1. When the operator presses PF3 on the pending authorization summary screen, the system shall transfer to the main menu, recording transaction 'CPVS' and program 'COPAUS0C' as where it came from and resetting the context to 0. (rules CAPAM-BR-106)
2. GIVEN the operator is on Pending authorizations for account 00000000001 WHEN the operator selects Exit THEN the main menu opens, Pending authorizations is recorded as the screen the operator came from, and the screen's context is reset to 0 (CAPAM-C12-AC-04; CAPAM-BR-106)

### Requirement 2: CAPAM-REQ-F-100 (legacy interaction)

**Business need (CAPAM-C12-N-02):** The system shall let the operator search for an account, which validates the account and any selection, and move to the previous or next page. Any other action shall be rejected with 'Invalid key pressed. Please see below...' and the focus on the account number.

**As built today:** When the operator presses Enter, the system shall validate the account and any selection and redisplay with the account number shown (blank if invalid), and PF7 shall show the previous page and PF8 the next page.

#### Acceptance criteria

1. When the operator presses Enter, the system shall validate the account and any selection and redisplay with the account number shown (blank if invalid), and PF7 shall show the previous page and PF8 the next page. (rules CAPAM-BR-107)
2. GIVEN the operator has typed account 00000000001 on Pending authorizations WHEN the operator selects Search THEN the account and any selection are validated and the screen is shown again with 00000000001 in the Account ID (CAPAM-C12-AC-05; CAPAM-BR-107)
3. GIVEN the operator has typed an invalid Account ID 'ABC' WHEN the operator selects Search THEN the screen is shown again with the Account ID blank (CAPAM-C12-AC-06; CAPAM-BR-107)
4. GIVEN the list is on page 2 of an account's pending authorizations WHEN the operator selects Previous, and later Next THEN Previous shows page 1 and Next shows page 2 again (CAPAM-C12-AC-07; CAPAM-BR-107)

### Requirement 3: CAPAM-REQ-F-101 (legacy interaction)

**Business need (CAPAM-C12-N-02):** The system shall let the operator search for an account, which validates the account and any selection, and move to the previous or next page. Any other action shall be rejected with 'Invalid key pressed. Please see below...' and the focus on the account number.

**As built today:** If the operator presses a key other than Enter, PF3, PF7 or PF8 on the pending authorization list, then the system shall flag an error and redisplay with the message 'Invalid key pressed. Please see below...' and the cursor on the account number.

#### Acceptance criteria

1. If the operator presses a key other than Enter, PF3, PF7 or PF8 on the pending authorization list, then the system shall flag an error and redisplay with the message 'Invalid key pressed. Please see below...' and the cursor on the account number. (rules CAPAM-BR-108, CAPAM-BR-109)
2. GIVEN the operator is on Pending authorizations WHEN the operator triggers an action other than Search, Exit, Previous or Next THEN an error is flagged, the screen shows 'Invalid key pressed. Please see below...' and the focus is on the account number (CAPAM-C12-AC-08; CAPAM-BR-108, CAPAM-BR-109)

### Requirement 4: CAPAM-REQ-F-102 (business rule)

**Business need (CAPAM-C12-N-03):** The system shall open Authorization details for the first listed authorization the operator marks with 'S' or 's', and for a numeric account remember that account for the session.

**As built today:** When the operator presses Enter with a numeric account number, the system shall remember that account for the session and take the selection code and authorization key from the first of the five list rows (top to bottom) that has an entry, clearing the selection if no row has an entry.

#### Acceptance criteria

1. When the operator presses Enter with a numeric account number, the system shall remember that account for the session and take the selection code and authorization key from the first of the five list rows (top to bottom) that has an entry, clearing the selection if no row has an entry. (rules CAPAM-BR-110)
2. GIVEN Account number: 00000000001; Row 2 selection: X; Row 4 selection: S WHEN the Pending Authorization Summary processes these inputs THEN Only row 2 is used (code 'X', row 2's key); row 4 is ignored (CAPAM-C12-AC-01; CAPAM-BR-110) *Legacy interaction: Enter, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Account number: 00000000001; All row selections: (blank) WHEN the Pending Authorization Summary processes these inputs THEN No authorization is selected and the list for account 00000000001 is shown again (CAPAM-C12-AC-02; CAPAM-BR-110) *Legacy interaction: Enter, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: CAPAM-REQ-F-103 (legacy interaction)

**Business need (CAPAM-C12-N-03):** The system shall open Authorization details for the first listed authorization the operator marks with 'S' or 's', and for a numeric account remember that account for the session.

**As built today:** When the selection code is 'S' or 's' with a valid account and the selected row has an authorization key, the system shall open the authorization detail screen for that authorization, recording COPAUS0C, transaction CPVS, as the caller and marking the detail screen as being entered for the first time.

#### Acceptance criteria

1. When the selection code is 'S' or 's' with a valid account and the selected row has an authorization key, the system shall open the authorization detail screen for that authorization, recording COPAUS0C, transaction CPVS, as the caller and marking the detail screen as being entered for the first time. (rules CAPAM-BR-111, CAPAM-BR-112)
2. GIVEN valid account 00000000001 with authorizations listed, and the operator has entered 's' against the second row WHEN the operator selects Search THEN Authorization details opens for the second row's authorization, as a first entry, with Pending authorizations recorded as the caller (CAPAM-C12-AC-09; CAPAM-BR-111, CAPAM-BR-112)

### Requirement 6: CAPAM-REQ-F-104 (business rule)

**Business need (CAPAM-C12-N-04):** The system shall reject any selection value other than 'S' or 's' with 'Invalid selection. Valid value is S' and show the account's authorization list again.

**As built today:** If the selection code is anything other than 'S' or 's', then the system shall show the message 'Invalid selection. Valid value is S' and display the account's authorization list again.

#### Acceptance criteria

1. If the selection code is anything other than 'S' or 's', then the system shall show the message 'Invalid selection. Valid value is S' and display the account's authorization list again. (rules CAPAM-BR-113, CAPAM-BR-112)
2. GIVEN Row 2 selection: X WHEN the Pending Authorization Summary processes these inputs THEN 'Invalid selection. Valid value is S' is shown and the list is displayed again (CAPAM-C12-AC-03; CAPAM-BR-113)

## Screens and components

### Pending authorizations (S-PENDING-AUTHS)

Look up an account and see together its customer, limits, balances, approved/declined totals and its pending authorizations in a paged table; open one with a row action.

Prototype: `ui-reference/index.html#/S-PENDING-AUTHS`. Replaces the legacy screens COPAU0A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Find an account | form |  |  |  | CAPAM-REQ-F-100, CAPAM-REQ-F-102 |
| View details | button | Row action on each authorization; replaces typing S, so no selection code can be invalid | No selection letter is typed; the action exists only on rows that hold an authorization (legacy 'Invalid selection. Valid value is S'). | S-AUTH-DETAIL | CAPAM-REQ-F-103, CAPAM-REQ-F-104 |
| Back to main navigation | link |  |  | S-APP-SHELL | CAPAM-REQ-F-099 |
| Page message | message | Errors and notices, announced to screen readers, saying what to fix | Only the shortcuts shown act; any other key changes nothing and the page says 'Invalid key pressed. Please see below...' with focus on Account ID. |  | CAPAM-REQ-F-101 |

Also in its journeys, with nothing of this capability: Authorization details (S-AUTH-DETAIL).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CAPAM-BR-106 Route operator key on re-entry: an exit key, session plumbing.
- CAPAM-BR-107 Route operator key on re-entry: a paging key, session plumbing.
- CAPAM-BR-108 Reject unsupported function key: an unsupported key, a paging key.
- CAPAM-BR-109 Route operator key on re-entry: an unsupported key, a paging key, session plumbing.
- CAPAM-BR-111 Open selected authorization details: session plumbing.
- CAPAM-BR-112 Route operator key on re-entry: an exit key, session plumbing.

## Data models

#### CVACT01Y

File record of COPAUS0C. Source: `app/cpy/CVACT01Y.cpy`.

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

File record of COPAUS0C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVCUS01Y

File record of COPAUS0C. Source: `app/cpy/CVCUS01Y.cpy`.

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

- CIPAUDTY (working storage of COPAUS0C): see data-contracts.md.
- CIPAUSMY (working storage of COPAUS0C): see data-contracts.md.
- COCOM01Y (working storage of COPAUS0C): see data-contracts.md.
- COTTL01Y (working storage of COPAUS0C): see data-contracts.md.
- CSDAT01Y (working storage of COPAUS0C): see data-contracts.md.
- CSMSG01Y (working storage of COPAUS0C): see data-contracts.md.
- CSMSG02Y (working storage of COPAUS0C): see data-contracts.md.
- CVACT02Y (working storage of COPAUS0C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CAPAM-BR-106 | Route operator key on re-entry | legacy interaction | WHEN the operator presses PF3 on the pending authorization summary screen, THE screen SHALL transfer to the main menu (COMEN01C), recording transaction 'CPVS' and program 'COPAUS0C' as where it came from and resetting the context to 0. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:33-36, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:221-250, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:285-332, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:665-677 |
| CAPAM-BR-107 | Route operator key on re-entry | legacy interaction | WHEN the operator presses Enter, THE pending authorization summary screen SHALL validate the account and any selection, redisplay with the account number shown (blank if invalid); PF7 SHALL show the previous page and PF8 the next page. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:33-36, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:221-250, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:285-332, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:665-677 |
| CAPAM-BR-108 | Reject unsupported function key | legacy interaction | WHEN the operator presses a key other than Enter, PF3, PF7 or PF8 on the pending authorization list, THE Authorization Summary screen SHALL redisplay with the message 'Invalid key pressed. Please see below...' and the cursor on the account number. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:245-250, app/cpy/CSMSG01Y.cpy:20-21 |
| CAPAM-BR-109 | Route operator key on re-entry | legacy interaction | WHEN the operator presses any key other than Enter, PF3, PF7 or PF8, THE pending authorization summary screen SHALL flag an error and show 'Invalid key pressed. Please see below...'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:33-36, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:221-250, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:285-332, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:665-677 |
| CAPAM-BR-110 | Capture account and selected authorization row | business rule | WHEN the operator presses Enter with a numeric account number, THE Pending Authorization Summary SHALL remember that account for the session and take the selection code and authorization key from the first of the five list rows (top to bottom) that has an entry; if no row has an entry, it SHALL clear the selection. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:282-309, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:310-332, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:337, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:33-36 |
| CAPAM-BR-111 | Open selected authorization details | legacy interaction | WHEN the selection code is 'S' or 's' and the selected row has an authorization key, THE Pending Authorization Summary SHALL open the authorization detail screen (COPAUS1C) for that authorization, recording itself (COPAUS0C, transaction CPVS) as the caller and marking the detail screen as being entered for the first time. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:282-309, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:310-332, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:337, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:33-36 |
| CAPAM-BR-112 | Route operator key on re-entry | legacy interaction | WHEN the operator enters 'S' or 's' against a listed authorization and presses Enter with a valid account, THE pending authorization summary screen SHALL transfer to the authorization detail screen (COPAUS1C) for that authorization; any other selection value SHALL show 'Invalid selection. Valid value is S'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:33-36, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:221-250, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:285-332, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:665-677 |
| CAPAM-BR-113 | Reject invalid selection code | business rule | WHEN the selection code is anything other than 'S' or 's', THE Pending Authorization Summary SHALL show the message 'Invalid selection. Valid value is S' and display the account's authorization list again. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:282-309, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:310-332, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:337, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:33-36 |

### Worked examples

- CAPAM-BR-106: Key = PF3 → Main menu COMEN01C is shown
- CAPAM-BR-107: Key = Enter; Account ID = 00000000001 → Screen redisplayed with account 00000000001 and its authorizations
- CAPAM-BR-107: Key = PF8 → Next page of authorizations shown
- CAPAM-BR-108: key pressed = PF5 → Screen shows 'Invalid key pressed. Please see below...' with the cursor on the account number.
- CAPAM-BR-109: Key = PF5 → Message 'Invalid key pressed. Please see below...'
- CAPAM-BR-110: Account number = 00000000001; Row 2 selection = X; Row 4 selection = S → Only row 2 is used (code 'X', row 2's key); row 4 is ignored
- CAPAM-BR-110: Account number = 00000000001; All row selections = (blank) → No authorization is selected and the list for account 00000000001 is shown again
- CAPAM-BR-111: Row 3 selection = S; Row 3 authorization key = a key from the current page → The detail screen COPAUS1C opens for row 3's authorization
- CAPAM-BR-111: Row 1 selection = s → The lower-case 's' is accepted and the detail screen COPAUS1C opens for row 1's authorization
- CAPAM-BR-112: Row 2 selection = S → Detail screen for the authorization in row 2
- CAPAM-BR-112: Row 1 selection = X → Message 'Invalid selection. Valid value is S'
- CAPAM-BR-113: Row 2 selection = X → 'Invalid selection. Valid value is S' is shown and the list is displayed again

## Decision tables

#### Summary screen key routing

| Key pressed | Action | Rule |
|---|---|---|
| PF3 | Transfer to main menu | CAPAM-BR-106 |
| Enter | Validate account and selection, redisplay | CAPAM-BR-107 |
| PF7 | Show previous page | CAPAM-BR-107 |
| PF8 | Show next page | CAPAM-BR-107 |
| Any other key | 'Invalid key pressed. Please see below...' | CAPAM-BR-108 |
| Any other key | 'Invalid key pressed. Please see below...' | CAPAM-BR-109 |

#### Authorization row selection on Enter

| Selection code | Selected row has authorization key | Action | Rule |
|---|---|---|---|
| 'S' or 's' | Yes | Open authorization detail screen | CAPAM-BR-111 |
| 'S' or 's' | Yes | Open authorization detail screen | CAPAM-BR-112 |
| Other value | - | 'Invalid selection. Valid value is S' and list redisplayed | CAPAM-BR-113 |
| 'S' or 's' | No | **Gap:** No rule says what happens when 'S' is entered but the selected row holds no authorization key. | |


## Design notes

None.

## Open questions

- SME-143: On the pending-authorization list screen, where should PF3 take the user, and what information should be passed along? (Business analyst) On CAPAM-BR-108, CAPAM-BR-110, CAPAM-BR-111, CAPAM-BR-113, CAPAM-BR-112.
- SME-144: When the user selects an authorization with 'S' on the pending-authorization list, which function should open, and what should it display? (Business analyst) On CAPAM-BR-108, CAPAM-BR-110, CAPAM-BR-111, CAPAM-BR-113, CAPAM-BR-112.
- SME-145: On the pending-authorization list, when the account cannot be found in the card cross-reference, account or customer file, should the screen still list the pending authorizations, or stop with the not-found message? (Fraud operations lead) On CAPAM-BR-108, CAPAM-BR-110, CAPAM-BR-111, CAPAM-BR-113, CAPAM-BR-112.
- SME-146: On the pending-authorization list, after a full page is shown the system reads one record ahead. How should that read decide whether a 'next page' is available? (Technical lead) On CAPAM-BR-108, CAPAM-BR-110, CAPAM-BR-111, CAPAM-BR-113, CAPAM-BR-112.
- SME-147: Before reading the authorization summary, the list screen checks it can access the authorization database. What should happen if that check fails? (Technical lead) On CAPAM-BR-108, CAPAM-BR-110, CAPAM-BR-111, CAPAM-BR-113, CAPAM-BR-112.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (9 in all).
