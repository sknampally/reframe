# Requirements: Identify the account and card for a new transaction (OTEI-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Online Transaction Entry and Inquiry · runs as online · risk medium

## Introduction

Ties every new transaction to a real account and card. The user enters an account ID or a card number, and the system looks up the other in the card cross-reference. A transaction must never be added for an account or card that is not in the cross-reference, or when the lookup fails.

**User story:** As a card operations user, I want the new transaction's account and card checked against the card cross-reference, so that every added transaction belongs to a real account and card.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **OTEI-C05-N-01**: The system shall require an account ID or a card number for every new transaction, rejecting an entry with neither with 'Account or Card Number must be entered...'. (restates OTEI-REQ-F-042)
- **OTEI-C05-N-02**: The system shall accept an account ID only when it is numeric ('Account ID must be Numeric...') and in the card cross-reference ('Account ID NOT found...'), and shall then use the card linked to that account for the transaction, replacing any card number typed. (restates OTEI-REQ-F-043, OTEI-REQ-F-044, OTEI-REQ-F-045)
- **OTEI-C05-N-03**: When no account ID is given, the system shall accept a card number only when it is numeric ('Card Number must be Numeric...') and in the card cross-reference ('Card Number NOT found...'), and shall fill in the account linked to it. (restates OTEI-REQ-F-047, OTEI-REQ-F-048, OTEI-REQ-F-049)
- **OTEI-C05-N-04**: The system shall add nothing and say so ('Unable to lookup Acct in XREF AIX file...' or 'Unable to lookup Card # in XREF file...') when the cross-reference cannot be read, and shall log the cause. (restates OTEI-REQ-F-046, OTEI-REQ-F-050)

## Requirements

### Requirement 1: OTEI-REQ-F-042 (business rule)

**Business need (OTEI-C05-N-01):** The system shall require an account ID or a card number for every new transaction, rejecting an entry with neither with 'Account or Card Number must be entered...'.

**As built today:** If neither an account ID nor a card number is entered, then the system shall reject the entry with 'Account or Card Number must be entered...' and put the cursor on Account ID.

#### Acceptance criteria

1. If neither an account ID nor a card number is entered, then the system shall reject the entry with 'Account or Card Number must be entered...' and put the cursor on Account ID. (rules OTEI-BR-042)
2. GIVEN Account ID: (blank); Card Number: (blank) WHEN the Transaction Entry function processes these inputs THEN Nothing is added; the message 'Account or Card Number must be entered...' is shown. (OTEI-C05-AC-01; OTEI-BR-042) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: OTEI-REQ-F-043 (business rule)

**Business need (OTEI-C05-N-02):** The system shall accept an account ID only when it is numeric ('Account ID must be Numeric...') and in the card cross-reference ('Account ID NOT found...'), and shall then use the card linked to that account for the transaction, replacing any card number typed.

**As built today:** If the operator enters an Account ID that is not numeric, then the system shall reject the entry with 'Account ID must be Numeric...' and add nothing.

#### Acceptance criteria

1. If the operator enters an Account ID that is not numeric, then the system shall reject the entry with 'Account ID must be Numeric...' and add nothing. (rules OTEI-BR-043)
2. GIVEN Account ID: ABC12345678 WHEN the Add Transaction screen processes these inputs THEN 'Account ID must be Numeric...' is shown and no transaction is added (OTEI-C05-AC-02; OTEI-BR-043)

### Requirement 3: OTEI-REQ-F-044 (business rule)

**Business need (OTEI-C05-N-02):** The system shall accept an account ID only when it is numeric ('Account ID must be Numeric...') and in the card cross-reference ('Account ID NOT found...'), and shall then use the card linked to that account for the transaction, replacing any card number typed.

**As built today:** When the operator enters a numeric Account ID, the system shall look the account up in the card cross-reference by account (CXACAIX), put the linked card number in the Card Number field, replacing any card number typed, and record that card on the new transaction.

#### Acceptance criteria

1. When the operator enters a numeric Account ID, the system shall look the account up in the card cross-reference by account (CXACAIX), put the linked card number in the Card Number field, replacing any card number typed, and record that card on the new transaction. (rules OTEI-BR-044)
2. GIVEN Account ID: 00000000001; Card Number: (blank); Card linked to account in cross-reference: 4111111111111111 WHEN the Add Transaction screen processes these inputs THEN Card Number shows 4111111111111111 and the transaction is recorded against that card (OTEI-C05-AC-03; OTEI-BR-044)
3. GIVEN Account ID: 00000000001; Card Number: 5555555555554444; Card linked to account in cross-reference: 4111111111111111 WHEN the Add Transaction screen processes these inputs THEN The typed card number is replaced by 4111111111111111 without any warning (OTEI-C05-AC-04; OTEI-BR-044)

### Requirement 4: OTEI-REQ-F-045 (business rule)

**Business need (OTEI-C05-N-02):** The system shall accept an account ID only when it is numeric ('Account ID must be Numeric...') and in the card cross-reference ('Account ID NOT found...'), and shall then use the card linked to that account for the transaction, replacing any card number typed.

**As built today:** If the entered Account ID is not in the card cross-reference, then the system shall reject the entry with 'Account ID NOT found...' and add nothing.

#### Acceptance criteria

1. If the entered Account ID is not in the card cross-reference, then the system shall reject the entry with 'Account ID NOT found...' and add nothing. (rules OTEI-BR-045)
2. GIVEN Account ID: 99999999999; Account in cross-reference: no WHEN the Add Transaction screen processes these inputs THEN 'Account ID NOT found...' is shown and no transaction is added (OTEI-C05-AC-05; OTEI-BR-045)

### Requirement 5: OTEI-REQ-F-046 (error handling)

**Business need (OTEI-C05-N-04):** The system shall add nothing and say so ('Unable to lookup Acct in XREF AIX file...' or 'Unable to lookup Card # in XREF file...') when the cross-reference cannot be read, and shall log the cause.

**As built today:** If looking up the Account ID in the card cross-reference fails for any reason other than not found, then the system shall show 'Unable to lookup Acct in XREF AIX file...', log the response codes and add nothing.

#### Acceptance criteria

1. If looking up the Account ID in the card cross-reference fails for any reason other than not found, then the system shall show 'Unable to lookup Acct in XREF AIX file...', log the response codes and add nothing. (rules OTEI-BR-046)
2. GIVEN Account ID: 00000000001; Cross-reference by account file: closed WHEN the Add Transaction screen processes these inputs THEN 'Unable to lookup Acct in XREF AIX file...' is shown and no transaction is added (OTEI-C05-AC-06; OTEI-BR-046)

### Requirement 6: OTEI-REQ-F-047 (business rule)

**Business need (OTEI-C05-N-03):** When no account ID is given, the system shall accept a card number only when it is numeric ('Card Number must be Numeric...') and in the card cross-reference ('Card Number NOT found...'), and shall fill in the account linked to it.

**As built today:** If the Account ID is blank and the operator enters a Card Number that is not numeric, then the system shall reject the entry with 'Card Number must be Numeric...' and add nothing.

#### Acceptance criteria

1. If the Account ID is blank and the operator enters a Card Number that is not numeric, then the system shall reject the entry with 'Card Number must be Numeric...' and add nothing. (rules OTEI-BR-047)
2. GIVEN Account ID: (blank); Card Number: 4111-1111-1111 WHEN the Add Transaction screen processes these inputs THEN 'Card Number must be Numeric...' is shown and no transaction is added (OTEI-C05-AC-07; OTEI-BR-047)

### Requirement 7: OTEI-REQ-F-048 (business rule)

**Business need (OTEI-C05-N-03):** When no account ID is given, the system shall accept a card number only when it is numeric ('Card Number must be Numeric...') and in the card cross-reference ('Card Number NOT found...'), and shall fill in the account linked to it.

**As built today:** When the Account ID is blank and the operator enters a numeric Card Number, the system shall look the card up in the card cross-reference (CCXREF), fill in the Account ID linked to it, and record the entered card on the new transaction.

#### Acceptance criteria

1. When the Account ID is blank and the operator enters a numeric Card Number, the system shall look the card up in the card cross-reference (CCXREF), fill in the Account ID linked to it, and record the entered card on the new transaction. (rules OTEI-BR-048)
2. GIVEN Account ID: (blank); Card Number: 4111111111111111; Account linked to card in cross-reference: 00000000001 WHEN the Add Transaction screen processes these inputs THEN Account ID shows 00000000001 and the transaction is recorded against card 4111111111111111 (OTEI-C05-AC-08; OTEI-BR-048)

### Requirement 8: OTEI-REQ-F-049 (business rule)

**Business need (OTEI-C05-N-03):** When no account ID is given, the system shall accept a card number only when it is numeric ('Card Number must be Numeric...') and in the card cross-reference ('Card Number NOT found...'), and shall fill in the account linked to it.

**As built today:** If the entered Card Number is not in the card cross-reference, then the system shall reject the entry with 'Card Number NOT found...' and add nothing.

#### Acceptance criteria

1. If the entered Card Number is not in the card cross-reference, then the system shall reject the entry with 'Card Number NOT found...' and add nothing. (rules OTEI-BR-049)
2. GIVEN Account ID: (blank); Card Number: 9999999999999999; Card in cross-reference: no WHEN the Add Transaction screen processes these inputs THEN 'Card Number NOT found...' is shown and no transaction is added (OTEI-C05-AC-09; OTEI-BR-049)

### Requirement 9: OTEI-REQ-F-050 (error handling)

**Business need (OTEI-C05-N-04):** The system shall add nothing and say so ('Unable to lookup Acct in XREF AIX file...' or 'Unable to lookup Card # in XREF file...') when the cross-reference cannot be read, and shall log the cause.

**As built today:** If looking up the Card Number in the card cross-reference fails for any reason other than not found, then the system shall show 'Unable to lookup Card # in XREF file...', log the response codes and add nothing.

#### Acceptance criteria

1. If looking up the Card Number in the card cross-reference fails for any reason other than not found, then the system shall show 'Unable to lookup Card # in XREF file...', log the response codes and add nothing. (rules OTEI-BR-050)
2. GIVEN Account ID: (blank); Card Number: 4111111111111111; Card cross-reference file: unavailable WHEN the Add Transaction screen processes these inputs THEN 'Unable to lookup Card # in XREF file...' is shown and no transaction is added (OTEI-C05-AC-10; OTEI-BR-050)
