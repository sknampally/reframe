# Feature specification: Enter Bill Payment from an active session

**Feature:** APPA-C24 · Account Profile and Payment Administration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (APPA-C24)

As a cardholder, I want the Bill Payment screen to open ready for my account ID only when I come from the menu within a session, so that payments can only be made by signed-on users.

Opens the Bill Payment screen ready for a cardholder to enter their account ID, but only from the menu within a signed-on session. It must never let anyone reach bill payment without a session: they are sent back to sign on.

**Acceptance scenarios:**

1. **Given** Menu option chosen: 10 'Bill Payment', **when** the Bill Payment function processes these inputs, **then** An empty bill payment screen is shown with the cursor in the account ID field and no message. (APPA-C24-AC-01)
2. **Given** Transaction: CB00 entered with no session data, **when** the Bill Payment function processes these inputs, **then** The sign-on screen is shown. (APPA-C24-AC-02)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C24-N-01**: The system shall open Bill Payment from the menu as an empty form with no messages, ready for the account ID. (restates APPA-REQ-F-143)
- **APPA-C24-N-02**: The system shall send anyone who reaches Bill Payment without a signed-on session to the sign-on screen. (restates APPA-REQ-N-002)

## Requirements

### Functional requirements

- **APPA-REQ-F-143** (formatting): The system shall open Bill Payment from the menu as an empty form with no messages, ready for the account ID. *As built today:* When the Bill Payment screen is entered for the first time from the menu, the system shall clear any error and message, show an empty bill payment screen with the cursor on the account ID field, and wait for input. Rules: APPA-BR-181.
- **APPA-REQ-N-002** (business rule): The system shall send anyone who reaches Bill Payment without a signed-on session to the sign-on screen. *As built today:* If the Bill Payment transaction is started without any session data (for example typed directly), then the system shall return the user to the sign-on screen (COSGN00C). Rules: APPA-BR-182.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-181 | Start payment from pre-selected account | formatting | WHEN the Bill Payment screen is entered for the first time from the menu, THE Bill Payment function SHALL clear any error and message, show an empty bill payment screen with the cursor on the account ID field, and wait for input. | medium | app/cbl/COBIL00C.cbl:101-122, app/cbl/COBIL00C.cbl:63-72, app/cbl/COMEN01C.cbl:50, app/cbl/COMEN01C.cbl:177-187 |
| APPA-BR-182 | Start payment from pre-selected account | business rule | WHEN the Bill Payment transaction is started without any session data (for example typed directly), THE Bill Payment function SHALL return the user to the sign-on screen (COSGN00C). | medium | app/cbl/COBIL00C.cbl:101-122, app/cbl/COBIL00C.cbl:63-72, app/cbl/COMEN01C.cbl:50, app/cbl/COMEN01C.cbl:177-187 |

### Key entities

- CVACT01Y (file record)
- CVACT03Y (file record)
- CVTRA05Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)

### Needs clarification

- SME-086: What format and length must the transaction number generated for a bill payment have? (Data architecture team) On APPA-BR-182.
- SME-087: A new bill payment's transaction number is the latest transaction number plus one. Must the new system guarantee that two payments made at the same time cannot get the same number? (Payments architecture team) On APPA-BR-182.
- SME-088: A bill payment records the transaction first and then reduces the account balance. If the balance update fails, must the transaction be undone, so that both are saved together or neither is? Does this order match how payments should be posted? (Payments business owner) On APPA-BR-182.
- SME-089: If the card lookup for the account fails during a bill payment, should the payment be stopped and not recorded? (Business analyst, payments) On APPA-BR-182.

### Decision table gaps

None.
