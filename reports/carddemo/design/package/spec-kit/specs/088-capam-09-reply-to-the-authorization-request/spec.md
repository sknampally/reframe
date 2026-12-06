# Feature specification: Reply to the authorization request

**Feature:** CAPAM-C09 · Card Authorization and Pending Authorization Management · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CAPAM-C09)

As a merchant's authorization channel, I want a formatted reply sent back on the requested reply queue, so that the outcome of my request reaches me promptly.

Sends the authorization decision back to the merchant's authorization channel as a short comma-separated reply, to the destination the request named, matched by its correlation id. The reply must carry exactly the decided response code, reason code and approved amount. A failure to send it must be logged as a critical error.

**Acceptance scenarios:**

1. **Given** request correlation id: X; request reply-to queue: R, **when** the authorization service processes these inputs, **then** A reply message with correlation id X is put to queue R and expires if not read within 5 seconds (CAPAM-C09-AC-01)
2. **Given** reply queue put result: failed, reason 2085, **when** the authorization service processes these inputs, **then** Error 'M004' 'FAILED TO PUT ON REPLY MQ' is logged to 'CSSL' and the task ends without processing further requests (CAPAM-C09-AC-02)
3. **Given** an approved request for card 4111111111111111, transaction id 'TXN0000000000001', authorization time '123456', with response code '00', reason code '0000' and approved amount 150.25, **when** the reply is built, **then** the reply holds 4111111111111111, TXN0000000000001, 123456, 00, 0000 and 150.25 in that order, each followed by a comma, with the amount shown as '150.25' (no minus sign) (CAPAM-C09-AC-03)
4. **Given** a decided request whose approved amount is -20.5, **when** the reply is built, **then** the amount in the reply is shown as '-20.50', followed by a comma (CAPAM-C09-AC-04)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C09-N-01**: The system shall reply to each authorization request with the card number, transaction id, authorization id code (the request's authorization time), response code, reason code and approved amount, each followed by a comma, with the amount shown with two decimals and a leading minus only when negative. (restates CAPAM-REQ-F-068)
- **CAPAM-C09-N-02**: The system shall send the reply to the reply-to destination named in the request, carrying the request's correlation id. The reply is non-persistent and expires after 5 seconds. (restates CAPAM-REQ-N-006)
- **CAPAM-C09-N-03**: The system shall log critical error 'M004' 'FAILED TO PUT ON REPLY MQ', with the completion and reason codes and the card number, and stop when a reply cannot be sent. (restates CAPAM-REQ-F-069)

## Requirements

### Functional requirements

- **CAPAM-REQ-F-068** (business rule): The system shall reply to each authorization request with the card number, transaction id, authorization id code (the request's authorization time), response code, reason code and approved amount, each followed by a comma, with the amount shown with two decimals and a leading minus only when negative. *As built today:* When the authorization decision has been made, the system shall build a comma-separated reply of card number, transaction id, authorization id code (the request's authorization time), response code, reason code and approved amount, each followed by a comma, with the amount shown with two decimals and a leading minus only when negative. Rules: CAPAM-BR-071.
- **CAPAM-REQ-N-006** (design note): The system shall send the reply to the reply-to destination named in the request, carrying the request's correlation id. The reply is non-persistent and expires after 5 seconds. *As built today:* When the reply has been built, the system shall put it as a non-persistent reply message, outside the unit of work, to the reply-to queue named in the request, carrying the request's correlation id and an expiry of 5 seconds. Rules: CAPAM-BR-072.
- **CAPAM-REQ-F-069** (error handling): The system shall log critical error 'M004' 'FAILED TO PUT ON REPLY MQ', with the completion and reason codes and the card number, and stop when a reply cannot be sent. *As built today:* If putting the reply on the reply queue fails, then the system shall write a critical error record with location 'M004' and message 'FAILED TO PUT ON REPLY MQ' (with the MQ completion and reason codes and the card number) to the error log queue, close its queues and end the task. Rules: CAPAM-BR-073.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CAPAM-BR-071 | Format the authorization reply text | business rule | WHEN the authorization decision has been made, THE authorization service SHALL build a comma-separated reply of card number, transaction id, authorization id code (the request's authorization time), response code, reason code and approved amount, each followed by a comma, with the amount shown with two decimals and a leading minus only when negative. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:660-662, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:65-66, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:720-732, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:411-414 |
| CAPAM-BR-072 | Send authorization reply message | design note | WHEN the reply has been built, THE authorization service SHALL put it as a non-persistent reply message, outside the unit of work, to the reply-to queue named in the request, carrying the request's correlation id and an expiry of 50 tenths of a second (5 seconds). | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:660-662, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:65-66, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:720-732, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:411-414 |
| CAPAM-BR-073 | Send authorization reply message | error handling | WHEN putting the reply on the reply queue fails, THE authorization service SHALL write a critical error record with location 'M004' and message 'FAILED TO PUT ON REPLY MQ' (with the MQ completion and reason codes and the card number) to the CICS error log queue, close its queues and end the task. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:660-662, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:65-66, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:720-732, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:411-414 |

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

- SME-136: The authorization processor handles up to 501 requests per cycle because it stops only once the count exceeds 500. Should the new system's per-cycle limit be exactly 500 or 501? (Authorization product owner) On CAPAM-BR-071, CAPAM-BR-073.
- SME-137: Authorization decline reasons 4200 (card not active), 4300 (account closed), 5100 (card fraud) and 5200 (merchant fraud) exist, but nothing sets them. Should these checks be applied, and from which data? (Authorization product owner) On CAPAM-BR-071, CAPAM-BR-073.
- SME-138: When the customer record for an authorization request is missing, the request can still be approved; reason 3100 applies only if it is declined for another reason. Should a request be approved when the customer record is missing? (Authorization product owner) On CAPAM-BR-071, CAPAM-BR-073.
- SME-139: The authorization decision is sent to the requesting system (as a short-lived, non-persistent reply) before the decision is recorded in the database. If recording then fails, the requester already has a decision with no matching record. Is that acceptable, or must the reply, the summary update and the detail record succeed or fail together? (Architecture team / integration owner for the requesting system) On CAPAM-BR-071, CAPAM-BR-072, CAPAM-BR-073.
- SME-140: The authorization reply has an expiry value of 50 with no stated unit. What unit and duration should the new system's reply expiry use? (Integration team) On CAPAM-BR-071, CAPAM-BR-073.
- SME-141: Confirm the business meaning of the legacy result codes for the authorization summary lookup: blank = found, 'FW' = found with warning, 'GE' = not found. (Architecture team) On CAPAM-BR-071, CAPAM-BR-073.
- DEF-096: Is this intended? The reply length counter (WS-RESP-LENGTH, starting at 1) is used as the STRING pointer and never reset, so the length sent is one byte longer than the text, and for the second and later requests handled in the same task each reply is appended after the previous one in the 200-byte buffer, sending earlier replies along with it and overflowing after a few messages. (Subject-matter expert) On CAPAM-BR-071, CAPAM-BR-072, CAPAM-BR-073.

### Decision table gaps

None.
