# Record the pending authorization (CAPAM-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Card Authorization and Pending Authorization Management · runs as online · risk high

## Introduction

Records every decided authorization for a known card under its account's pending-authorization summary, with the full request and the decision. The record allows authorizations to be reviewed and matched later. Approved ones are marked pending ('P') and declined ones declined ('D'). A failure to record must stop processing.

**User story:** As a card issuer, I want every decided authorization for a known card recorded under the account's pending-authorization summary, so that approved and declined authorizations can be reviewed and matched later.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C08-N-01**: The system shall record every decided authorization for a known card under its account, keeping every request field (dates, card number, type, expiry, message type and source, processing code, amount, merchant details, transaction id) and the reply's authorization id, response code, reason and approved amount. The record shall have match status 'P' (pending) when approved and 'D' (declined) otherwise, with a blank fraud flag and fraud report date. (restates CAPAM-REQ-F-065, CAPAM-REQ-F-066)
- **CAPAM-C08-N-02**: The system shall stop processing and log critical error 'I004' 'IMS INSERT DETL FAILED' with the card number when an authorization cannot be recorded. (restates CAPAM-REQ-F-067)

## Requirements

### Requirement 1: CAPAM-REQ-F-065 (design note)

**Business need (CAPAM-C08-N-01):** The system shall record every decided authorization for a known card under its account, keeping every request field (dates, card number, type, expiry, message type and source, processing code, amount, merchant details, transaction id) and the reply's authorization id, response code, reason and approved amount. The record shall have match status 'P' (pending) when approved and 'D' (declined) otherwise, with a blank fraud flag and fraud report date.

**As built today:** When a card authorization request has been decided for a card found in the card cross-reference, the system shall record an authorization detail under that account's pending-authorization summary, copying every request field (dates, card number, type, expiry, message type and source, processing code, amount, merchant details, transaction id) and the reply's authorization id, response code, reason and approved amount.

#### Acceptance criteria

1. When a card authorization request has been decided for a card found in the card cross-reference, the system shall record an authorization detail under that account's pending-authorization summary, copying every request field (dates, card number, type, expiry, message type and source, processing code, amount, merchant details, transaction id) and the reply's authorization id, response code, reason and approved amount. (rules CAPAM-BR-068)
2. GIVEN card in cross-reference: yes, account 00000000123; transaction amount: 75.00; decision: approved WHEN the authorization processor processes these inputs THEN A detail is stored under account 00000000123 with response code '00', reason '0000' and approved amount 75.00 (CAPAM-C08-AC-01; CAPAM-BR-068)
3. GIVEN card in cross-reference: no WHEN the authorization processor processes these inputs THEN No authorization detail is recorded (CAPAM-C08-AC-02; CAPAM-BR-068)

### Requirement 2: CAPAM-REQ-F-066 (business rule)

**Business need (CAPAM-C08-N-01):** The system shall record every decided authorization for a known card under its account, keeping every request field (dates, card number, type, expiry, message type and source, processing code, amount, merchant details, transaction id) and the reply's authorization id, response code, reason and approved amount. The record shall have match status 'P' (pending) when approved and 'D' (declined) otherwise, with a blank fraud flag and fraud report date.

**As built today:** When the authorization is approved, the system shall store the detail with match status 'P' (pending), otherwise with match status 'D' (declined), and in both cases with a blank fraud flag and fraud report date.

#### Acceptance criteria

1. When the authorization is approved, the system shall store the detail with match status 'P' (pending), otherwise with match status 'D' (declined), and in both cases with a blank fraud flag and fraud report date. (rules CAPAM-BR-069)
2. GIVEN decision: approved, response code '00' WHEN the authorization processor processes these inputs THEN Match status 'P', fraud flag blank, fraud report date blank (CAPAM-C08-AC-03; CAPAM-BR-069)
3. GIVEN decision: declined, response code '05' WHEN the authorization processor processes these inputs THEN Match status 'D', fraud flag blank, fraud report date blank (CAPAM-C08-AC-04; CAPAM-BR-069)

### Requirement 3: CAPAM-REQ-F-067 (error handling)

**Business need (CAPAM-C08-N-02):** The system shall stop processing and log critical error 'I004' 'IMS INSERT DETL FAILED' with the card number when an authorization cannot be recorded.

**As built today:** If storing the authorization detail fails, then the system shall log a critical error at location 'I004' with message 'IMS INSERT DETL FAILED' and the card number, and end the run.

#### Acceptance criteria

1. If storing the authorization detail fails, then the system shall log a critical error at location 'I004' with message 'IMS INSERT DETL FAILED' and the card number, and end the run. (rules CAPAM-BR-070)
2. GIVEN detail insert status: not OK (e.g. 'II') WHEN the authorization processor processes these inputs THEN Error 'I004' 'IMS INSERT DETL FAILED' is logged and the run ends (CAPAM-C08-AC-05; CAPAM-BR-070)

## Screens and components

No screens: it runs as online.

## Data models

#### CCPAUERY

File record of COPAUA0C. Source: `app/app-authorization-ims-db2-mq/cpy/CCPAUERY.cpy`.

Record `ERROR-LOG-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ERR-DATE |  | X(06) | text, 6 characters | string | VARCHAR(6) |  |
| ERR-TIME |  | X(06) | text, 6 characters | string | VARCHAR(6) |  |
| ERR-APPLICATION |  | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| ERR-PROGRAM |  | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| ERR-LOCATION |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |
| ERR-LEVEL |  | X(01) | text, 1 character | string | VARCHAR(1) | ERR-LOG = L; ERR-INFO = I; ERR-WARNING = W; ERR-CRITICAL = C |
| ERR-SUBSYSTEM |  | X(01) | text, 1 character | string | VARCHAR(1) | ERR-APP = A; ERR-CICS = C; ERR-IMS = I; ERR-DB2 = D; ERR-MQ = M; ERR-FILE = F |
| ERR-CODE-1 |  | X(09) | text, 9 characters | string | VARCHAR(9) |  |
| ERR-CODE-2 |  | X(09) | text, 9 characters | string | VARCHAR(9) |  |
| ERR-MESSAGE |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| ERR-EVENT-KEY |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |

#### CCPAURQY

File record of COPAUA0C. Source: `app/app-authorization-ims-db2-mq/cpy/CCPAURQY.cpy`.

Record `PA-RQ-AUTH-DATE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-AUTH-DATE |  | X(06) | text, 6 characters | string | VARCHAR(6) |  |

Record `PA-RQ-AUTH-TIME`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-AUTH-TIME |  | X(06) | text, 6 characters | string | VARCHAR(6) |  |

Record `PA-RQ-CARD-NUM`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |

Record `PA-RQ-AUTH-TYPE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-AUTH-TYPE |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |

Record `PA-RQ-CARD-EXPIRY-DATE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-CARD-EXPIRY-DATE |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |

Record `PA-RQ-MESSAGE-TYPE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-MESSAGE-TYPE |  | X(06) | text, 6 characters | string | VARCHAR(6) |  |

Record `PA-RQ-MESSAGE-SOURCE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-MESSAGE-SOURCE |  | X(06) | text, 6 characters | string | VARCHAR(6) |  |

Record `PA-RQ-PROCESSING-CODE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-PROCESSING-CODE |  | 9(06) | unsigned integer, 6 digits (zoned decimal) | int | INTEGER |  |

Record `PA-RQ-TRANSACTION-AMT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-TRANSACTION-AMT |  | +9(10).99 | formatted text, 14 characters (a number shown with 12 digits) | string | VARCHAR(14) |  |

Record `PA-RQ-MERCHANT-CATAGORY-CODE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-MERCHANT-CATAGORY-CODE |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |

Record `PA-RQ-ACQR-COUNTRY-CODE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-ACQR-COUNTRY-CODE |  | X(03) | text, 3 characters | string | VARCHAR(3) |  |

Record `PA-RQ-POS-ENTRY-MODE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-POS-ENTRY-MODE |  | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |

Record `PA-RQ-MERCHANT-ID`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-MERCHANT-ID |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |

Record `PA-RQ-MERCHANT-NAME`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-MERCHANT-NAME |  | X(22) | text, 22 characters | string | VARCHAR(22) |  |

Record `PA-RQ-MERCHANT-CITY`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-MERCHANT-CITY |  | X(13) | text, 13 characters | string | VARCHAR(13) |  |

Record `PA-RQ-MERCHANT-STATE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-MERCHANT-STATE |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |

Record `PA-RQ-MERCHANT-ZIP`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-MERCHANT-ZIP |  | X(09) | text, 9 characters | string | VARCHAR(9) |  |

Record `PA-RQ-TRANSACTION-ID`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-TRANSACTION-ID |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |

#### CVACT01Y

File record of COPAUA0C. Source: `app/cpy/CVACT01Y.cpy`.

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

File record of COPAUA0C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVCUS01Y

File record of COPAUA0C. Source: `app/cpy/CVCUS01Y.cpy`.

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

- CCPAURLY (working storage of COPAUA0C): see data-contracts.md.
- CIPAUDTY (working storage of COPAUA0C): see data-contracts.md.
- CIPAUSMY (working storage of COPAUA0C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CAPAM-BR-068 | Record pending-authorization detail | design note | WHEN a card authorization request has been decided for a card found in the card cross-reference, THE authorization processor SHALL record an authorization detail under that account's pending-authorization summary, copying every request field (dates, card number, type, expiry, message type and source, processing code, amount, merchant details, transaction id) and the reply's authorization id, response code, reason and approved amount. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:877-932, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:463-465, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:685-696, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:45-53 |
| CAPAM-BR-069 | Record pending-authorization detail | business rule | WHEN the authorization is approved, THE authorization processor SHALL store the detail with match status 'P' (pending); otherwise it SHALL store match status 'D' (declined); in both cases the fraud flag and fraud report date SHALL be blank. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:877-932, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:463-465, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:685-696, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:45-53 |
| CAPAM-BR-070 | Record pending-authorization detail | error handling | WHEN storing the authorization detail fails, THE authorization processor SHALL log critical error at location 'I004' with message 'IMS INSERT DETL FAILED' and the card number, and end the run. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:877-932, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:463-465, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:685-696, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:45-53 |

### Worked examples

- CAPAM-BR-068: card in cross-reference = yes, account 00000000123; transaction amount = 75.00; decision = approved → A detail is stored under account 00000000123 with response code '00', reason '0000' and approved amount 75.00
- CAPAM-BR-068: card in cross-reference = no → No authorization detail is recorded
- CAPAM-BR-069: decision = approved, response code '00' → Match status 'P', fraud flag blank, fraud report date blank
- CAPAM-BR-069: decision = declined, response code '05' → Match status 'D', fraud flag blank, fraud report date blank
- CAPAM-BR-070: detail insert status = not OK (e.g. 'II') → Error 'I004' 'IMS INSERT DETL FAILED' is logged and the run ends

## Decision tables

None.

## Design notes

- CAPAM-BR-068: Insert an authorization detail row linked to the account's summary and keyed by account and authorization date and time (newest first), in the same transaction as the summary update.

## Open questions

- SME-136: The authorization processor handles up to 501 requests per cycle because it stops only once the count exceeds 500. Should the new system's per-cycle limit be exactly 500 or 501? (Authorization product owner) On CAPAM-BR-070.
- SME-137: Authorization decline reasons 4200 (card not active), 4300 (account closed), 5100 (card fraud) and 5200 (merchant fraud) exist, but nothing sets them. Should these checks be applied, and from which data? (Authorization product owner) On CAPAM-BR-070.
- SME-138: When the customer record for an authorization request is missing, the request can still be approved; reason 3100 applies only if it is declined for another reason. Should a request be approved when the customer record is missing? (Authorization product owner) On CAPAM-BR-070.
- SME-139: The authorization decision is sent to the requesting system (as a short-lived, non-persistent reply) before the decision is recorded in the database. If recording then fails, the requester already has a decision with no matching record. Is that acceptable, or must the reply, the summary update and the detail record succeed or fail together? (Architecture team / integration owner for the requesting system) On CAPAM-BR-070.
- SME-140: The authorization reply has an expiry value of 50 with no stated unit. What unit and duration should the new system's reply expiry use? (Integration team) On CAPAM-BR-070.
- SME-141: Confirm the business meaning of the legacy result codes for the authorization summary lookup: blank = found, 'FW' = found with warning, 'GE' = not found. (Architecture team) On CAPAM-BR-070.
- DEF-061: Is this intended? The reply to the requester is sent before the summary and detail are written, and a critical failure ends the task with a normal return rather than a rollback, so a failed detail insert can leave the summary totals updated with no matching detail while the requester was told the authorization was approved. (Subject-matter expert) On CAPAM-BR-069, CAPAM-BR-070.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (5 in all).
