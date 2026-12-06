# Requirements: Report validation errors (APPA-C15)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk medium

## Introduction

Decides how validation errors are shown on the account update screen. Every field that fails is flagged so the user can see all of them, but only one message is shown: the first failure in the screen's checking order. Account Status is checked first and Primary Card Holder last. It must never hide a failing field, and must never replace an earlier field's message with a later one.

**User story:** As an operator, I want every failing field flagged but only one clear message shown, so that I can fix the errors one at a time in screen order.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C15-N-01**: When several fields fail at once, the system shall flag every failing field but show only the message of the first one in the screen's checking order, with Account Status checked first and Primary Card Holder last. (restates APPA-REQ-F-086)
- **APPA-C15-N-02**: When more than one date problem is found, the system shall still run every check but keep the first message raised, including any message an earlier field already raised. (restates APPA-REQ-F-087)

## Requirements

### Requirement 1: APPA-REQ-F-086 (business rule)

**Business need (APPA-C15-N-01):** When several fields fail at once, the system shall flag every failing field but show only the message of the first one in the screen's checking order, with Account Status checked first and Primary Card Holder last.

**As built today:** When several fields fail validation at once, the system shall flag every failing field but show only the message of the first failing field in the order the screen checks them, checking Account Status before the other fields and Primary Card Holder last.

#### Acceptance criteria

1. When several fields fail validation at once, the system shall flag every failing field but show only the message of the first failing field in the order the screen checks them, checking Account Status before the other fields and Primary Card Holder last. (rules APPA-BR-114, APPA-BR-115, APPA-BR-116, APPA-BR-104)
2. GIVEN Credit Limit entered: ABC; Current Balance entered: (blank) WHEN the Account Update screen processes these inputs THEN Only 'Credit Limit is not valid' is shown (APPA-C15-AC-01; APPA-BR-116)
3. GIVEN Phone Number 1 area code: 201; Phone Number 1 prefix: 555; Phone Number 1 line number: 1234 WHEN the account update screen processes these inputs THEN All three parts are marked valid (APPA-C15-AC-02; APPA-BR-104)

### Requirement 2: APPA-REQ-F-087 (formatting)

**Business need (APPA-C15-N-02):** When more than one date problem is found, the system shall still run every check but keep the first message raised, including any message an earlier field already raised.

**As built today:** When more than one date problem is found on the screen, the system shall still run every check but show only the first message raised, and keep any message already raised by an earlier field.

#### Acceptance criteria

1. When more than one date problem is found on the screen, the system shall still run every check but show only the first message raised, and keep any message already raised by an earlier field. (rules APPA-BR-117)
2. GIVEN On the Update account screen, an earlier field has already raised its error message, and both the open date and the customer's date of birth are invalid WHEN The user submits the changes THEN Every date check still runs and both date fields are flagged, but the message shown is the one raised by the earlier field, not a date message (APPA-C15-AC-03; APPA-BR-117)
3. GIVEN No other field has an error, and both the open date and the expiry date are invalid WHEN The user submits the changes THEN Both date fields are flagged, and only the message raised for the open date (the first date checked) is shown (APPA-C15-AC-04; APPA-BR-117)
