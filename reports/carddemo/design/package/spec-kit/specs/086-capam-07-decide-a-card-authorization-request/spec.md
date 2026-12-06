# Feature specification: Decide a card authorization request

**Feature:** CAPAM-C07 · Card Authorization and Pending Authorization Management · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CAPAM-C07)

As a card issuer, I want each incoming card authorization request to be approved or declined with a reason code based on the card, account and customer records and available credit, so that merchants get a consistent decision for every request.

Gives each authorization decision its reason code and handles a card whose account or customer is missing or cannot be read. Merchants get a consistent answer: '0000' when approved, '3100' when the card, account or customer is unknown, and '4100' for insufficient credit. A read failure on the card, account or customer records must stop processing, never produce a guessed decision.

**Acceptance scenarios:**

1. **Given** CCXREF file: closed / unavailable, **when** the Card Cross-Reference Lookup processes these inputs, **then** Critical error 'C001' 'FAILED TO READ XREF FILE' is logged and the program ends; no reply is sent (CAPAM-C07-AC-01)
2. **Given** Account number from cross-reference: 00000000099; Account master: no such account, **when** the Account Master Lookup processes these inputs, **then** Warning 'A002' 'ACCT NOT FOUND IN XREF' is logged and processing continues (CAPAM-C07-AC-02)
3. **Given** ACCTDAT file: I/O error, **when** the Account Master Lookup processes these inputs, **then** Critical error 'C002' 'FAILED TO READ ACCT FILE' is logged and the program ends (CAPAM-C07-AC-03)
4. **Given** Customer number from cross-reference: 000000123; Customer master: no such customer, **when** the Customer Master Lookup processes these inputs, **then** Warning 'A003' 'CUST NOT FOUND IN XREF' is logged and processing continues (CAPAM-C07-AC-04)
5. **Given** CUSTDAT file: I/O error, **when** the Customer Master Lookup processes these inputs, **then** Critical error 'C003' 'FAILED TO READ CUST FILE' is logged and the program ends (CAPAM-C07-AC-05)
6. **Given** Decision: approved, **when** the Authorization Decision processes these inputs, **then** Reason '0000' (CAPAM-C07-AC-06)
7. **Given** Card: in cross-reference; Account: not in account master; Summary: none, **when** the Authorization Decision processes these inputs, **then** Declined with reason '3100' (CAPAM-C07-AC-07)
8. **Given** Customer: not in customer master; Amount: above available credit, **when** the Authorization Decision processes these inputs, **then** Declined with reason '3100', not '4100' (CAPAM-C07-AC-08)
9. **Given** Available credit: 200.00; Amount: 250.00, **when** the Authorization Decision processes these inputs, **then** Declined with reason '4100' (CAPAM-C07-AC-09)
10. **Given** Card status: inactive; Amount: within available credit, **when** the Authorization Decision processes these inputs, **then** Approved with reason '0000'; '4200' is never returned (CAPAM-C07-AC-10)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C07-N-01**: The system shall stop processing and log a critical error when the card cross-reference, account or customer records cannot be read: 'C001' 'FAILED TO READ XREF FILE' (without replying to the request), 'C002' 'FAILED TO READ ACCT FILE' or 'C003' 'FAILED TO READ CUST FILE'. (restates CAPAM-REQ-F-056, CAPAM-REQ-F-058, CAPAM-REQ-F-060)
- **CAPAM-C07-N-02**: The system shall treat a known card whose account or customer cannot be found as not found and carry on deciding the request. It shall log warning 'A002' 'ACCT NOT FOUND IN XREF' with the account number, or 'A003' 'CUST NOT FOUND IN XREF' with the customer number. (restates CAPAM-REQ-F-057, CAPAM-REQ-F-059)
- **CAPAM-C07-N-03**: The system shall give reason code '0000' to an approval. It shall give '3100' to a decline where the card, account or customer was not found, even if the amount also exceeds the available credit, and '4100' to a decline for insufficient credit where all three were found. (restates CAPAM-REQ-F-061, CAPAM-REQ-F-062, CAPAM-REQ-F-063)
- **CAPAM-C07-N-04**: The system shall keep reason codes '4200' (card not active), '4300' (account closed), '5100' (card fraud), '5200' (merchant fraud) and '9000' (other) defined. No decision returns them today. (restates CAPAM-REQ-F-064)

## Requirements

### Functional requirements

- **CAPAM-REQ-F-056** (error handling): The system shall stop processing and log a critical error when the card cross-reference, account or customer records cannot be read: 'C001' 'FAILED TO READ XREF FILE' (without replying to the request), 'C002' 'FAILED TO READ ACCT FILE' or 'C003' 'FAILED TO READ CUST FILE'. *As built today:* If reading the card cross-reference fails for any reason other than record not found, then the system shall log critical error 'C001' with message 'FAILED TO READ XREF FILE' and end the program without replying to the request. Rules: CAPAM-BR-061.
- **CAPAM-REQ-F-057** (error handling): The system shall treat a known card whose account or customer cannot be found as not found and carry on deciding the request. It shall log warning 'A002' 'ACCT NOT FOUND IN XREF' with the account number, or 'A003' 'CUST NOT FOUND IN XREF' with the customer number. *As built today:* If a found card's account is not in the account master, then the system shall treat the account as not found, log warning 'A002' with message 'ACCT NOT FOUND IN XREF' and the account number, and continue. Rules: CAPAM-BR-062.
- **CAPAM-REQ-F-058** (error handling): The system shall stop processing and log a critical error when the card cross-reference, account or customer records cannot be read: 'C001' 'FAILED TO READ XREF FILE' (without replying to the request), 'C002' 'FAILED TO READ ACCT FILE' or 'C003' 'FAILED TO READ CUST FILE'. *As built today:* If reading the account master fails for a reason other than not found, then the system shall log critical error 'C002' 'FAILED TO READ ACCT FILE' and end the program. Rules: CAPAM-BR-062.
- **CAPAM-REQ-F-059** (error handling): The system shall treat a known card whose account or customer cannot be found as not found and carry on deciding the request. It shall log warning 'A002' 'ACCT NOT FOUND IN XREF' with the account number, or 'A003' 'CUST NOT FOUND IN XREF' with the customer number. *As built today:* If a found card's customer is not in the customer master, then the system shall treat the customer as not found, log warning 'A003' with message 'CUST NOT FOUND IN XREF' and the customer number, and continue. Rules: CAPAM-BR-063.
- **CAPAM-REQ-F-060** (error handling): The system shall stop processing and log a critical error when the card cross-reference, account or customer records cannot be read: 'C001' 'FAILED TO READ XREF FILE' (without replying to the request), 'C002' 'FAILED TO READ ACCT FILE' or 'C003' 'FAILED TO READ CUST FILE'. *As built today:* If reading the customer master fails for a reason other than not found, then the system shall log critical error 'C003' 'FAILED TO READ CUST FILE' and end the program. Rules: CAPAM-BR-063.
- **CAPAM-REQ-F-061** (business rule): The system shall give reason code '0000' to an approval. It shall give '3100' to a decline where the card, account or customer was not found, even if the amount also exceeds the available credit, and '4100' to a decline for insufficient credit where all three were found. *As built today:* When a request is approved, the system shall return reason code '0000'. Rules: CAPAM-BR-064.
- **CAPAM-REQ-F-062** (business rule): The system shall give reason code '0000' to an approval. It shall give '3100' to a decline where the card, account or customer was not found, even if the amount also exceeds the available credit, and '4100' to a decline for insufficient credit where all three were found. *As built today:* When a request is declined and the card was not in the cross-reference, or its account or customer was not found, the system shall return reason code '3100', even if the amount also exceeds the available credit. Rules: CAPAM-BR-065.
- **CAPAM-REQ-F-063** (business rule): The system shall give reason code '0000' to an approval. It shall give '3100' to a decline where the card, account or customer was not found, even if the amount also exceeds the available credit, and '4100' to a decline for insufficient credit where all three were found. *As built today:* When a request is declined because the amount exceeds the available credit and card, account and customer were all found, the system shall return reason code '4100'. Rules: CAPAM-BR-066.
- **CAPAM-REQ-F-064** (historical artifact): The system shall keep reason codes '4200' (card not active), '4300' (account closed), '5100' (card fraud), '5200' (merchant fraud) and '9000' (other) defined. No decision returns them today. *As built today:* The system shall keep reason codes '4200' (card not active), '4300' (account closed), '5100' (card fraud), '5200' (merchant fraud) and '9000' (other), which no step sets today and so are never returned. Rules: CAPAM-BR-067.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CAPAM-BR-061 | Look up card in cross-reference | error handling | WHEN reading the card cross-reference fails for any reason other than record not found, THE Card Cross-Reference Lookup SHALL log critical error 'C001' with message 'FAILED TO READ XREF FILE' and end the program without replying to the request. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:438-466, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:472-513, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:520-561, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:568-609 |
| CAPAM-BR-062 | Look up account in account master | error handling | WHEN a found card's account is not in the account master (ACCTDAT), THE Account Master Lookup SHALL treat the account as not found, log warning 'A002' with message 'ACCT NOT FOUND IN XREF' and the account number, and continue; WHEN the read fails for another reason it SHALL log critical error 'C002' 'FAILED TO READ ACCT FILE' and end the program. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:438-466, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:472-513, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:520-561, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:568-609 |
| CAPAM-BR-063 | Look up customer in customer master | error handling | WHEN a found card's customer is not in the customer master (CUSTDAT), THE Customer Master Lookup SHALL treat the customer as not found, log warning 'A003' with message 'CUST NOT FOUND IN XREF' and the customer number, and continue; WHEN the read fails for another reason it SHALL log critical error 'C003' 'FAILED TO READ CUST FILE' and end the program. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:438-466, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:472-513, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:520-561, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:568-609 |
| CAPAM-BR-064 | Assign decline reason code | business rule | WHEN a request is approved, THE Authorization Decision SHALL return reason code '0000'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:698-718, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:665-683, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:137-145, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:647-651 |
| CAPAM-BR-065 | Assign decline reason code | business rule | WHEN a request is declined and the card was not in the cross-reference, or its account or customer was not found, THE Authorization Decision SHALL return reason code '3100', even if the amount also exceeds the available credit. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:698-718, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:665-683, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:137-145, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:647-651 |
| CAPAM-BR-066 | Assign decline reason code | business rule | WHEN a request is declined because the amount exceeds the available credit and card, account and customer were all found, THE Authorization Decision SHALL return reason code '4100'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:698-718, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:665-683, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:137-145, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:647-651 |
| CAPAM-BR-067 | Assign decline reason code | historical artifact | THE Authorization Decision SHALL keep reason codes '4200' (card not active), '4300' (account closed), '5100' (card fraud), '5200' (merchant fraud) and '9000' (other), but no step of the program sets any of these conditions today, so they are never returned. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:698-718, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:665-683, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:137-145, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:647-651 |

### Key entities

- CCPAUERY (file record)
- CCPAURQY (file record)
- CVACT01Y (file record)
- CVACT03Y (file record)
- CVCUS01Y (file record)
- CCPAURLY (working storage)
- CIPAUDTY (working storage)
- CIPAUSMY (working storage)

### Needs clarification

- SME-136: The authorization processor handles up to 501 requests per cycle because it stops only once the count exceeds 500. Should the new system's per-cycle limit be exactly 500 or 501? (Authorization product owner) On CAPAM-BR-061, CAPAM-BR-062, CAPAM-BR-063, CAPAM-BR-067.
- SME-137: Authorization decline reasons 4200 (card not active), 4300 (account closed), 5100 (card fraud) and 5200 (merchant fraud) exist, but nothing sets them. Should these checks be applied, and from which data? (Authorization product owner) On CAPAM-BR-061, CAPAM-BR-062, CAPAM-BR-063, CAPAM-BR-067.
- SME-138: When the customer record for an authorization request is missing, the request can still be approved; reason 3100 applies only if it is declined for another reason. Should a request be approved when the customer record is missing? (Authorization product owner) On CAPAM-BR-061, CAPAM-BR-062, CAPAM-BR-063, CAPAM-BR-067.
- SME-139: The authorization decision is sent to the requesting system (as a short-lived, non-persistent reply) before the decision is recorded in the database. If recording then fails, the requester already has a decision with no matching record. Is that acceptable, or must the reply, the summary update and the detail record succeed or fail together? (Architecture team / integration owner for the requesting system) On CAPAM-BR-061, CAPAM-BR-062, CAPAM-BR-063, CAPAM-BR-067.
- SME-140: The authorization reply has an expiry value of 50 with no stated unit. What unit and duration should the new system's reply expiry use? (Integration team) On CAPAM-BR-061, CAPAM-BR-062, CAPAM-BR-063, CAPAM-BR-067.
- SME-141: Confirm the business meaning of the legacy result codes for the authorization summary lookup: blank = found, 'FW' = found with warning, 'GE' = not found. (Architecture team) On CAPAM-BR-061, CAPAM-BR-062, CAPAM-BR-063, CAPAM-BR-067.
- DEF-018: Is this intended? The summary-found flag is not reset for each request. For a card that is not in the cross-reference the summary is not read, so the flag and credit figures left over from the previous request in the same run are used. If the previous request found a summary, the unknown card can be approved with '00'/'0000' against another account's credit instead of being declined with '3100'. (Subject-matter expert) On CAPAM-BR-061, CAPAM-BR-062, CAPAM-BR-063.
- DEF-019: Confirm this is deliberate: A missing customer does not cause a decline by itself, but it turns an insufficient-funds decline into reason '3100'. The other decline reasons (4200, 4300, 5100, 5200, 9000) are never produced, because the profile step that would set them is empty (CONTINUE). (Subject-matter expert) On CAPAM-BR-065, CAPAM-BR-067.

### Decision table gaps

- Authorization reason code: No rule gives a reason code for a decline where all records were found and the amount is within available credit; codes '4200', '4300', '5100', '5200' and '9000' exist but are never set.
