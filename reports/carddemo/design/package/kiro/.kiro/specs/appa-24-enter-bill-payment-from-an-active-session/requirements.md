# Requirements: Enter Bill Payment from an active session (APPA-C24)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk high

## Introduction

Opens the Bill Payment screen ready for a cardholder to enter their account ID, but only from the menu within a signed-on session. It must never let anyone reach bill payment without a session: they are sent back to sign on.

**User story:** As a cardholder, I want the Bill Payment screen to open ready for my account ID only when I come from the menu within a session, so that payments can only be made by signed-on users.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C24-N-01**: The system shall open Bill Payment from the menu as an empty form with no messages, ready for the account ID. (restates APPA-REQ-F-143)
- **APPA-C24-N-02**: The system shall send anyone who reaches Bill Payment without a signed-on session to the sign-on screen. (restates APPA-REQ-N-002)

## Requirements

### Requirement 1: APPA-REQ-F-143 (formatting)

**Business need (APPA-C24-N-01):** The system shall open Bill Payment from the menu as an empty form with no messages, ready for the account ID.

**As built today:** When the Bill Payment screen is entered for the first time from the menu, the system shall clear any error and message, show an empty bill payment screen with the cursor on the account ID field, and wait for input.

#### Acceptance criteria

1. When the Bill Payment screen is entered for the first time from the menu, the system shall clear any error and message, show an empty bill payment screen with the cursor on the account ID field, and wait for input. (rules APPA-BR-181)
2. GIVEN Menu option chosen: 10 'Bill Payment' WHEN the Bill Payment function processes these inputs THEN An empty bill payment screen is shown with the cursor in the account ID field and no message. (APPA-C24-AC-01; APPA-BR-181) *Legacy interaction: clear, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: APPA-REQ-N-002 (business rule)

**Business need (APPA-C24-N-02):** The system shall send anyone who reaches Bill Payment without a signed-on session to the sign-on screen.

**As built today:** If the Bill Payment transaction is started without any session data (for example typed directly), then the system shall return the user to the sign-on screen (COSGN00C).

#### Acceptance criteria

1. If the Bill Payment transaction is started without any session data (for example typed directly), then the system shall return the user to the sign-on screen (COSGN00C). (rules APPA-BR-182)
2. GIVEN Transaction: CB00 entered with no session data WHEN the Bill Payment function processes these inputs THEN The sign-on screen is shown. (APPA-C24-AC-02; APPA-BR-182)
