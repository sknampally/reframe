# Feature specification: Record the pending authorization

**Feature:** CAPAM-C08 · Card Authorization and Pending Authorization Management · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CAPAM-C08)

As a card issuer, I want every decided authorization for a known card recorded under the account's pending-authorization summary, so that approved and declined authorizations can be reviewed and matched later.

Records every decided authorization for a known card under its account's pending-authorization summary, with the full request and the decision. The record allows authorizations to be reviewed and matched later. Approved ones are marked pending ('P') and declined ones declined ('D'). A failure to record must stop processing.

**Acceptance scenarios:**

1. **Given** card in cross-reference: yes, account 00000000123; transaction amount: 75.00; decision: approved, **when** the authorization processor processes these inputs, **then** A detail is stored under account 00000000123 with response code '00', reason '0000' and approved amount 75.00 (CAPAM-C08-AC-01)
2. **Given** card in cross-reference: no, **when** the authorization processor processes these inputs, **then** No authorization detail is recorded (CAPAM-C08-AC-02)
3. **Given** decision: approved, response code '00', **when** the authorization processor processes these inputs, **then** Match status 'P', fraud flag blank, fraud report date blank (CAPAM-C08-AC-03)
4. **Given** decision: declined, response code '05', **when** the authorization processor processes these inputs, **then** Match status 'D', fraud flag blank, fraud report date blank (CAPAM-C08-AC-04)
5. **Given** detail insert status: not OK (e.g. 'II'), **when** the authorization processor processes these inputs, **then** Error 'I004' 'IMS INSERT DETL FAILED' is logged and the run ends (CAPAM-C08-AC-05)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C08-N-01**: The system shall record every decided authorization for a known card under its account, keeping every request field (dates, card number, type, expiry, message type and source, processing code, amount, merchant details, transaction id) and the reply's authorization id, response code, reason and approved amount. The record shall have match status 'P' (pending) when approved and 'D' (declined) otherwise, with a blank fraud flag and fraud report date. (restates CAPAM-REQ-F-065, CAPAM-REQ-F-066)
- **CAPAM-C08-N-02**: The system shall stop processing and log critical error 'I004' 'IMS INSERT DETL FAILED' with the card number when an authorization cannot be recorded. (restates CAPAM-REQ-F-067)

## Requirements

### Functional requirements

- **CAPAM-REQ-F-065** (design note): The system shall record every decided authorization for a known card under its account, keeping every request field (dates, card number, type, expiry, message type and source, processing code, amount, merchant details, transaction id) and the reply's authorization id, response code, reason and approved amount. The record shall have match status 'P' (pending) when approved and 'D' (declined) otherwise, with a blank fraud flag and fraud report date. *As built today:* When a card authorization request has been decided for a card found in the card cross-reference, the system shall record an authorization detail under that account's pending-authorization summary, copying every request field (dates, card number, type, expiry, message type and source, processing code, amount, merchant details, transaction id) and the reply's authorization id, response code, reason and approved amount. Rules: CAPAM-BR-068.
- **CAPAM-REQ-F-066** (business rule): The system shall record every decided authorization for a known card under its account, keeping every request field (dates, card number, type, expiry, message type and source, processing code, amount, merchant details, transaction id) and the reply's authorization id, response code, reason and approved amount. The record shall have match status 'P' (pending) when approved and 'D' (declined) otherwise, with a blank fraud flag and fraud report date. *As built today:* When the authorization is approved, the system shall store the detail with match status 'P' (pending), otherwise with match status 'D' (declined), and in both cases with a blank fraud flag and fraud report date. Rules: CAPAM-BR-069.
- **CAPAM-REQ-F-067** (error handling): The system shall stop processing and log critical error 'I004' 'IMS INSERT DETL FAILED' with the card number when an authorization cannot be recorded. *As built today:* If storing the authorization detail fails, then the system shall log a critical error at location 'I004' with message 'IMS INSERT DETL FAILED' and the card number, and end the run. Rules: CAPAM-BR-070.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CAPAM-BR-068 | Record pending-authorization detail | design note | WHEN a card authorization request has been decided for a card found in the card cross-reference, THE authorization processor SHALL record an authorization detail under that account's pending-authorization summary, copying every request field (dates, card number, type, expiry, message type and source, processing code, amount, merchant details, transaction id) and the reply's authorization id, response code, reason and approved amount. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:877-932, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:463-465, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:685-696, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:45-53 |
| CAPAM-BR-069 | Record pending-authorization detail | business rule | WHEN the authorization is approved, THE authorization processor SHALL store the detail with match status 'P' (pending); otherwise it SHALL store match status 'D' (declined); in both cases the fraud flag and fraud report date SHALL be blank. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:877-932, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:463-465, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:685-696, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:45-53 |
| CAPAM-BR-070 | Record pending-authorization detail | error handling | WHEN storing the authorization detail fails, THE authorization processor SHALL log critical error at location 'I004' with message 'IMS INSERT DETL FAILED' and the card number, and end the run. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:877-932, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:463-465, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:685-696, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:45-53 |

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

- SME-136: The authorization processor handles up to 501 requests per cycle because it stops only once the count exceeds 500. Should the new system's per-cycle limit be exactly 500 or 501? (Authorization product owner) On CAPAM-BR-070.
- SME-137: Authorization decline reasons 4200 (card not active), 4300 (account closed), 5100 (card fraud) and 5200 (merchant fraud) exist, but nothing sets them. Should these checks be applied, and from which data? (Authorization product owner) On CAPAM-BR-070.
- SME-138: When the customer record for an authorization request is missing, the request can still be approved; reason 3100 applies only if it is declined for another reason. Should a request be approved when the customer record is missing? (Authorization product owner) On CAPAM-BR-070.
- SME-139: The authorization decision is sent to the requesting system (as a short-lived, non-persistent reply) before the decision is recorded in the database. If recording then fails, the requester already has a decision with no matching record. Is that acceptable, or must the reply, the summary update and the detail record succeed or fail together? (Architecture team / integration owner for the requesting system) On CAPAM-BR-070.
- SME-140: The authorization reply has an expiry value of 50 with no stated unit. What unit and duration should the new system's reply expiry use? (Integration team) On CAPAM-BR-070.
- SME-141: Confirm the business meaning of the legacy result codes for the authorization summary lookup: blank = found, 'FW' = found with warning, 'GE' = not found. (Architecture team) On CAPAM-BR-070.
- DEF-061: Is this intended? The reply to the requester is sent before the summary and detail are written, and a critical failure ends the task with a normal return rather than a rollback, so a failed detail insert can leave the summary totals updated with no matching detail while the requester was told the authorization was approved. (Subject-matter expert) On CAPAM-BR-069, CAPAM-BR-070.

### Decision table gaps

None.
