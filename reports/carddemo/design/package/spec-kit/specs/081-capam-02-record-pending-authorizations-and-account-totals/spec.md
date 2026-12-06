# Feature specification: Record pending authorizations and account totals

**Feature:** CAPAM-C02 · Card Authorization and Pending Authorization Management · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CAPAM-C02)

As a card issuer, I want every decided authorization for a known card recorded with running approved and declined totals for its account, so that later authorizations see the credit already used.

Keeps a running summary for each account of the authorizations decided for its known cards: approved and declined counts and amounts, the credit balance, and the limits taken from the account. Later authorization decisions use this summary to see credit already used. It must never miss adding an approved amount to the credit balance, and a failure to save the summary must stop processing.

**Acceptance scenarios:**

1. **Given** Pending authorization summary for the account: none; Account credit limit: 5000.00; Response code: '00' (approved); Approved amount: 120.00, **when** the Pending Authorization Summary Maintenance processes these inputs, **then** A new summary is inserted with credit limit 5000.00, approved count 1, approved amount 120.00, credit balance 120.00 and cash balance 0 (CAPAM-C02-AC-01)
2. **Given** Existing summary declined count: 2; Response code: '05' (declined), **when** the Pending Authorization Summary Maintenance processes these inputs, **then** Declined count becomes 3 and the declined amount adds the value held in PA-TRANSACTION-AMT (which this program fills only later, in 8500-INSERT-AUTH, so it holds the previous request's amount) (CAPAM-C02-AC-02)
3. **Given** Card number: not in the card cross-reference, **when** the Pending Authorization Summary Maintenance processes these inputs, **then** No summary is created or updated (CAPAM-C02-AC-03)
4. **Given** summary existed: yes, **when** the authorization processor processes these inputs, **then** The existing summary is replaced with the updated totals (CAPAM-C02-AC-04)
5. **Given** summary existed: no, **when** the authorization processor processes these inputs, **then** A new summary is inserted for the account (CAPAM-C02-AC-05)
6. **Given** summary save status: 'II', **when** the authorization processor processes these inputs, **then** Error 'I003' 'IMS UPDATE SUMRY FAILED' is logged and the run ends; no detail is inserted (CAPAM-C02-AC-06)
7. **Given** Year-day date (YYDDD): 26339; Time: 14:30:15; Milliseconds: 250, **when** the Authorization Detail Recording processes these inputs, **then** Inverted key date 73660 (99999 - 26339) and inverted key time 856984749 (999999999 - 143015250) (CAPAM-C02-AC-07)
8. **Given** Two authorizations for the same card: one at 09:00:00.000, one at 10:00:00.000 the same day, **when** the Authorization Detail Recording processes these inputs, **then** The 10:00 one gets the smaller key time (963999999 vs 908999999 ... i.e. 999999999-100000000=899999999 < 909999999), so the newest sorts first (CAPAM-C02-AC-08)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C02-N-01**: The system shall keep, for each account with a known card, running counts and amounts of approved and declined authorizations, starting from zero, with credit limits refreshed from the account. Each approved amount shall be added to the account's credit balance. (restates CAPAM-REQ-F-012)
- **CAPAM-C02-N-02**: The system shall keep one pending-authorization summary per account, updating it when it exists and creating it when it does not. (restates CAPAM-REQ-F-013)
- **CAPAM-C02-N-03**: The system shall stop processing and log critical error 'I003' 'IMS UPDATE SUMRY FAILED' when an account's pending-authorization summary cannot be saved. (restates CAPAM-REQ-F-014)
- **CAPAM-C02-N-04**: The system shall keep each account's authorization details newest first. (restates CAPAM-REQ-F-015)

## Requirements

### Functional requirements

- **CAPAM-REQ-F-012** (business rule): The system shall keep, for each account with a known card, running counts and amounts of approved and declined authorizations, starting from zero, with credit limits refreshed from the account. Each approved amount shall be added to the account's credit balance. *As built today:* When a found card's authorization outcome is recorded, the system shall create a zeroed summary when none exists, refresh limits from the account, and add the approved count and amount to the totals and credit balance for an approval, or the declined count and amount to the declined totals for a decline. Rules: CAPAM-BR-013.
- **CAPAM-REQ-F-013** (design note): The system shall keep one pending-authorization summary per account, updating it when it exists and creating it when it does not. *As built today:* When the pending-authorization summary totals have been updated, the system shall replace the existing summary if one was found, or insert a new summary for the account if none was found. Rules: CAPAM-BR-014.
- **CAPAM-REQ-F-014** (error handling): The system shall stop processing and log critical error 'I003' 'IMS UPDATE SUMRY FAILED' when an account's pending-authorization summary cannot be saved. *As built today:* If saving the pending-authorization summary does not return an OK status, then the system shall log a critical error at location 'I003' with message 'IMS UPDATE SUMRY FAILED' and end the run. Rules: CAPAM-BR-015.
- **CAPAM-REQ-F-015** (design note): The system shall keep each account's authorization details newest first. *As built today:* When an authorization detail is about to be recorded, the system shall compute the inverted key date as 99999 minus the year-day date and the inverted key time as 999999999 minus (time × 1000 + milliseconds), so that details are kept newest first. Rules: CAPAM-BR-016.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CAPAM-BR-013 | Accumulate pending-authorization summary totals | business rule | WHEN a found card's authorization outcome is recorded (approved or declined), THE Pending Authorization Summary Maintenance SHALL create a zeroed summary when none exists, refresh limits from the account, and add the approved count and amount to the totals and credit balance, or the declined count and amount to the declined totals | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:798,801-803,805-806,808,810-811,813-815,817-822, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:798-834 |
| CAPAM-BR-014 | Save the pending-authorization summary | design note | WHEN the pending-authorization summary totals have been updated, THE authorization processor SHALL replace the existing summary if one was found, or insert a new summary for the account if none was found. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:824-847, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:790-791, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:1008-1010 |
| CAPAM-BR-015 | Save the pending-authorization summary | error handling | WHEN saving the pending-authorization summary does not return an OK status, THE authorization processor SHALL log critical error at location 'I003' with message 'IMS UPDATE SUMRY FAILED' and end the run. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:824-847, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:790-791, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:1008-1010 |
| CAPAM-BR-016 | Build descending authorization detail key | design note | WHEN an authorization detail is about to be recorded, THE Authorization Detail Recording SHALL compute the inverted key date as 99999 minus the year-day date and the inverted key time as 999999999 minus (time × 1000 + milliseconds) | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:854,857-859,861-866,868-869,871-872,874-875, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:857-875 |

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

- SME-136: The authorization processor handles up to 501 requests per cycle because it stops only once the count exceeds 500. Should the new system's per-cycle limit be exactly 500 or 501? (Authorization product owner) On CAPAM-BR-013, CAPAM-BR-016, CAPAM-BR-015.
- SME-137: Authorization decline reasons 4200 (card not active), 4300 (account closed), 5100 (card fraud) and 5200 (merchant fraud) exist, but nothing sets them. Should these checks be applied, and from which data? (Authorization product owner) On CAPAM-BR-013, CAPAM-BR-016, CAPAM-BR-015.
- SME-138: When the customer record for an authorization request is missing, the request can still be approved; reason 3100 applies only if it is declined for another reason. Should a request be approved when the customer record is missing? (Authorization product owner) On CAPAM-BR-013, CAPAM-BR-016, CAPAM-BR-015.
- SME-139: The authorization decision is sent to the requesting system (as a short-lived, non-persistent reply) before the decision is recorded in the database. If recording then fails, the requester already has a decision with no matching record. Is that acceptable, or must the reply, the summary update and the detail record succeed or fail together? (Architecture team / integration owner for the requesting system) On CAPAM-BR-013, CAPAM-BR-016, CAPAM-BR-015.
- SME-140: The authorization reply has an expiry value of 50 with no stated unit. What unit and duration should the new system's reply expiry use? (Integration team) On CAPAM-BR-013, CAPAM-BR-016, CAPAM-BR-015.
- SME-141: Confirm the business meaning of the legacy result codes for the authorization summary lookup: blank = found, 'FW' = found with warning, 'GE' = not found. (Architecture team) On CAPAM-BR-013, CAPAM-BR-016, CAPAM-BR-015.
- SME-142: For the pending-authorization running totals: should the declined-amount total use the current request amount, should an approval really reset the cash balance to zero, and should limits be refreshed when the account record was not found? (Card authorization product owner) On CAPAM-BR-013.
- DEF-124: Is this intended? The I003 error log uses the detail record's card number as the event key, which is only set later when the detail is built, so it holds the previous message's card (or blank). (Subject-matter expert) On CAPAM-BR-015.

### Decision table gaps

None.
