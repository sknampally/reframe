# Decide a card authorization request (CAPAM-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Card Authorization and Pending Authorization Management · runs as online · risk high

## Introduction

Gives each authorization decision its reason code and handles a card whose account or customer is missing or cannot be read. Merchants get a consistent answer: '0000' when approved, '3100' when the card, account or customer is unknown, and '4100' for insufficient credit. A read failure on the card, account or customer records must stop processing, never produce a guessed decision.

**User story:** As a card issuer, I want each incoming card authorization request to be approved or declined with a reason code based on the card, account and customer records and available credit, so that merchants get a consistent decision for every request.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C07-N-01**: The system shall stop processing and log a critical error when the card cross-reference, account or customer records cannot be read: 'C001' 'FAILED TO READ XREF FILE' (without replying to the request), 'C002' 'FAILED TO READ ACCT FILE' or 'C003' 'FAILED TO READ CUST FILE'. (restates CAPAM-REQ-F-056, CAPAM-REQ-F-058, CAPAM-REQ-F-060)
- **CAPAM-C07-N-02**: The system shall treat a known card whose account or customer cannot be found as not found and carry on deciding the request. It shall log warning 'A002' 'ACCT NOT FOUND IN XREF' with the account number, or 'A003' 'CUST NOT FOUND IN XREF' with the customer number. (restates CAPAM-REQ-F-057, CAPAM-REQ-F-059)
- **CAPAM-C07-N-03**: The system shall give reason code '0000' to an approval. It shall give '3100' to a decline where the card, account or customer was not found, even if the amount also exceeds the available credit, and '4100' to a decline for insufficient credit where all three were found. (restates CAPAM-REQ-F-061, CAPAM-REQ-F-062, CAPAM-REQ-F-063)
- **CAPAM-C07-N-04**: The system shall keep reason codes '4200' (card not active), '4300' (account closed), '5100' (card fraud), '5200' (merchant fraud) and '9000' (other) defined. No decision returns them today. (restates CAPAM-REQ-F-064)

## Requirements

### Requirement 1: CAPAM-REQ-F-056 (error handling)

**Business need (CAPAM-C07-N-01):** The system shall stop processing and log a critical error when the card cross-reference, account or customer records cannot be read: 'C001' 'FAILED TO READ XREF FILE' (without replying to the request), 'C002' 'FAILED TO READ ACCT FILE' or 'C003' 'FAILED TO READ CUST FILE'.

**As built today:** If reading the card cross-reference fails for any reason other than record not found, then the system shall log critical error 'C001' with message 'FAILED TO READ XREF FILE' and end the program without replying to the request.

#### Acceptance criteria

1. If reading the card cross-reference fails for any reason other than record not found, then the system shall log critical error 'C001' with message 'FAILED TO READ XREF FILE' and end the program without replying to the request. (rules CAPAM-BR-061)
2. GIVEN CCXREF file: closed / unavailable WHEN the Card Cross-Reference Lookup processes these inputs THEN Critical error 'C001' 'FAILED TO READ XREF FILE' is logged and the program ends; no reply is sent (CAPAM-C07-AC-01; CAPAM-BR-061)

### Requirement 2: CAPAM-REQ-F-057 (error handling)

**Business need (CAPAM-C07-N-02):** The system shall treat a known card whose account or customer cannot be found as not found and carry on deciding the request. It shall log warning 'A002' 'ACCT NOT FOUND IN XREF' with the account number, or 'A003' 'CUST NOT FOUND IN XREF' with the customer number.

**As built today:** If a found card's account is not in the account master, then the system shall treat the account as not found, log warning 'A002' with message 'ACCT NOT FOUND IN XREF' and the account number, and continue.

#### Acceptance criteria

1. If a found card's account is not in the account master, then the system shall treat the account as not found, log warning 'A002' with message 'ACCT NOT FOUND IN XREF' and the account number, and continue. (rules CAPAM-BR-062)
2. GIVEN Account number from cross-reference: 00000000099; Account master: no such account WHEN the Account Master Lookup processes these inputs THEN Warning 'A002' 'ACCT NOT FOUND IN XREF' is logged and processing continues (CAPAM-C07-AC-02; CAPAM-BR-062)

### Requirement 3: CAPAM-REQ-F-058 (error handling)

**Business need (CAPAM-C07-N-01):** The system shall stop processing and log a critical error when the card cross-reference, account or customer records cannot be read: 'C001' 'FAILED TO READ XREF FILE' (without replying to the request), 'C002' 'FAILED TO READ ACCT FILE' or 'C003' 'FAILED TO READ CUST FILE'.

**As built today:** If reading the account master fails for a reason other than not found, then the system shall log critical error 'C002' 'FAILED TO READ ACCT FILE' and end the program.

#### Acceptance criteria

1. If reading the account master fails for a reason other than not found, then the system shall log critical error 'C002' 'FAILED TO READ ACCT FILE' and end the program. (rules CAPAM-BR-062)
2. GIVEN ACCTDAT file: I/O error WHEN the Account Master Lookup processes these inputs THEN Critical error 'C002' 'FAILED TO READ ACCT FILE' is logged and the program ends (CAPAM-C07-AC-03; CAPAM-BR-062)

### Requirement 4: CAPAM-REQ-F-059 (error handling)

**Business need (CAPAM-C07-N-02):** The system shall treat a known card whose account or customer cannot be found as not found and carry on deciding the request. It shall log warning 'A002' 'ACCT NOT FOUND IN XREF' with the account number, or 'A003' 'CUST NOT FOUND IN XREF' with the customer number.

**As built today:** If a found card's customer is not in the customer master, then the system shall treat the customer as not found, log warning 'A003' with message 'CUST NOT FOUND IN XREF' and the customer number, and continue.

#### Acceptance criteria

1. If a found card's customer is not in the customer master, then the system shall treat the customer as not found, log warning 'A003' with message 'CUST NOT FOUND IN XREF' and the customer number, and continue. (rules CAPAM-BR-063)
2. GIVEN Customer number from cross-reference: 000000123; Customer master: no such customer WHEN the Customer Master Lookup processes these inputs THEN Warning 'A003' 'CUST NOT FOUND IN XREF' is logged and processing continues (CAPAM-C07-AC-04; CAPAM-BR-063)

### Requirement 5: CAPAM-REQ-F-060 (error handling)

**Business need (CAPAM-C07-N-01):** The system shall stop processing and log a critical error when the card cross-reference, account or customer records cannot be read: 'C001' 'FAILED TO READ XREF FILE' (without replying to the request), 'C002' 'FAILED TO READ ACCT FILE' or 'C003' 'FAILED TO READ CUST FILE'.

**As built today:** If reading the customer master fails for a reason other than not found, then the system shall log critical error 'C003' 'FAILED TO READ CUST FILE' and end the program.

#### Acceptance criteria

1. If reading the customer master fails for a reason other than not found, then the system shall log critical error 'C003' 'FAILED TO READ CUST FILE' and end the program. (rules CAPAM-BR-063)
2. GIVEN CUSTDAT file: I/O error WHEN the Customer Master Lookup processes these inputs THEN Critical error 'C003' 'FAILED TO READ CUST FILE' is logged and the program ends (CAPAM-C07-AC-05; CAPAM-BR-063)

### Requirement 6: CAPAM-REQ-F-061 (business rule)

**Business need (CAPAM-C07-N-03):** The system shall give reason code '0000' to an approval. It shall give '3100' to a decline where the card, account or customer was not found, even if the amount also exceeds the available credit, and '4100' to a decline for insufficient credit where all three were found.

**As built today:** When a request is approved, the system shall return reason code '0000'.

#### Acceptance criteria

1. When a request is approved, the system shall return reason code '0000'. (rules CAPAM-BR-064)
2. GIVEN Decision: approved WHEN the Authorization Decision processes these inputs THEN Reason '0000' (CAPAM-C07-AC-06; CAPAM-BR-064)

### Requirement 7: CAPAM-REQ-F-062 (business rule)

**Business need (CAPAM-C07-N-03):** The system shall give reason code '0000' to an approval. It shall give '3100' to a decline where the card, account or customer was not found, even if the amount also exceeds the available credit, and '4100' to a decline for insufficient credit where all three were found.

**As built today:** When a request is declined and the card was not in the cross-reference, or its account or customer was not found, the system shall return reason code '3100', even if the amount also exceeds the available credit.

#### Acceptance criteria

1. When a request is declined and the card was not in the cross-reference, or its account or customer was not found, the system shall return reason code '3100', even if the amount also exceeds the available credit. (rules CAPAM-BR-065)
2. GIVEN Card: in cross-reference; Account: not in account master; Summary: none WHEN the Authorization Decision processes these inputs THEN Declined with reason '3100' (CAPAM-C07-AC-07; CAPAM-BR-065)
3. GIVEN Customer: not in customer master; Amount: above available credit WHEN the Authorization Decision processes these inputs THEN Declined with reason '3100', not '4100' (CAPAM-C07-AC-08; CAPAM-BR-065)

### Requirement 8: CAPAM-REQ-F-063 (business rule)

**Business need (CAPAM-C07-N-03):** The system shall give reason code '0000' to an approval. It shall give '3100' to a decline where the card, account or customer was not found, even if the amount also exceeds the available credit, and '4100' to a decline for insufficient credit where all three were found.

**As built today:** When a request is declined because the amount exceeds the available credit and card, account and customer were all found, the system shall return reason code '4100'.

#### Acceptance criteria

1. When a request is declined because the amount exceeds the available credit and card, account and customer were all found, the system shall return reason code '4100'. (rules CAPAM-BR-066)
2. GIVEN Available credit: 200.00; Amount: 250.00 WHEN the Authorization Decision processes these inputs THEN Declined with reason '4100' (CAPAM-C07-AC-09; CAPAM-BR-066)

### Requirement 9: CAPAM-REQ-F-064 (historical artifact)

**Business need (CAPAM-C07-N-04):** The system shall keep reason codes '4200' (card not active), '4300' (account closed), '5100' (card fraud), '5200' (merchant fraud) and '9000' (other) defined. No decision returns them today.

**As built today:** The system shall keep reason codes '4200' (card not active), '4300' (account closed), '5100' (card fraud), '5200' (merchant fraud) and '9000' (other), which no step sets today and so are never returned.

#### Acceptance criteria

1. The system shall keep reason codes '4200' (card not active), '4300' (account closed), '5100' (card fraud), '5200' (merchant fraud) and '9000' (other), which no step sets today and so are never returned. (rules CAPAM-BR-067)
2. GIVEN Card status: inactive; Amount: within available credit WHEN the Authorization Decision processes these inputs THEN Approved with reason '0000'; '4200' is never returned (CAPAM-C07-AC-10; CAPAM-BR-067)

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
| CAPAM-BR-061 | Look up card in cross-reference | error handling | WHEN reading the card cross-reference fails for any reason other than record not found, THE Card Cross-Reference Lookup SHALL log critical error 'C001' with message 'FAILED TO READ XREF FILE' and end the program without replying to the request. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:438-466, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:472-513, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:520-561, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:568-609 |
| CAPAM-BR-062 | Look up account in account master | error handling | WHEN a found card's account is not in the account master (ACCTDAT), THE Account Master Lookup SHALL treat the account as not found, log warning 'A002' with message 'ACCT NOT FOUND IN XREF' and the account number, and continue; WHEN the read fails for another reason it SHALL log critical error 'C002' 'FAILED TO READ ACCT FILE' and end the program. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:438-466, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:472-513, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:520-561, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:568-609 |
| CAPAM-BR-063 | Look up customer in customer master | error handling | WHEN a found card's customer is not in the customer master (CUSTDAT), THE Customer Master Lookup SHALL treat the customer as not found, log warning 'A003' with message 'CUST NOT FOUND IN XREF' and the customer number, and continue; WHEN the read fails for another reason it SHALL log critical error 'C003' 'FAILED TO READ CUST FILE' and end the program. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:438-466, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:472-513, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:520-561, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:568-609 |
| CAPAM-BR-064 | Assign decline reason code | business rule | WHEN a request is approved, THE Authorization Decision SHALL return reason code '0000'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:698-718, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:665-683, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:137-145, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:647-651 |
| CAPAM-BR-065 | Assign decline reason code | business rule | WHEN a request is declined and the card was not in the cross-reference, or its account or customer was not found, THE Authorization Decision SHALL return reason code '3100', even if the amount also exceeds the available credit. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:698-718, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:665-683, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:137-145, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:647-651 |
| CAPAM-BR-066 | Assign decline reason code | business rule | WHEN a request is declined because the amount exceeds the available credit and card, account and customer were all found, THE Authorization Decision SHALL return reason code '4100'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:698-718, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:665-683, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:137-145, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:647-651 |
| CAPAM-BR-067 | Assign decline reason code | historical artifact | THE Authorization Decision SHALL keep reason codes '4200' (card not active), '4300' (account closed), '5100' (card fraud), '5200' (merchant fraud) and '9000' (other), but no step of the program sets any of these conditions today, so they are never returned. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:698-718, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:665-683, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:137-145, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:647-651 |

### Worked examples

- CAPAM-BR-061: CCXREF file = closed / unavailable → Critical error 'C001' 'FAILED TO READ XREF FILE' is logged and the program ends; no reply is sent
- CAPAM-BR-062: Account number from cross-reference = 00000000099; Account master = no such account → Warning 'A002' 'ACCT NOT FOUND IN XREF' is logged and processing continues
- CAPAM-BR-062: ACCTDAT file = I/O error → Critical error 'C002' 'FAILED TO READ ACCT FILE' is logged and the program ends
- CAPAM-BR-063: Customer number from cross-reference = 000000123; Customer master = no such customer → Warning 'A003' 'CUST NOT FOUND IN XREF' is logged and processing continues
- CAPAM-BR-063: CUSTDAT file = I/O error → Critical error 'C003' 'FAILED TO READ CUST FILE' is logged and the program ends
- CAPAM-BR-064: Decision = approved → Reason '0000'
- CAPAM-BR-065: Card = in cross-reference; Account = not in account master; Summary = none → Declined with reason '3100'
- CAPAM-BR-065: Customer = not in customer master; Amount = above available credit → Declined with reason '3100', not '4100'
- CAPAM-BR-066: Available credit = 200.00; Amount = 250.00 → Declined with reason '4100'
- CAPAM-BR-067: Card status = inactive; Amount = within available credit → Approved with reason '0000'; '4200' is never returned

## Decision tables

#### Authorization reason code

| Decision | Card in cross-reference, account and customer all found | Amount exceeds available credit | Reason code returned | Rule |
|---|---|---|---|---|
| Approved | - | - | '0000' | CAPAM-BR-064 |
| Declined | No | Any | '3100' | CAPAM-BR-065 |
| Declined | Yes | Yes | '4100' | CAPAM-BR-066 |
| Declined | Yes | No | **Gap:** No rule gives a reason code for a decline where all records were found and the amount is within available credit; codes '4200', '4300', '5100', '5200' and '9000' exist but are never set. | |


## Design notes

None.

## Open questions

- SME-136: The authorization processor handles up to 501 requests per cycle because it stops only once the count exceeds 500. Should the new system's per-cycle limit be exactly 500 or 501? (Authorization product owner) On CAPAM-BR-061, CAPAM-BR-062, CAPAM-BR-063, CAPAM-BR-067.
- SME-137: Authorization decline reasons 4200 (card not active), 4300 (account closed), 5100 (card fraud) and 5200 (merchant fraud) exist, but nothing sets them. Should these checks be applied, and from which data? (Authorization product owner) On CAPAM-BR-061, CAPAM-BR-062, CAPAM-BR-063, CAPAM-BR-067.
- SME-138: When the customer record for an authorization request is missing, the request can still be approved; reason 3100 applies only if it is declined for another reason. Should a request be approved when the customer record is missing? (Authorization product owner) On CAPAM-BR-061, CAPAM-BR-062, CAPAM-BR-063, CAPAM-BR-067.
- SME-139: The authorization decision is sent to the requesting system (as a short-lived, non-persistent reply) before the decision is recorded in the database. If recording then fails, the requester already has a decision with no matching record. Is that acceptable, or must the reply, the summary update and the detail record succeed or fail together? (Architecture team / integration owner for the requesting system) On CAPAM-BR-061, CAPAM-BR-062, CAPAM-BR-063, CAPAM-BR-067.
- SME-140: The authorization reply has an expiry value of 50 with no stated unit. What unit and duration should the new system's reply expiry use? (Integration team) On CAPAM-BR-061, CAPAM-BR-062, CAPAM-BR-063, CAPAM-BR-067.
- SME-141: Confirm the business meaning of the legacy result codes for the authorization summary lookup: blank = found, 'FW' = found with warning, 'GE' = not found. (Architecture team) On CAPAM-BR-061, CAPAM-BR-062, CAPAM-BR-063, CAPAM-BR-067.
- DEF-018: Is this intended? The summary-found flag is not reset for each request. For a card that is not in the cross-reference the summary is not read, so the flag and credit figures left over from the previous request in the same run are used. If the previous request found a summary, the unknown card can be approved with '00'/'0000' against another account's credit instead of being declined with '3100'. (Subject-matter expert) On CAPAM-BR-061, CAPAM-BR-062, CAPAM-BR-063.
- DEF-019: Confirm this is deliberate: A missing customer does not cause a decline by itself, but it turns an insufficient-funds decline into reason '3100'. The other decline reasons (4200, 4300, 5100, 5200, 9000) are never produced, because the profile step that would set them is empty (CONTINUE). (Subject-matter expert) On CAPAM-BR-065, CAPAM-BR-067.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (10 in all).
