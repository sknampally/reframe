# Requirements: Record the pending authorization (CAPAM-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Card Authorization and Pending Authorization Management · runs as online · risk high

## Introduction

Records every decided authorization for a known card under its account's pending-authorization summary, with the full request and the decision. The record allows authorizations to be reviewed and matched later. Approved ones are marked pending ('P') and declined ones declined ('D'). A failure to record must stop processing.

**User story:** As a card issuer, I want every decided authorization for a known card recorded under the account's pending-authorization summary, so that approved and declined authorizations can be reviewed and matched later.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C08-N-01**: The system shall record every decided authorization for a known card under its account, keeping every request field (dates, card number, type, expiry, message type and source, processing code, amount, merchant details, transaction id) and the reply's authorization id, response code, reason and approved amount. The record shall have match status 'P' (pending) when approved and 'D' (declined) otherwise, with a blank fraud flag and fraud report date. (restates CAPAM-REQ-F-065, CAPAM-REQ-F-066)
- **CAPAM-C08-N-02**: The system shall stop processing and log critical error 'I004' 'IMS INSERT DETL FAILED' with the card number when an authorization cannot be recorded. (restates CAPAM-REQ-F-067)

## Requirements

### Requirement 1: CAPAM-REQ-F-065 (design note)

**Business need (CAPAM-C08-N-01):** The system shall record every decided authorization for a known card under its account, keeping every request field (dates, card number, type, expiry, message type and source, processing code, amount, merchant details, transaction id) and the reply's authorization id, response code, reason and approved amount. The record shall have match status 'P' (pending) when approved and 'D' (declined) otherwise, with a blank fraud flag and fraud report date.

**As built today:** When a card authorization request has been decided for a card found in the card cross-reference, the system shall record an authorization detail under that account's pending-authorization summary, copying every request field (dates, card number, type, expiry, message type and source, processing code, amount, merchant details, transaction id) and the reply's authorization id, response code, reason and approved amount.

#### Acceptance criteria

1. When a card authorization request has been decided for a card found in the card cross-reference, the system shall record an authorization detail under that account's pending-authorization summary, copying every request field (dates, card number, type, expiry, message type and source, processing code, amount, merchant details, transaction id) and the reply's authorization id, response code, reason and approved amount. (rules CAPAM-BR-068)
2. GIVEN card in cross-reference: yes, account 00000000123; transaction amount: 75.00; decision: approved WHEN the authorization processor processes these inputs THEN A detail is stored under account 00000000123 with response code '00', reason '0000' and approved amount 75.00 (CAPAM-C08-AC-01; CAPAM-BR-068)
3. GIVEN card in cross-reference: no WHEN the authorization processor processes these inputs THEN No authorization detail is recorded (CAPAM-C08-AC-02; CAPAM-BR-068)

### Requirement 2: CAPAM-REQ-F-066 (business rule)

**Business need (CAPAM-C08-N-01):** The system shall record every decided authorization for a known card under its account, keeping every request field (dates, card number, type, expiry, message type and source, processing code, amount, merchant details, transaction id) and the reply's authorization id, response code, reason and approved amount. The record shall have match status 'P' (pending) when approved and 'D' (declined) otherwise, with a blank fraud flag and fraud report date.

**As built today:** When the authorization is approved, the system shall store the detail with match status 'P' (pending), otherwise with match status 'D' (declined), and in both cases with a blank fraud flag and fraud report date.

#### Acceptance criteria

1. When the authorization is approved, the system shall store the detail with match status 'P' (pending), otherwise with match status 'D' (declined), and in both cases with a blank fraud flag and fraud report date. (rules CAPAM-BR-069)
2. GIVEN decision: approved, response code '00' WHEN the authorization processor processes these inputs THEN Match status 'P', fraud flag blank, fraud report date blank (CAPAM-C08-AC-03; CAPAM-BR-069)
3. GIVEN decision: declined, response code '05' WHEN the authorization processor processes these inputs THEN Match status 'D', fraud flag blank, fraud report date blank (CAPAM-C08-AC-04; CAPAM-BR-069)

### Requirement 3: CAPAM-REQ-F-067 (error handling)

**Business need (CAPAM-C08-N-02):** The system shall stop processing and log critical error 'I004' 'IMS INSERT DETL FAILED' with the card number when an authorization cannot be recorded.

**As built today:** If storing the authorization detail fails, then the system shall log a critical error at location 'I004' with message 'IMS INSERT DETL FAILED' and the card number, and end the run.

#### Acceptance criteria

1. If storing the authorization detail fails, then the system shall log a critical error at location 'I004' with message 'IMS INSERT DETL FAILED' and the card number, and end the run. (rules CAPAM-BR-070)
2. GIVEN detail insert status: not OK (e.g. 'II') WHEN the authorization processor processes these inputs THEN Error 'I004' 'IMS INSERT DETL FAILED' is logged and the run ends (CAPAM-C08-AC-05; CAPAM-BR-070)
