# Design: Require a signed-on session (OTEI-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Keeps the transaction screens closed to anyone who has not signed on. Whenever someone reaches the transaction list, the transaction details or the add-transaction screen without a signed-on session, they are sent to sign-on first. It must never show, list or accept a transaction outside a signed-on session.

Runs as online. Journeys: J14, J15.

## Screens and components

No screens: it runs as online. Also in its journeys, with nothing of this capability: Transactions (S-TRANSACTION-LIST), Transaction details (S-TRANSACTION-VIEW), Add transaction (S-TRANSACTION-ADD).

## Data models

#### CVACT03Y

File record of COTRN02C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVTRA05Y

File record of COTRN00C, COTRN01C, COTRN02C. Source: `app/cpy/CVTRA05Y.cpy`.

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

- COCOM01Y (working storage of COTRN00C, COTRN01C, COTRN02C): see data-contracts.md.
- COTTL01Y (working storage of COTRN00C, COTRN01C, COTRN02C): see data-contracts.md.
- CSDAT01Y (working storage of COTRN00C, COTRN01C, COTRN02C): see data-contracts.md.
- CSMSG01Y (working storage of COTRN00C, COTRN01C, COTRN02C): see data-contracts.md.
- CVACT01Y (working storage of COTRN02C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| OTEI-BR-001 | Transaction list screen entry and navigation routing | business rule | WHEN the Transaction List (transaction CT00) is started with no session data passed to it, THE Transaction List SHALL transfer control to the sign-on screen (COSGN00C). | high | app/cbl/COTRN00C.cbl:95-141, app/cbl/COTRN00C.cbl:510-521, app/cpy/CSMSG01Y.cpy:20-21, app/cbl/COTRN00C.cbl:36-37 |
| OTEI-BR-002 | Transaction View screen navigation keys | business rule | WHEN the Transaction View is started with no session data, THE Transaction View SHALL send the user to the sign-on screen (COSGN00C). | medium | app/cbl/COTRN01C.cbl:94-96, app/cbl/COTRN01C.cbl:115-127, app/cbl/COTRN01C.cbl:197-208 |
| OTEI-BR-003 | Screen navigation and entry from transaction list | business rule | WHEN the add-transaction program is started without a communication area (for example, transaction CT02 entered directly at a terminal), THE Transaction Entry function SHALL transfer control to the sign-on program (COSGN00C). | medium | app/cbl/COTRN02C.cbl:115-117, app/cbl/COTRN02C.cbl:500-511 |

### Worked examples

- OTEI-BR-001: Session data length = 0 → The user is sent to the sign-on screen COSGN00C.
- OTEI-BR-002: Session data = none (transaction CT01 entered directly) → Control passes to sign-on COSGN00C
- OTEI-BR-003: how started = CT02 typed at a blank terminal, no sign-on → The user is sent to the sign-on screen.

## Decision tables

#### Start of a transaction screen without session data

| Screen started | Session data passed | Where control goes | Rule |
|---|---|---|---|
| Transaction List (CT00) | No | Transfer to sign-on screen (COSGN00C) | OTEI-BR-001 |
| Transaction View | No | Send user to sign-on screen (COSGN00C) | OTEI-BR-002 |
| Add Transaction (CT02) | No | Transfer to sign-on program (COSGN00C) | OTEI-BR-003 |


## Design notes

None.

## Open questions

None.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (3 in all).