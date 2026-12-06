# Feature specification: Require a signed-on session

**Feature:** OTEI-C01 · Online Transaction Entry and Inquiry · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (OTEI-C01)

As a security officer, I want the transaction screens to send anyone without session data to sign-on, so that transactions can only be listed, viewed or added within a signed-on session.

Keeps the transaction screens closed to anyone who has not signed on. Whenever someone reaches the transaction list, the transaction details or the add-transaction screen without a signed-on session, they are sent to sign-on first. It must never show, list or accept a transaction outside a signed-on session.

**Acceptance scenarios:**

1. **Given** Session data length: 0, **when** the Transaction List processes these inputs, **then** The user is sent to the sign-on screen COSGN00C. (OTEI-C01-AC-01)
2. **Given** Session data: none (transaction CT01 entered directly), **when** the Transaction View processes these inputs, **then** Control passes to sign-on COSGN00C (OTEI-C01-AC-02)
3. **Given** how started: CT02 typed at a blank terminal, no sign-on, **when** the Transaction Entry function processes these inputs, **then** The user is sent to the sign-on screen. (OTEI-C01-AC-03)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **OTEI-C01-N-01**: The system shall let only signed-on users list, view or add transactions, and shall send anyone who reaches these screens without a signed-on session to the sign-on screen. (restates OTEI-REQ-F-001, OTEI-REQ-F-002, OTEI-REQ-F-003)

## Requirements

### Functional requirements

- **OTEI-REQ-F-001** (business rule): The system shall let only signed-on users list, view or add transactions, and shall send anyone who reaches these screens without a signed-on session to the sign-on screen. *As built today:* When the Transaction List (transaction CT00) is started with no session data passed to it, the system shall transfer control to the sign-on screen (COSGN00C). Rules: OTEI-BR-001.
- **OTEI-REQ-F-002** (business rule): The system shall let only signed-on users list, view or add transactions, and shall send anyone who reaches these screens without a signed-on session to the sign-on screen. *As built today:* When the Transaction View is started with no session data, the system shall send the user to the sign-on screen (COSGN00C). Rules: OTEI-BR-002.
- **OTEI-REQ-F-003** (business rule): The system shall let only signed-on users list, view or add transactions, and shall send anyone who reaches these screens without a signed-on session to the sign-on screen. *As built today:* When the add-transaction program is started without a communication area, for example transaction CT02 entered directly at a terminal, the system shall transfer control to the sign-on program (COSGN00C). Rules: OTEI-BR-003.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| OTEI-BR-001 | Transaction list screen entry and navigation routing | business rule | WHEN the Transaction List (transaction CT00) is started with no session data passed to it, THE Transaction List SHALL transfer control to the sign-on screen (COSGN00C). | high | app/cbl/COTRN00C.cbl:95-141, app/cbl/COTRN00C.cbl:510-521, app/cpy/CSMSG01Y.cpy:20-21, app/cbl/COTRN00C.cbl:36-37 |
| OTEI-BR-002 | Transaction View screen navigation keys | business rule | WHEN the Transaction View is started with no session data, THE Transaction View SHALL send the user to the sign-on screen (COSGN00C). | medium | app/cbl/COTRN01C.cbl:94-96, app/cbl/COTRN01C.cbl:115-127, app/cbl/COTRN01C.cbl:197-208 |
| OTEI-BR-003 | Screen navigation and entry from transaction list | business rule | WHEN the add-transaction program is started without a communication area (for example, transaction CT02 entered directly at a terminal), THE Transaction Entry function SHALL transfer control to the sign-on program (COSGN00C). | medium | app/cbl/COTRN02C.cbl:115-117, app/cbl/COTRN02C.cbl:500-511 |

### Key entities

- CVACT03Y (file record)
- CVTRA05Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CVACT01Y (working storage)

### Needs clarification

None.

### Decision table gaps

None.
