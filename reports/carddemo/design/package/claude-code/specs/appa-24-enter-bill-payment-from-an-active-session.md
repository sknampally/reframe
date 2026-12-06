# Enter Bill Payment from an active session (APPA-C24)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk high

## Introduction

Opens the Bill Payment screen ready for a cardholder to enter their account ID, but only from the menu within a signed-on session. It must never let anyone reach bill payment without a session: they are sent back to sign on.

**User story:** As a cardholder, I want the Bill Payment screen to open ready for my account ID only when I come from the menu within a session, so that payments can only be made by signed-on users.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C24-N-01**: The system shall open Bill Payment from the menu as an empty form with no messages, ready for the account ID. (restates APPA-REQ-F-143)
- **APPA-C24-N-02**: The system shall send anyone who reaches Bill Payment without a signed-on session to the sign-on screen. (restates APPA-REQ-N-002)

## Requirements

### Requirement 1: APPA-REQ-F-143 (formatting)

**Business need (APPA-C24-N-01):** The system shall open Bill Payment from the menu as an empty form with no messages, ready for the account ID.

**As built today:** When the Bill Payment screen is entered for the first time from the menu, the system shall clear any error and message, show an empty bill payment screen with the cursor on the account ID field, and wait for input.

#### Acceptance criteria

1. When the Bill Payment screen is entered for the first time from the menu, the system shall clear any error and message, show an empty bill payment screen with the cursor on the account ID field, and wait for input. (rules APPA-BR-181)
2. GIVEN Menu option chosen: 10 'Bill Payment' WHEN the Bill Payment function processes these inputs THEN An empty bill payment screen is shown with the cursor in the account ID field and no message. (APPA-C24-AC-01; APPA-BR-181) *Legacy interaction: clear, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: APPA-REQ-N-002 (business rule)

**Business need (APPA-C24-N-02):** The system shall send anyone who reaches Bill Payment without a signed-on session to the sign-on screen.

**As built today:** If the Bill Payment transaction is started without any session data (for example typed directly), then the system shall return the user to the sign-on screen (COSGN00C).

#### Acceptance criteria

1. If the Bill Payment transaction is started without any session data (for example typed directly), then the system shall return the user to the sign-on screen (COSGN00C). (rules APPA-BR-182)
2. GIVEN Transaction: CB00 entered with no session data WHEN the Bill Payment function processes these inputs THEN The sign-on screen is shown. (APPA-C24-AC-02; APPA-BR-182)

## Screens and components

### Pay balance (S-BILL-PAYMENT)

Pay an account's full current balance: find the account, see the balance, confirm in a dialog instead of typing Y or N.

Prototype: `ui-reference/index.html#/S-BILL-PAYMENT`. Replaces the legacy screens COBIL0A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Account to pay | form |  |  |  | APPA-REQ-F-143 |

### CardDemo header and navigation (S-APP-SHELL)

New, shared by every screen: the application header and navigation shown once, replacing the transaction, program, title, date and time lines every 3270 screen repeated and the Main and Admin menus' typed option numbers. It shows only the links the signed-in user's role may use and sends anyone without a session to sign in.

Prototype: `ui-reference/index.html#/S-APP-SHELL`.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Session required | message | Any screen opened without a signed-in session goes to the sign-in screen instead |  | S-SIGN-IN | APPA-REQ-N-002 |

Also in its journeys, with nothing of this capability: Account (S-ACCOUNT-VIEW).

## Data models

#### CVACT01Y

File record of COBIL00C. Source: `app/cpy/CVACT01Y.cpy`.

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

File record of COBIL00C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVTRA05Y

File record of COBIL00C. Source: `app/cpy/CVTRA05Y.cpy`.

Record `TRAN-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-ID |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| TRAN-TYPE-CD |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| TRAN-CAT-CD |  | 9(04) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER |  |
| TRAN-SOURCE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| TRAN-DESC |  | X(100) | text, 100 characters | string | VARCHAR(100) |  |
| TRAN-AMT |  | S9(09)V99 | signed decimal, 9 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(11,2) |  |
| TRAN-MERCHANT-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| TRAN-MERCHANT-NAME |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| TRAN-MERCHANT-CITY |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| TRAN-MERCHANT-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| TRAN-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| TRAN-ORIG-TS |  | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| TRAN-PROC-TS |  | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| FILLER |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |

- COCOM01Y (working storage of COBIL00C): see data-contracts.md.
- COTTL01Y (working storage of COBIL00C): see data-contracts.md.
- CSDAT01Y (working storage of COBIL00C): see data-contracts.md.
- CSMSG01Y (working storage of COBIL00C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-181 | Start payment from pre-selected account | formatting | WHEN the Bill Payment screen is entered for the first time from the menu, THE Bill Payment function SHALL clear any error and message, show an empty bill payment screen with the cursor on the account ID field, and wait for input. | medium | app/cbl/COBIL00C.cbl:101-122, app/cbl/COBIL00C.cbl:63-72, app/cbl/COMEN01C.cbl:50, app/cbl/COMEN01C.cbl:177-187 |
| APPA-BR-182 | Start payment from pre-selected account | business rule | WHEN the Bill Payment transaction is started without any session data (for example typed directly), THE Bill Payment function SHALL return the user to the sign-on screen (COSGN00C). | medium | app/cbl/COBIL00C.cbl:101-122, app/cbl/COBIL00C.cbl:63-72, app/cbl/COMEN01C.cbl:50, app/cbl/COMEN01C.cbl:177-187 |

### Worked examples

- APPA-BR-181: Menu option chosen = 10 'Bill Payment' → An empty bill payment screen is shown with the cursor in the account ID field and no message.
- APPA-BR-182: Transaction = CB00 entered with no session data → The sign-on screen is shown.

## Decision tables

None.

## Design notes

None.

## Open questions

- SME-086: What format and length must the transaction number generated for a bill payment have? (Data architecture team) On APPA-BR-182.
- SME-087: A new bill payment's transaction number is the latest transaction number plus one. Must the new system guarantee that two payments made at the same time cannot get the same number? (Payments architecture team) On APPA-BR-182.
- SME-088: A bill payment records the transaction first and then reduces the account balance. If the balance update fails, must the transaction be undone, so that both are saved together or neither is? Does this order match how payments should be posted? (Payments business owner) On APPA-BR-182.
- SME-089: If the card lookup for the account fails during a bill payment, should the payment be stopped and not recorded? (Business analyst, payments) On APPA-BR-182.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (2 in all).
