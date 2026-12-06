# Decide card authorization requests (CAPAM-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Card Authorization and Pending Authorization Management · runs as online · risk high

## Introduction

Approves or declines each incoming card authorization request against the credit the account still has available, so cardholders can spend only within their credit limit. It serves the card issuer and the merchants waiting for an answer. It must never approve an amount above the available credit, and it must never approve a request for a card or account it cannot find.

**User story:** As a card issuer, I want each incoming card authorization request approved or declined against the account's available credit, so that cardholders can only spend within their credit limit.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C01-N-01**: The system shall decide incoming authorization requests one at a time as they arrive, handling up to the 500-request limit in one processing cycle. (restates CAPAM-REQ-F-001)
- **CAPAM-C01-N-02**: The system shall accept each authorization request as its 18 fields and read its transaction amount as a numeric amount. (restates CAPAM-REQ-F-002)
- **CAPAM-C01-N-03**: The system shall decide every authorization request against the card, its account, its customer and the account's pending-authorization totals, reply to every request, and record the authorization only when the card is known. (restates CAPAM-REQ-F-003)
- **CAPAM-C01-N-04**: The system shall decline every request for a card it does not know, or whose account cannot be found, whatever the amount, with response '05' and reason '3100', and log warning 'A001' 'CARD NOT FOUND IN XREF' with the card number. (restates CAPAM-REQ-F-004, CAPAM-REQ-F-009)
- **CAPAM-C01-N-05**: The system shall approve a request only when its amount is equal to or below the available credit: the credit limit minus the credit balance from the account's pending-authorization totals when the account has them, otherwise the account's credit limit minus its current balance. It shall decline the request for insufficient funds when the amount is above the available credit. (restates CAPAM-REQ-F-005, CAPAM-REQ-F-007, CAPAM-REQ-F-008)
- **CAPAM-C01-N-06**: The system shall answer a decline with response code '05' and approved amount 0, and an approval with response code '00' and approved amount equal to the transaction amount. (restates CAPAM-REQ-F-010)
- **CAPAM-C01-N-07**: The system shall log every error it detects with its location, codes, message and the current date and time. A critical error, such as 'I002' 'IMS GET SUMMARY FAILED' when the pending-authorization totals cannot be read, shall stop processing and leave the remaining requests waiting, while a warning shall not. (restates CAPAM-REQ-F-006, CAPAM-REQ-N-001, CAPAM-REQ-F-011)

## Requirements

### Requirement 1: CAPAM-REQ-F-001 (design note)

**Business need (CAPAM-C01-N-01):** The system shall decide incoming authorization requests one at a time as they arrive, handling up to the 500-request limit in one processing cycle.

**As built today:** While request messages remain available and the processed count has not exceeded the 500-request limit, the system shall extract and process each request, count it, end the loop once the count exceeds 500, and otherwise read the next request.

#### Acceptance criteria

1. While request messages remain available and the processed count has not exceeded the 500-request limit, the system shall extract and process each request, count it, end the loop once the count exceeds 500, and otherwise read the next request. (rules CAPAM-BR-001)
2. GIVEN Request messages waiting on the queue: 3 WHEN the Authorization Request Loop processes these inputs THEN All 3 are processed; the next read finds no message (after the 5-second wait) and the loop ends (CAPAM-C01-AC-01; CAPAM-BR-001)
3. GIVEN Request messages waiting on the queue: 600 WHEN the Authorization Request Loop processes these inputs THEN 501 are processed (the loop ends once the count exceeds 500); the other 99 stay on the queue (CAPAM-C01-AC-02; CAPAM-BR-001)

### Requirement 2: CAPAM-REQ-F-002 (design note)

**Business need (CAPAM-C01-N-02):** The system shall accept each authorization request as its 18 fields and read its transaction amount as a numeric amount.

**As built today:** When a request message has been received, the system shall split the comma-delimited request into its 18 fields and convert the transaction amount text to a numeric amount.

#### Acceptance criteria

1. When a request message has been received, the system shall split the comma-delimited request into its 18 fields and convert the transaction amount text to a numeric amount. (rules CAPAM-BR-002)
2. GIVEN an authorization request message holding 18 comma-delimited fields, with transaction amount text '150.25' WHEN the request is received THEN the request is split into its 18 fields and the transaction amount is held as the numeric amount 150.25 for the decision (CAPAM-C01-AC-20; CAPAM-BR-002)

### Requirement 3: CAPAM-REQ-F-003 (business rule)

**Business need (CAPAM-C01-N-03):** The system shall decide every authorization request against the card, its account, its customer and the account's pending-authorization totals, reply to every request, and record the authorization only when the card is known.

**As built today:** When an authorization request is taken from the request queue, the system shall start it as approved, look up the card in the card cross-reference, and only for a card found there look up its account, customer and pending-authorization summary, then decide, send the reply, and store the authorization only for a card found in the cross-reference.

#### Acceptance criteria

1. When an authorization request is taken from the request queue, the system shall start it as approved, look up the card in the card cross-reference, and only for a card found there look up its account, customer and pending-authorization summary, then decide, send the reply, and store the authorization only for a card found in the cross-reference. (rules CAPAM-BR-003)
2. GIVEN Card number: 4111111111111111 (in cross-reference); Amount: 50.00 WHEN the Authorization Processing processes these inputs THEN Account, customer and summary are read; a reply is sent; the summary is updated and an authorization detail is stored (CAPAM-C01-AC-03; CAPAM-BR-003)
3. GIVEN Card number: 4999999999999999 (not in cross-reference) WHEN the Authorization Processing processes these inputs THEN No account, customer or summary lookup; a reply is sent; nothing is written to the pending-authorization database (CAPAM-C01-AC-04; CAPAM-BR-003)

### Requirement 4: CAPAM-REQ-F-004 (business rule)

**Business need (CAPAM-C01-N-04):** The system shall decline every request for a card it does not know, or whose account cannot be found, whatever the amount, with response '05' and reason '3100', and log warning 'A001' 'CARD NOT FOUND IN XREF' with the card number.

**As built today:** If the request's card number is not in the card cross-reference, then the system shall treat the card and its account as not found, log warning 'A001' with message 'CARD NOT FOUND IN XREF' and the card number, and continue so that the request is declined with response '05' and reason '3100'.

#### Acceptance criteria

1. If the request's card number is not in the card cross-reference, then the system shall treat the card and its account as not found, log warning 'A001' with message 'CARD NOT FOUND IN XREF' and the card number, and continue so that the request is declined with response '05' and reason '3100'. (rules CAPAM-BR-004)
2. GIVEN Card number: 4111111111111111 (not in CCXREF); Amount: 120.50 WHEN the Card Cross-Reference Lookup processes these inputs THEN Warning 'A001' 'CARD NOT FOUND IN XREF' is logged; the reply has response '05', reason '3100' and approved amount 0; nothing is stored (CAPAM-C01-AC-05; CAPAM-BR-004)

### Requirement 5: CAPAM-REQ-F-005 (design note)

**Business need (CAPAM-C01-N-05):** The system shall approve a request only when its amount is equal to or below the available credit: the credit limit minus the credit balance from the account's pending-authorization totals when the account has them, otherwise the account's credit limit minus its current balance. It shall decline the request for insufficient funds when the amount is above the available credit.

**As built today:** When a card is found in the card cross-reference, the system shall read the account's pending-authorization summary by the cross-reference account id, treating status blank or 'FW' as found and 'GE' as not found.

#### Acceptance criteria

1. When a card is found in the card cross-reference, the system shall read the account's pending-authorization summary by the cross-reference account id, treating status blank or 'FW' as found and 'GE' as not found. (rules CAPAM-BR-005)
2. GIVEN account: 00000000123; summary read status: blank WHEN the authorization processor processes these inputs THEN Summary is found and its credit limit and balance are used for the decision (CAPAM-C01-AC-06; CAPAM-BR-005)
3. GIVEN summary read status: 'GE' WHEN the authorization processor processes these inputs THEN Summary is treated as not found; a new one is created later (CAPAM-C01-AC-07; CAPAM-BR-005)

### Requirement 6: CAPAM-REQ-F-006 (error handling)

**Business need (CAPAM-C01-N-07):** The system shall log every error it detects with its location, codes, message and the current date and time. A critical error, such as 'I002' 'IMS GET SUMMARY FAILED' when the pending-authorization totals cannot be read, shall stop processing and leave the remaining requests waiting, while a warning shall not.

**As built today:** If reading the pending-authorization summary returns any other status, then the system shall log a critical error at location 'I002' with message 'IMS GET SUMMARY FAILED' and end the run.

#### Acceptance criteria

1. If reading the pending-authorization summary returns any other status, then the system shall log a critical error at location 'I002' with message 'IMS GET SUMMARY FAILED' and end the run. (rules CAPAM-BR-006)
2. GIVEN summary read status: 'BA' WHEN the authorization processor processes these inputs THEN Error 'I002' 'IMS GET SUMMARY FAILED' is logged and the run ends (CAPAM-C01-AC-08; CAPAM-BR-006)

### Requirement 7: CAPAM-REQ-F-007 (business rule)

**Business need (CAPAM-C01-N-05):** The system shall approve a request only when its amount is equal to or below the available credit: the credit limit minus the credit balance from the account's pending-authorization totals when the account has them, otherwise the account's credit limit minus its current balance. It shall decline the request for insufficient funds when the amount is above the available credit.

**As built today:** When a pending-authorization summary exists for the account, the system shall decline the request for insufficient funds if the amount exceeds the summary's credit limit minus its credit balance, and approve an amount equal to or below that available credit.

#### Acceptance criteria

1. When a pending-authorization summary exists for the account, the system shall decline the request for insufficient funds if the amount exceeds the summary's credit limit minus its credit balance, and approve an amount equal to or below that available credit. (rules CAPAM-BR-007)
2. GIVEN Summary credit limit: 5000.00; Summary credit balance: 4800.00; Amount: 250.00 WHEN the Authorization Decision processes these inputs THEN Available 200.00; declined with response '05', reason '4100' (CAPAM-C01-AC-09; CAPAM-BR-007)
3. GIVEN Summary credit limit: 5000.00; Summary credit balance: 4800.00; Amount: 200.00 WHEN the Authorization Decision processes these inputs THEN Approved with response '00', approved amount 200.00 (CAPAM-C01-AC-10; CAPAM-BR-007)

### Requirement 8: CAPAM-REQ-F-008 (business rule)

**Business need (CAPAM-C01-N-05):** The system shall approve a request only when its amount is equal to or below the available credit: the credit limit minus the credit balance from the account's pending-authorization totals when the account has them, otherwise the account's credit limit minus its current balance. It shall decline the request for insufficient funds when the amount is above the available credit.

**As built today:** When no pending-authorization summary exists but the account is in the account master, the system shall decline the request for insufficient funds if the amount exceeds the account's credit limit minus its current balance, and otherwise approve it.

#### Acceptance criteria

1. When no pending-authorization summary exists but the account is in the account master, the system shall decline the request for insufficient funds if the amount exceeds the account's credit limit minus its current balance, and otherwise approve it. (rules CAPAM-BR-008)
2. GIVEN Summary: none; Account credit limit: 3000.00; Account current balance: 2900.00; Amount: 150.00 WHEN the Authorization Decision processes these inputs THEN Available 100.00; declined with reason '4100' (CAPAM-C01-AC-11; CAPAM-BR-008)
3. GIVEN Summary: none; Account credit limit: 3000.00; Account current balance: 1000.00; Amount: 150.00 WHEN the Authorization Decision processes these inputs THEN Approved with response '00' (CAPAM-C01-AC-12; CAPAM-BR-008)

### Requirement 9: CAPAM-REQ-F-009 (business rule)

**Business need (CAPAM-C01-N-04):** The system shall decline every request for a card it does not know, or whose account cannot be found, whatever the amount, with response '05' and reason '3100', and log warning 'A001' 'CARD NOT FOUND IN XREF' with the card number.

**As built today:** When no pending-authorization summary exists and the account is not found, including a card not in the cross-reference, the system shall decline the request whatever the amount.

#### Acceptance criteria

1. When no pending-authorization summary exists and the account is not found, including a card not in the cross-reference, the system shall decline the request whatever the amount. (rules CAPAM-BR-009)
2. GIVEN Summary: none; Account: not in account master; Amount: 1.00 WHEN the Authorization Decision processes these inputs THEN Declined with response '05', reason '3100', approved amount 0 (CAPAM-C01-AC-13; CAPAM-BR-009)

### Requirement 10: CAPAM-REQ-F-010 (business rule)

**Business need (CAPAM-C01-N-06):** The system shall answer a decline with response code '05' and approved amount 0, and an approval with response code '00' and approved amount equal to the transaction amount.

**As built today:** When the decision is decline, the system shall set response code '05' with approved amount 0, and when the decision remains approve, it shall set response code '00' with approved amount equal to the transaction amount.

#### Acceptance criteria

1. When the decision is decline, the system shall set response code '05' with approved amount 0, and when the decision remains approve, it shall set response code '00' with approved amount equal to the transaction amount. (rules CAPAM-BR-010)
2. GIVEN Available credit (limit minus balance): 1000.00; Transaction amount: 250.00 WHEN the Authorization Decision processes these inputs THEN Response code '00', approved amount 250.00, reason '0000' (CAPAM-C01-AC-14; CAPAM-BR-010)
3. GIVEN Available credit (limit minus balance): 1000.00; Transaction amount: 1500.00 WHEN the Authorization Decision processes these inputs THEN Response code '05', approved amount 0, reason '4100' (CAPAM-C01-AC-15; CAPAM-BR-010)
4. GIVEN Card number: not in the card cross-reference WHEN the Authorization Decision processes these inputs THEN Response code '05', approved amount 0, reason '3100' (CAPAM-C01-AC-16; CAPAM-BR-010)

### Requirement 11: CAPAM-REQ-N-001 (side effect)

**Business need (CAPAM-C01-N-07):** The system shall log every error it detects with its location, codes, message and the current date and time. A critical error, such as 'I002' 'IMS GET SUMMARY FAILED' when the pending-authorization totals cannot be read, shall stop processing and leave the remaining requests waiting, while a warning shall not.

**As built today:** When any error is detected, the system shall write an error record to the CICS transient data queue 'CSSL' with transaction 'CP00', program 'COPAUA0C', the error location, codes, message and the current date and time.

#### Acceptance criteria

1. When any error is detected, the system shall write an error record to the CICS transient data queue 'CSSL' with transaction 'CP00', program 'COPAUA0C', the error location, codes, message and the current date and time. (rules CAPAM-BR-011)
2. GIVEN error: detail insert failed WHEN the authorization processor processes these inputs THEN A 'CSSL' record with location 'I004' and message 'IMS INSERT DETL FAILED' is written (CAPAM-C01-AC-17; CAPAM-BR-011)

### Requirement 12: CAPAM-REQ-F-011 (error handling)

**Business need (CAPAM-C01-N-07):** The system shall log every error it detects with its location, codes, message and the current date and time. A critical error, such as 'I002' 'IMS GET SUMMARY FAILED' when the pending-authorization totals cannot be read, shall stop processing and leave the remaining requests waiting, while a warning shall not.

**As built today:** If the logged error is critical (for example 'I004'), then the system shall release the IMS database schedule, close the request queue and end the run, leaving any further request messages on the queue unprocessed by this run, while warnings shall not end the run.

#### Acceptance criteria

1. If the logged error is critical (for example 'I004'), then the system shall release the IMS database schedule, close the request queue and end the run, leaving any further request messages on the queue unprocessed by this run, while warnings shall not end the run. (rules CAPAM-BR-012)
2. GIVEN error: 'I004' 'IMS INSERT DETL FAILED' (critical); messages still on request queue: 3 WHEN the authorization processor processes these inputs THEN The run ends; the 3 messages stay on the queue (CAPAM-C01-AC-18; CAPAM-BR-012)
3. GIVEN error: 'A003' 'CUST NOT FOUND IN XREF' (warning) WHEN the authorization processor processes these inputs THEN The error is logged and processing continues (CAPAM-C01-AC-19; CAPAM-BR-012)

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
| CAPAM-BR-001 | Process requests up to cycle limit | design note | WHILE request messages remain available and the processed count has not exceeded the 500-request limit, THE Authorization Request Loop SHALL extract and process each request, count it, end the loop once the count exceeds 500, and otherwise read the next request | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:323,326,328,330,332,339-344, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:323-345 |
| CAPAM-BR-002 | Parse incoming authorization request | design note | WHEN a request message has been received, THE Authorization Request Parsing SHALL split the comma-delimited request into its 18 fields and convert the transaction amount text to a numeric amount | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:351,354-374,376-377,379-380, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:351-380 |
| CAPAM-BR-003 | Sequence lookups, decision, reply and persistence | business rule | WHEN an authorization request is taken from the request queue, THE Authorization Processing SHALL start it as approved, look up the card in the card cross-reference, and only for a card found there look up its account, customer and pending-authorization summary; it SHALL then decide, send the reply, and store the authorization only for a card found in the cross-reference. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:438-466, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:472-513, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:520-561, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:568-609 |
| CAPAM-BR-004 | Look up card in cross-reference | business rule | WHEN the request's card number is not in the card cross-reference (CCXREF), THE Card Cross-Reference Lookup SHALL treat the card and its account as not found, log warning 'A001' with message 'CARD NOT FOUND IN XREF' and the card number, and let processing continue so the request is declined with response '05' and reason '3100'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:438-466, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:472-513, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:520-561, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:568-609 |
| CAPAM-BR-005 | Retrieve pending-authorization summary for account | design note | WHEN a card is found in the card cross-reference, THE authorization processor SHALL read the account's pending-authorization summary by the cross-reference account id, treating status blank or 'FW' as found and 'GE' as not found. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:616-640, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:85-87, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:1008-1010 |
| CAPAM-BR-006 | Retrieve pending-authorization summary for account | error handling | WHEN reading the pending-authorization summary returns any other status, THE authorization processor SHALL log critical error at location 'I002' with message 'IMS GET SUMMARY FAILED' and end the run. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:616-640, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:85-87, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:1008-1010 |
| CAPAM-BR-007 | Check available credit for authorization | business rule | WHEN a pending-authorization summary exists for the account, THE Authorization Decision SHALL decline the request for insufficient funds if the amount exceeds the summary's credit limit minus its credit balance; an amount equal to or below that available credit is approved. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:664-696, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:616-640, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:445-446 |
| CAPAM-BR-008 | Check available credit for authorization | business rule | WHEN no pending-authorization summary exists but the account is in the account master, THE Authorization Decision SHALL decline the request for insufficient funds if the amount exceeds the account's credit limit minus its current balance, and otherwise approve it. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:664-696, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:616-640, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:445-446 |
| CAPAM-BR-009 | Check available credit for authorization | business rule | WHEN no pending-authorization summary exists and the account is not found (including a card not in the cross-reference), THE Authorization Decision SHALL decline the request whatever the amount. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:664-696, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:616-640, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:445-446 |
| CAPAM-BR-010 | Set approve or decline response code | business rule | WHEN the decision is decline, or the decision remains approve, THE Authorization Decision SHALL set response code '05' with approved amount 0 for a decline, and '00' with approved amount equal to the transaction amount for an approval | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:685-686,688-696, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:685-696 |
| CAPAM-BR-011 | Critical errors terminate the run | side effect | WHEN any error is detected, THE authorization processor SHALL write an error record to the CICS transient data queue 'CSSL' with transaction 'CP00', program 'COPAUA0C', the error location, codes, message and the current date and time. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:983-1023, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:940-977, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:33-34, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:589-595 |
| CAPAM-BR-012 | Critical errors terminate the run | error handling | WHEN the logged error is critical (for example 'I004'), THE authorization processor SHALL release the IMS database schedule, close the request queue and end the run, leaving any further request messages on the queue unprocessed by this run; warnings do not end the run. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:983-1023, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:940-977, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:33-34, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:589-595 |

### Worked examples

- CAPAM-BR-001: Request messages waiting on the queue = 3 → All 3 are processed; the next read finds no message (after the 5-second wait) and the loop ends
- CAPAM-BR-001: Request messages waiting on the queue = 600 → 501 are processed (the loop ends once the count exceeds 500); the other 99 stay on the queue
- CAPAM-BR-003: Card number = 4111111111111111 (in cross-reference); Amount = 50.00 → Account, customer and summary are read; a reply is sent; the summary is updated and an authorization detail is stored
- CAPAM-BR-003: Card number = 4999999999999999 (not in cross-reference) → No account, customer or summary lookup; a reply is sent; nothing is written to the pending-authorization database
- CAPAM-BR-004: Card number = 4111111111111111 (not in CCXREF); Amount = 120.50 → Warning 'A001' 'CARD NOT FOUND IN XREF' is logged; the reply has response '05', reason '3100' and approved amount 0; nothing is stored
- CAPAM-BR-005: account = 00000000123; summary read status = blank → Summary is found and its credit limit and balance are used for the decision
- CAPAM-BR-005: summary read status = 'GE' → Summary is treated as not found; a new one is created later
- CAPAM-BR-006: summary read status = 'BA' → Error 'I002' 'IMS GET SUMMARY FAILED' is logged and the run ends
- CAPAM-BR-007: Summary credit limit = 5000.00; Summary credit balance = 4800.00; Amount = 250.00 → Available 200.00; declined with response '05', reason '4100'
- CAPAM-BR-007: Summary credit limit = 5000.00; Summary credit balance = 4800.00; Amount = 200.00 → Approved with response '00', approved amount 200.00
- CAPAM-BR-008: Summary = none; Account credit limit = 3000.00; Account current balance = 2900.00; Amount = 150.00 → Available 100.00; declined with reason '4100'
- CAPAM-BR-008: Summary = none; Account credit limit = 3000.00; Account current balance = 1000.00; Amount = 150.00 → Approved with response '00'
- CAPAM-BR-009: Summary = none; Account = not in account master; Amount = 1.00 → Declined with response '05', reason '3100', approved amount 0
- CAPAM-BR-010: Available credit (limit minus balance) = 1000.00; Transaction amount = 250.00 → Response code '00', approved amount 250.00, reason '0000'
- CAPAM-BR-010: Available credit (limit minus balance) = 1000.00; Transaction amount = 1500.00 → Response code '05', approved amount 0, reason '4100'
- CAPAM-BR-010: Card number = not in the card cross-reference → Response code '05', approved amount 0, reason '3100'
- CAPAM-BR-011: error = detail insert failed → A 'CSSL' record with location 'I004' and message 'IMS INSERT DETL FAILED' is written
- CAPAM-BR-012: error = 'I004' 'IMS INSERT DETL FAILED' (critical); messages still on request queue = 3 → The run ends; the 3 messages stay on the queue
- CAPAM-BR-012: error = 'A003' 'CUST NOT FOUND IN XREF' (warning) → The error is logged and processing continues

## Decision tables

#### Authorization decision by available credit

| Pending-authorization summary exists | Account in account master | Amount vs available credit | Decision and response code | Rule |
|---|---|---|---|---|
| Yes | Any | Exceeds credit limit minus credit balance | Decline for insufficient funds (response '05', approved amount 0) | CAPAM-BR-007 |
| Yes | Any | Equal to or below credit limit minus credit balance | Approve (response '00', approved amount = transaction amount) | CAPAM-BR-007 |
| No | Yes | Exceeds credit limit minus current balance | Decline for insufficient funds (response '05', approved amount 0) | CAPAM-BR-008 |
| No | Yes | Equal to or below credit limit minus current balance | Approve (response '00', approved amount = transaction amount) | CAPAM-BR-008 |
| No | No (including card not in cross-reference) | Any | Decline (response '05') | CAPAM-BR-009 |


## Design notes

- CAPAM-BR-001: A message consumer on the authorization request channel that takes requests one at a time and stops a processing cycle after the 500-request limit, so a new cycle or instance picks up the rest.
- CAPAM-BR-002: A typed request contract: map the 18 comma-delimited fields into named fields and convert the amount text to a decimal amount before the decision runs.
- CAPAM-BR-005: A keyed lookup of the account's pending-authorization summary by the account id from the card cross-reference. 'Not found' is a normal outcome, not an error.

## Open questions

- SME-136: The authorization processor handles up to 501 requests per cycle because it stops only once the count exceeds 500. Should the new system's per-cycle limit be exactly 500 or 501? (Authorization product owner) On CAPAM-BR-001, CAPAM-BR-010, CAPAM-BR-002, CAPAM-BR-006, CAPAM-BR-009, CAPAM-BR-003, CAPAM-BR-004.
- SME-137: Authorization decline reasons 4200 (card not active), 4300 (account closed), 5100 (card fraud) and 5200 (merchant fraud) exist, but nothing sets them. Should these checks be applied, and from which data? (Authorization product owner) On CAPAM-BR-001, CAPAM-BR-010, CAPAM-BR-002, CAPAM-BR-006, CAPAM-BR-009, CAPAM-BR-003, CAPAM-BR-004.
- SME-138: When the customer record for an authorization request is missing, the request can still be approved; reason 3100 applies only if it is declined for another reason. Should a request be approved when the customer record is missing? (Authorization product owner) On CAPAM-BR-001, CAPAM-BR-010, CAPAM-BR-002, CAPAM-BR-006, CAPAM-BR-009, CAPAM-BR-003, CAPAM-BR-004.
- SME-139: The authorization decision is sent to the requesting system (as a short-lived, non-persistent reply) before the decision is recorded in the database. If recording then fails, the requester already has a decision with no matching record. Is that acceptable, or must the reply, the summary update and the detail record succeed or fail together? (Architecture team / integration owner for the requesting system) On CAPAM-BR-001, CAPAM-BR-010, CAPAM-BR-002, CAPAM-BR-006, CAPAM-BR-009, CAPAM-BR-003, CAPAM-BR-004.
- SME-140: The authorization reply has an expiry value of 50 with no stated unit. What unit and duration should the new system's reply expiry use? (Integration team) On CAPAM-BR-001, CAPAM-BR-010, CAPAM-BR-002, CAPAM-BR-006, CAPAM-BR-009, CAPAM-BR-003, CAPAM-BR-004.
- SME-141: Confirm the business meaning of the legacy result codes for the authorization summary lookup: blank = found, 'FW' = found with warning, 'GE' = not found. (Architecture team) On CAPAM-BR-001, CAPAM-BR-010, CAPAM-BR-002, CAPAM-BR-006, CAPAM-BR-009, CAPAM-BR-003, CAPAM-BR-004.
- DEF-001: Is this intended? The summary-found flag is never reset between requests and is not set for a card missing from the cross-reference. Such a request is then decided against the previous request's summary figures and can be approved. Also, only available credit is checked: card status, expiry and account status are not looked at, because the profile step is empty. (Subject-matter expert) On CAPAM-BR-007, CAPAM-BR-009.
- DEF-018: Is this intended? The summary-found flag is not reset for each request. For a card that is not in the cross-reference the summary is not read, so the flag and credit figures left over from the previous request in the same run are used. If the previous request found a summary, the unknown card can be approved with '00'/'0000' against another account's credit instead of being declined with '3100'. (Subject-matter expert) On CAPAM-BR-003, CAPAM-BR-004.
- DEF-119: Is this intended? The I002 error log uses the detail record's card number as the event key, which at this point still holds the previous message's card (or blank on the first message), so the log can name the wrong card. (Subject-matter expert) On CAPAM-BR-006.
- DEF-166: Is this intended? A critical error ends the task with a normal return instead of a rollback, and the request message was read without syncpoint, so the failing message is lost and work already done for it (the reply sent, the summary updated) is kept. (Subject-matter expert) On CAPAM-BR-012.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (20 in all).
