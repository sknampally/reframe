# Requirements: Decide a card authorization request (CAPAM-C07)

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
