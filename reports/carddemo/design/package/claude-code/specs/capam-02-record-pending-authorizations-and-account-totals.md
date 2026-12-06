# Record pending authorizations and account totals (CAPAM-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Card Authorization and Pending Authorization Management · runs as online · risk high

## Introduction

Keeps a running summary for each account of the authorizations decided for its known cards: approved and declined counts and amounts, the credit balance, and the limits taken from the account. Later authorization decisions use this summary to see credit already used. It must never miss adding an approved amount to the credit balance, and a failure to save the summary must stop processing.

**User story:** As a card issuer, I want every decided authorization for a known card recorded with running approved and declined totals for its account, so that later authorizations see the credit already used.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C02-N-01**: The system shall keep, for each account with a known card, running counts and amounts of approved and declined authorizations, starting from zero, with credit limits refreshed from the account. Each approved amount shall be added to the account's credit balance. (restates CAPAM-REQ-F-012)
- **CAPAM-C02-N-02**: The system shall keep one pending-authorization summary per account, updating it when it exists and creating it when it does not. (restates CAPAM-REQ-F-013)
- **CAPAM-C02-N-03**: The system shall stop processing and log critical error 'I003' 'IMS UPDATE SUMRY FAILED' when an account's pending-authorization summary cannot be saved. (restates CAPAM-REQ-F-014)
- **CAPAM-C02-N-04**: The system shall keep each account's authorization details newest first. (restates CAPAM-REQ-F-015)

## Requirements

### Requirement 1: CAPAM-REQ-F-012 (business rule)

**Business need (CAPAM-C02-N-01):** The system shall keep, for each account with a known card, running counts and amounts of approved and declined authorizations, starting from zero, with credit limits refreshed from the account. Each approved amount shall be added to the account's credit balance.

**As built today:** When a found card's authorization outcome is recorded, the system shall create a zeroed summary when none exists, refresh limits from the account, and add the approved count and amount to the totals and credit balance for an approval, or the declined count and amount to the declined totals for a decline.

#### Acceptance criteria

1. When a found card's authorization outcome is recorded, the system shall create a zeroed summary when none exists, refresh limits from the account, and add the approved count and amount to the totals and credit balance for an approval, or the declined count and amount to the declined totals for a decline. (rules CAPAM-BR-013)
2. GIVEN Pending authorization summary for the account: none; Account credit limit: 5000.00; Response code: '00' (approved); Approved amount: 120.00 WHEN the Pending Authorization Summary Maintenance processes these inputs THEN A new summary is inserted with credit limit 5000.00, approved count 1, approved amount 120.00, credit balance 120.00 and cash balance 0 (CAPAM-C02-AC-01; CAPAM-BR-013)
3. GIVEN Existing summary declined count: 2; Response code: '05' (declined) WHEN the Pending Authorization Summary Maintenance processes these inputs THEN Declined count becomes 3 and the declined amount adds the value held in PA-TRANSACTION-AMT (which this program fills only later, in 8500-INSERT-AUTH, so it holds the previous request's amount) (CAPAM-C02-AC-02; CAPAM-BR-013)
4. GIVEN Card number: not in the card cross-reference WHEN the Pending Authorization Summary Maintenance processes these inputs THEN No summary is created or updated (CAPAM-C02-AC-03; CAPAM-BR-013)

### Requirement 2: CAPAM-REQ-F-013 (design note)

**Business need (CAPAM-C02-N-02):** The system shall keep one pending-authorization summary per account, updating it when it exists and creating it when it does not.

**As built today:** When the pending-authorization summary totals have been updated, the system shall replace the existing summary if one was found, or insert a new summary for the account if none was found.

#### Acceptance criteria

1. When the pending-authorization summary totals have been updated, the system shall replace the existing summary if one was found, or insert a new summary for the account if none was found. (rules CAPAM-BR-014)
2. GIVEN summary existed: yes WHEN the authorization processor processes these inputs THEN The existing summary is replaced with the updated totals (CAPAM-C02-AC-04; CAPAM-BR-014)
3. GIVEN summary existed: no WHEN the authorization processor processes these inputs THEN A new summary is inserted for the account (CAPAM-C02-AC-05; CAPAM-BR-014)

### Requirement 3: CAPAM-REQ-F-014 (error handling)

**Business need (CAPAM-C02-N-03):** The system shall stop processing and log critical error 'I003' 'IMS UPDATE SUMRY FAILED' when an account's pending-authorization summary cannot be saved.

**As built today:** If saving the pending-authorization summary does not return an OK status, then the system shall log a critical error at location 'I003' with message 'IMS UPDATE SUMRY FAILED' and end the run.

#### Acceptance criteria

1. If saving the pending-authorization summary does not return an OK status, then the system shall log a critical error at location 'I003' with message 'IMS UPDATE SUMRY FAILED' and end the run. (rules CAPAM-BR-015)
2. GIVEN summary save status: 'II' WHEN the authorization processor processes these inputs THEN Error 'I003' 'IMS UPDATE SUMRY FAILED' is logged and the run ends; no detail is inserted (CAPAM-C02-AC-06; CAPAM-BR-015)

### Requirement 4: CAPAM-REQ-F-015 (design note)

**Business need (CAPAM-C02-N-04):** The system shall keep each account's authorization details newest first.

**As built today:** When an authorization detail is about to be recorded, the system shall compute the inverted key date as 99999 minus the year-day date and the inverted key time as 999999999 minus (time × 1000 + milliseconds), so that details are kept newest first.

#### Acceptance criteria

1. When an authorization detail is about to be recorded, the system shall compute the inverted key date as 99999 minus the year-day date and the inverted key time as 999999999 minus (time × 1000 + milliseconds), so that details are kept newest first. (rules CAPAM-BR-016)
2. GIVEN Year-day date (YYDDD): 26339; Time: 14:30:15; Milliseconds: 250 WHEN the Authorization Detail Recording processes these inputs THEN Inverted key date 73660 (99999 - 26339) and inverted key time 856984749 (999999999 - 143015250) (CAPAM-C02-AC-07; CAPAM-BR-016)
3. GIVEN Two authorizations for the same card: one at 09:00:00.000, one at 10:00:00.000 the same day WHEN the Authorization Detail Recording processes these inputs THEN The 10:00 one gets the smaller key time (963999999 vs 908999999 ... i.e. 999999999-100000000=899999999 < 909999999), so the newest sorts first (CAPAM-C02-AC-08; CAPAM-BR-016)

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
| CAPAM-BR-013 | Accumulate pending-authorization summary totals | business rule | WHEN a found card's authorization outcome is recorded (approved or declined), THE Pending Authorization Summary Maintenance SHALL create a zeroed summary when none exists, refresh limits from the account, and add the approved count and amount to the totals and credit balance, or the declined count and amount to the declined totals | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:798,801-803,805-806,808,810-811,813-815,817-822, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:798-834 |
| CAPAM-BR-014 | Save the pending-authorization summary | design note | WHEN the pending-authorization summary totals have been updated, THE authorization processor SHALL replace the existing summary if one was found, or insert a new summary for the account if none was found. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:824-847, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:790-791, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:1008-1010 |
| CAPAM-BR-015 | Save the pending-authorization summary | error handling | WHEN saving the pending-authorization summary does not return an OK status, THE authorization processor SHALL log critical error at location 'I003' with message 'IMS UPDATE SUMRY FAILED' and end the run. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:824-847, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:790-791, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:1008-1010 |
| CAPAM-BR-016 | Build descending authorization detail key | design note | WHEN an authorization detail is about to be recorded, THE Authorization Detail Recording SHALL compute the inverted key date as 99999 minus the year-day date and the inverted key time as 999999999 minus (time × 1000 + milliseconds) | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:854,857-859,861-866,868-869,871-872,874-875, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:857-875 |

### Worked examples

- CAPAM-BR-013: Pending authorization summary for the account = none; Account credit limit = 5000.00; Response code = '00' (approved); Approved amount = 120.00 → A new summary is inserted with credit limit 5000.00, approved count 1, approved amount 120.00, credit balance 120.00 and cash balance 0
- CAPAM-BR-013: Existing summary declined count = 2; Response code = '05' (declined) → Declined count becomes 3 and the declined amount adds the value held in PA-TRANSACTION-AMT (which this program fills only later, in 8500-INSERT-AUTH, so it holds the previous request's amount)
- CAPAM-BR-013: Card number = not in the card cross-reference → No summary is created or updated
- CAPAM-BR-014: summary existed = yes → The existing summary is replaced with the updated totals
- CAPAM-BR-014: summary existed = no → A new summary is inserted for the account
- CAPAM-BR-015: summary save status = 'II' → Error 'I003' 'IMS UPDATE SUMRY FAILED' is logged and the run ends; no detail is inserted
- CAPAM-BR-016: Year-day date (YYDDD) = 26339; Time = 14:30:15; Milliseconds = 250 → Inverted key date 73660 (99999 - 26339) and inverted key time 856984749 (999999999 - 143015250)
- CAPAM-BR-016: Two authorizations for the same card = one at 09:00:00.000, one at 10:00:00.000 the same day → The 10:00 one gets the smaller key time (963999999 vs 908999999 ... i.e. 999999999-100000000=899999999 < 909999999), so the newest sorts first

## Decision tables

None.

## Design notes

- CAPAM-BR-014: An upsert of the summary keyed by account id, in the same transaction as the authorization detail it reflects.
- CAPAM-BR-016: Store the authorization date and time to the millisecond and index details by account and time descending, so they read newest first. The inverted date and time key (99999 minus the date, 999999999 minus the time) is needed only where data is exchanged with the legacy store.

## Open questions

- SME-136: The authorization processor handles up to 501 requests per cycle because it stops only once the count exceeds 500. Should the new system's per-cycle limit be exactly 500 or 501? (Authorization product owner) On CAPAM-BR-013, CAPAM-BR-016, CAPAM-BR-015.
- SME-137: Authorization decline reasons 4200 (card not active), 4300 (account closed), 5100 (card fraud) and 5200 (merchant fraud) exist, but nothing sets them. Should these checks be applied, and from which data? (Authorization product owner) On CAPAM-BR-013, CAPAM-BR-016, CAPAM-BR-015.
- SME-138: When the customer record for an authorization request is missing, the request can still be approved; reason 3100 applies only if it is declined for another reason. Should a request be approved when the customer record is missing? (Authorization product owner) On CAPAM-BR-013, CAPAM-BR-016, CAPAM-BR-015.
- SME-139: The authorization decision is sent to the requesting system (as a short-lived, non-persistent reply) before the decision is recorded in the database. If recording then fails, the requester already has a decision with no matching record. Is that acceptable, or must the reply, the summary update and the detail record succeed or fail together? (Architecture team / integration owner for the requesting system) On CAPAM-BR-013, CAPAM-BR-016, CAPAM-BR-015.
- SME-140: The authorization reply has an expiry value of 50 with no stated unit. What unit and duration should the new system's reply expiry use? (Integration team) On CAPAM-BR-013, CAPAM-BR-016, CAPAM-BR-015.
- SME-141: Confirm the business meaning of the legacy result codes for the authorization summary lookup: blank = found, 'FW' = found with warning, 'GE' = not found. (Architecture team) On CAPAM-BR-013, CAPAM-BR-016, CAPAM-BR-015.
- SME-142: For the pending-authorization running totals: should the declined-amount total use the current request amount, should an approval really reset the cash balance to zero, and should limits be refreshed when the account record was not found? (Card authorization product owner) On CAPAM-BR-013.
- DEF-124: Is this intended? The I003 error log uses the detail record's card number as the event key, which is only set later when the detail is built, so it holds the previous message's card (or blank). (Subject-matter expert) On CAPAM-BR-015.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (8 in all).
