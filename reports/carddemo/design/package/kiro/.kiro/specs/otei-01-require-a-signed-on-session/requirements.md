# Requirements: Require a signed-on session (OTEI-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Online Transaction Entry and Inquiry · runs as online · risk high

## Introduction

Keeps the transaction screens closed to anyone who has not signed on. Whenever someone reaches the transaction list, the transaction details or the add-transaction screen without a signed-on session, they are sent to sign-on first. It must never show, list or accept a transaction outside a signed-on session.

**User story:** As a security officer, I want the transaction screens to send anyone without session data to sign-on, so that transactions can only be listed, viewed or added within a signed-on session.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **OTEI-C01-N-01**: The system shall let only signed-on users list, view or add transactions, and shall send anyone who reaches these screens without a signed-on session to the sign-on screen. (restates OTEI-REQ-F-001, OTEI-REQ-F-002, OTEI-REQ-F-003)

## Requirements

### Requirement 1: OTEI-REQ-F-001 (business rule)

**Business need (OTEI-C01-N-01):** The system shall let only signed-on users list, view or add transactions, and shall send anyone who reaches these screens without a signed-on session to the sign-on screen.

**As built today:** When the Transaction List (transaction CT00) is started with no session data passed to it, the system shall transfer control to the sign-on screen (COSGN00C).

#### Acceptance criteria

1. When the Transaction List (transaction CT00) is started with no session data passed to it, the system shall transfer control to the sign-on screen (COSGN00C). (rules OTEI-BR-001)
2. GIVEN Session data length: 0 WHEN the Transaction List processes these inputs THEN The user is sent to the sign-on screen COSGN00C. (OTEI-C01-AC-01; OTEI-BR-001)

### Requirement 2: OTEI-REQ-F-002 (business rule)

**Business need (OTEI-C01-N-01):** The system shall let only signed-on users list, view or add transactions, and shall send anyone who reaches these screens without a signed-on session to the sign-on screen.

**As built today:** When the Transaction View is started with no session data, the system shall send the user to the sign-on screen (COSGN00C).

#### Acceptance criteria

1. When the Transaction View is started with no session data, the system shall send the user to the sign-on screen (COSGN00C). (rules OTEI-BR-002)
2. GIVEN Session data: none (transaction CT01 entered directly) WHEN the Transaction View processes these inputs THEN Control passes to sign-on COSGN00C (OTEI-C01-AC-02; OTEI-BR-002)

### Requirement 3: OTEI-REQ-F-003 (business rule)

**Business need (OTEI-C01-N-01):** The system shall let only signed-on users list, view or add transactions, and shall send anyone who reaches these screens without a signed-on session to the sign-on screen.

**As built today:** When the add-transaction program is started without a communication area, for example transaction CT02 entered directly at a terminal, the system shall transfer control to the sign-on program (COSGN00C).

#### Acceptance criteria

1. When the add-transaction program is started without a communication area, for example transaction CT02 entered directly at a terminal, the system shall transfer control to the sign-on program (COSGN00C). (rules OTEI-BR-003)
2. GIVEN how started: CT02 typed at a blank terminal, no sign-on WHEN the Transaction Entry function processes these inputs THEN The user is sent to the sign-on screen. (OTEI-C01-AC-03; OTEI-BR-003)
