# Reply to the authorization request (CAPAM-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Card Authorization and Pending Authorization Management · runs as online · risk high

## Introduction

Sends the authorization decision back to the merchant's authorization channel as a short comma-separated reply, to the destination the request named, matched by its correlation id. The reply must carry exactly the decided response code, reason code and approved amount. A failure to send it must be logged as a critical error.

**User story:** As a merchant's authorization channel, I want a formatted reply sent back on the requested reply queue, so that the outcome of my request reaches me promptly.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C09-N-01**: The system shall reply to each authorization request with the card number, transaction id, authorization id code (the request's authorization time), response code, reason code and approved amount, each followed by a comma, with the amount shown with two decimals and a leading minus only when negative. (restates CAPAM-REQ-F-068)
- **CAPAM-C09-N-02**: The system shall send the reply to the reply-to destination named in the request, carrying the request's correlation id. The reply is non-persistent and expires after 5 seconds. (restates CAPAM-REQ-N-006)
- **CAPAM-C09-N-03**: The system shall log critical error 'M004' 'FAILED TO PUT ON REPLY MQ', with the completion and reason codes and the card number, and stop when a reply cannot be sent. (restates CAPAM-REQ-F-069)

## Requirements

### Requirement 1: CAPAM-REQ-F-068 (business rule)

**Business need (CAPAM-C09-N-01):** The system shall reply to each authorization request with the card number, transaction id, authorization id code (the request's authorization time), response code, reason code and approved amount, each followed by a comma, with the amount shown with two decimals and a leading minus only when negative.

**As built today:** When the authorization decision has been made, the system shall build a comma-separated reply of card number, transaction id, authorization id code (the request's authorization time), response code, reason code and approved amount, each followed by a comma, with the amount shown with two decimals and a leading minus only when negative.

#### Acceptance criteria

1. When the authorization decision has been made, the system shall build a comma-separated reply of card number, transaction id, authorization id code (the request's authorization time), response code, reason code and approved amount, each followed by a comma, with the amount shown with two decimals and a leading minus only when negative. (rules CAPAM-BR-071)
2. GIVEN an approved request for card 4111111111111111, transaction id 'TXN0000000000001', authorization time '123456', with response code '00', reason code '0000' and approved amount 150.25 WHEN the reply is built THEN the reply holds 4111111111111111, TXN0000000000001, 123456, 00, 0000 and 150.25 in that order, each followed by a comma, with the amount shown as '150.25' (no minus sign) (CAPAM-C09-AC-03; CAPAM-BR-071)
3. GIVEN a decided request whose approved amount is -20.5 WHEN the reply is built THEN the amount in the reply is shown as '-20.50', followed by a comma (CAPAM-C09-AC-04; CAPAM-BR-071)

### Requirement 2: CAPAM-REQ-N-006 (design note)

**Business need (CAPAM-C09-N-02):** The system shall send the reply to the reply-to destination named in the request, carrying the request's correlation id. The reply is non-persistent and expires after 5 seconds.

**As built today:** When the reply has been built, the system shall put it as a non-persistent reply message, outside the unit of work, to the reply-to queue named in the request, carrying the request's correlation id and an expiry of 5 seconds.

#### Acceptance criteria

1. When the reply has been built, the system shall put it as a non-persistent reply message, outside the unit of work, to the reply-to queue named in the request, carrying the request's correlation id and an expiry of 5 seconds. (rules CAPAM-BR-072)
2. GIVEN request correlation id: X; request reply-to queue: R WHEN the authorization service processes these inputs THEN A reply message with correlation id X is put to queue R and expires if not read within 5 seconds (CAPAM-C09-AC-01; CAPAM-BR-072)

### Requirement 3: CAPAM-REQ-F-069 (error handling)

**Business need (CAPAM-C09-N-03):** The system shall log critical error 'M004' 'FAILED TO PUT ON REPLY MQ', with the completion and reason codes and the card number, and stop when a reply cannot be sent.

**As built today:** If putting the reply on the reply queue fails, then the system shall write a critical error record with location 'M004' and message 'FAILED TO PUT ON REPLY MQ' (with the MQ completion and reason codes and the card number) to the error log queue, close its queues and end the task.

#### Acceptance criteria

1. If putting the reply on the reply queue fails, then the system shall write a critical error record with location 'M004' and message 'FAILED TO PUT ON REPLY MQ' (with the MQ completion and reason codes and the card number) to the error log queue, close its queues and end the task. (rules CAPAM-BR-073)
2. GIVEN reply queue put result: failed, reason 2085 WHEN the authorization service processes these inputs THEN Error 'M004' 'FAILED TO PUT ON REPLY MQ' is logged to 'CSSL' and the task ends without processing further requests (CAPAM-C09-AC-02; CAPAM-BR-073)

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
| CAPAM-BR-071 | Format the authorization reply text | business rule | WHEN the authorization decision has been made, THE authorization service SHALL build a comma-separated reply of card number, transaction id, authorization id code (the request's authorization time), response code, reason code and approved amount, each followed by a comma, with the amount shown with two decimals and a leading minus only when negative. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:660-662, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:65-66, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:720-732, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:411-414 |
| CAPAM-BR-072 | Send authorization reply message | design note | WHEN the reply has been built, THE authorization service SHALL put it as a non-persistent reply message, outside the unit of work, to the reply-to queue named in the request, carrying the request's correlation id and an expiry of 50 tenths of a second (5 seconds). | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:660-662, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:65-66, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:720-732, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:411-414 |
| CAPAM-BR-073 | Send authorization reply message | error handling | WHEN putting the reply on the reply queue fails, THE authorization service SHALL write a critical error record with location 'M004' and message 'FAILED TO PUT ON REPLY MQ' (with the MQ completion and reason codes and the card number) to the CICS error log queue, close its queues and end the task. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:660-662, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:65-66, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:720-732, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:411-414 |

### Worked examples

- CAPAM-BR-072: request correlation id = X; request reply-to queue = R → A reply message with correlation id X is put to queue R and expires if not read within 5 seconds
- CAPAM-BR-073: reply queue put result = failed, reason 2085 → Error 'M004' 'FAILED TO PUT ON REPLY MQ' is logged to 'CSSL' and the task ends without processing further requests

## Decision tables

None.

## Design notes

- CAPAM-BR-072: Publish the reply outside the request's transaction to the request's reply-to destination, non-persistent, with a 5-second time-to-live and the request's correlation id.

## Open questions

- SME-136: The authorization processor handles up to 501 requests per cycle because it stops only once the count exceeds 500. Should the new system's per-cycle limit be exactly 500 or 501? (Authorization product owner) On CAPAM-BR-071, CAPAM-BR-073.
- SME-137: Authorization decline reasons 4200 (card not active), 4300 (account closed), 5100 (card fraud) and 5200 (merchant fraud) exist, but nothing sets them. Should these checks be applied, and from which data? (Authorization product owner) On CAPAM-BR-071, CAPAM-BR-073.
- SME-138: When the customer record for an authorization request is missing, the request can still be approved; reason 3100 applies only if it is declined for another reason. Should a request be approved when the customer record is missing? (Authorization product owner) On CAPAM-BR-071, CAPAM-BR-073.
- SME-139: The authorization decision is sent to the requesting system (as a short-lived, non-persistent reply) before the decision is recorded in the database. If recording then fails, the requester already has a decision with no matching record. Is that acceptable, or must the reply, the summary update and the detail record succeed or fail together? (Architecture team / integration owner for the requesting system) On CAPAM-BR-071, CAPAM-BR-072, CAPAM-BR-073.
- SME-140: The authorization reply has an expiry value of 50 with no stated unit. What unit and duration should the new system's reply expiry use? (Integration team) On CAPAM-BR-071, CAPAM-BR-073.
- SME-141: Confirm the business meaning of the legacy result codes for the authorization summary lookup: blank = found, 'FW' = found with warning, 'GE' = not found. (Architecture team) On CAPAM-BR-071, CAPAM-BR-073.
- DEF-096: Is this intended? The reply length counter (WS-RESP-LENGTH, starting at 1) is used as the STRING pointer and never reset, so the length sent is one byte longer than the text, and for the second and later requests handled in the same task each reply is appended after the previous one in the 200-byte buffer, sending earlier replies along with it and overflowing after a few messages. (Subject-matter expert) On CAPAM-BR-071, CAPAM-BR-072, CAPAM-BR-073.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (4 in all).
