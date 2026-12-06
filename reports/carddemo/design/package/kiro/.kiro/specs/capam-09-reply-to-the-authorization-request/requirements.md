# Requirements: Reply to the authorization request (CAPAM-C09)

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
