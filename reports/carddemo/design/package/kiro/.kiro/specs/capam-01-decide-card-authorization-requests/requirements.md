# Requirements: Decide card authorization requests (CAPAM-C01)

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
