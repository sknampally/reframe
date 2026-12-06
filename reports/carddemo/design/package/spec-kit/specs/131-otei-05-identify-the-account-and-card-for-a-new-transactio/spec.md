# Feature specification: Identify the account and card for a new transaction

**Feature:** OTEI-C05 · Online Transaction Entry and Inquiry · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (OTEI-C05)

As a card operations user, I want the new transaction's account and card checked against the card cross-reference, so that every added transaction belongs to a real account and card.

Ties every new transaction to a real account and card. The user enters an account ID or a card number, and the system looks up the other in the card cross-reference. A transaction must never be added for an account or card that is not in the cross-reference, or when the lookup fails.

**Acceptance scenarios:**

1. **Given** Account ID: (blank); Card Number: (blank), **when** the Transaction Entry function processes these inputs, **then** Nothing is added; the message 'Account or Card Number must be entered...' is shown. (OTEI-C05-AC-01)
2. **Given** Account ID: ABC12345678, **when** the Add Transaction screen processes these inputs, **then** 'Account ID must be Numeric...' is shown and no transaction is added (OTEI-C05-AC-02)
3. **Given** Account ID: 00000000001; Card Number: (blank); Card linked to account in cross-reference: 4111111111111111, **when** the Add Transaction screen processes these inputs, **then** Card Number shows 4111111111111111 and the transaction is recorded against that card (OTEI-C05-AC-03)
4. **Given** Account ID: 00000000001; Card Number: 5555555555554444; Card linked to account in cross-reference: 4111111111111111, **when** the Add Transaction screen processes these inputs, **then** The typed card number is replaced by 4111111111111111 without any warning (OTEI-C05-AC-04)
5. **Given** Account ID: 99999999999; Account in cross-reference: no, **when** the Add Transaction screen processes these inputs, **then** 'Account ID NOT found...' is shown and no transaction is added (OTEI-C05-AC-05)
6. **Given** Account ID: 00000000001; Cross-reference by account file: closed, **when** the Add Transaction screen processes these inputs, **then** 'Unable to lookup Acct in XREF AIX file...' is shown and no transaction is added (OTEI-C05-AC-06)
7. **Given** Account ID: (blank); Card Number: 4111-1111-1111, **when** the Add Transaction screen processes these inputs, **then** 'Card Number must be Numeric...' is shown and no transaction is added (OTEI-C05-AC-07)
8. **Given** Account ID: (blank); Card Number: 4111111111111111; Account linked to card in cross-reference: 00000000001, **when** the Add Transaction screen processes these inputs, **then** Account ID shows 00000000001 and the transaction is recorded against card 4111111111111111 (OTEI-C05-AC-08)
9. **Given** Account ID: (blank); Card Number: 9999999999999999; Card in cross-reference: no, **when** the Add Transaction screen processes these inputs, **then** 'Card Number NOT found...' is shown and no transaction is added (OTEI-C05-AC-09)
10. **Given** Account ID: (blank); Card Number: 4111111111111111; Card cross-reference file: unavailable, **when** the Add Transaction screen processes these inputs, **then** 'Unable to lookup Card # in XREF file...' is shown and no transaction is added (OTEI-C05-AC-10)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **OTEI-C05-N-01**: The system shall require an account ID or a card number for every new transaction, rejecting an entry with neither with 'Account or Card Number must be entered...'. (restates OTEI-REQ-F-042)
- **OTEI-C05-N-02**: The system shall accept an account ID only when it is numeric ('Account ID must be Numeric...') and in the card cross-reference ('Account ID NOT found...'), and shall then use the card linked to that account for the transaction, replacing any card number typed. (restates OTEI-REQ-F-043, OTEI-REQ-F-044, OTEI-REQ-F-045)
- **OTEI-C05-N-03**: When no account ID is given, the system shall accept a card number only when it is numeric ('Card Number must be Numeric...') and in the card cross-reference ('Card Number NOT found...'), and shall fill in the account linked to it. (restates OTEI-REQ-F-047, OTEI-REQ-F-048, OTEI-REQ-F-049)
- **OTEI-C05-N-04**: The system shall add nothing and say so ('Unable to lookup Acct in XREF AIX file...' or 'Unable to lookup Card # in XREF file...') when the cross-reference cannot be read, and shall log the cause. (restates OTEI-REQ-F-046, OTEI-REQ-F-050)

## Requirements

### Functional requirements

- **OTEI-REQ-F-042** (business rule): The system shall require an account ID or a card number for every new transaction, rejecting an entry with neither with 'Account or Card Number must be entered...'. *As built today:* If neither an account ID nor a card number is entered, then the system shall reject the entry with 'Account or Card Number must be entered...' and put the cursor on Account ID. Rules: OTEI-BR-042.
- **OTEI-REQ-F-043** (business rule): The system shall accept an account ID only when it is numeric ('Account ID must be Numeric...') and in the card cross-reference ('Account ID NOT found...'), and shall then use the card linked to that account for the transaction, replacing any card number typed. *As built today:* If the operator enters an Account ID that is not numeric, then the system shall reject the entry with 'Account ID must be Numeric...' and add nothing. Rules: OTEI-BR-043.
- **OTEI-REQ-F-044** (business rule): The system shall accept an account ID only when it is numeric ('Account ID must be Numeric...') and in the card cross-reference ('Account ID NOT found...'), and shall then use the card linked to that account for the transaction, replacing any card number typed. *As built today:* When the operator enters a numeric Account ID, the system shall look the account up in the card cross-reference by account (CXACAIX), put the linked card number in the Card Number field, replacing any card number typed, and record that card on the new transaction. Rules: OTEI-BR-044.
- **OTEI-REQ-F-045** (business rule): The system shall accept an account ID only when it is numeric ('Account ID must be Numeric...') and in the card cross-reference ('Account ID NOT found...'), and shall then use the card linked to that account for the transaction, replacing any card number typed. *As built today:* If the entered Account ID is not in the card cross-reference, then the system shall reject the entry with 'Account ID NOT found...' and add nothing. Rules: OTEI-BR-045.
- **OTEI-REQ-F-046** (error handling): The system shall add nothing and say so ('Unable to lookup Acct in XREF AIX file...' or 'Unable to lookup Card # in XREF file...') when the cross-reference cannot be read, and shall log the cause. *As built today:* If looking up the Account ID in the card cross-reference fails for any reason other than not found, then the system shall show 'Unable to lookup Acct in XREF AIX file...', log the response codes and add nothing. Rules: OTEI-BR-046.
- **OTEI-REQ-F-047** (business rule): When no account ID is given, the system shall accept a card number only when it is numeric ('Card Number must be Numeric...') and in the card cross-reference ('Card Number NOT found...'), and shall fill in the account linked to it. *As built today:* If the Account ID is blank and the operator enters a Card Number that is not numeric, then the system shall reject the entry with 'Card Number must be Numeric...' and add nothing. Rules: OTEI-BR-047.
- **OTEI-REQ-F-048** (business rule): When no account ID is given, the system shall accept a card number only when it is numeric ('Card Number must be Numeric...') and in the card cross-reference ('Card Number NOT found...'), and shall fill in the account linked to it. *As built today:* When the Account ID is blank and the operator enters a numeric Card Number, the system shall look the card up in the card cross-reference (CCXREF), fill in the Account ID linked to it, and record the entered card on the new transaction. Rules: OTEI-BR-048.
- **OTEI-REQ-F-049** (business rule): When no account ID is given, the system shall accept a card number only when it is numeric ('Card Number must be Numeric...') and in the card cross-reference ('Card Number NOT found...'), and shall fill in the account linked to it. *As built today:* If the entered Card Number is not in the card cross-reference, then the system shall reject the entry with 'Card Number NOT found...' and add nothing. Rules: OTEI-BR-049.
- **OTEI-REQ-F-050** (error handling): The system shall add nothing and say so ('Unable to lookup Acct in XREF AIX file...' or 'Unable to lookup Card # in XREF file...') when the cross-reference cannot be read, and shall log the cause. *As built today:* If looking up the Card Number in the card cross-reference fails for any reason other than not found, then the system shall show 'Unable to lookup Card # in XREF file...', log the response codes and add nothing. Rules: OTEI-BR-050.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| OTEI-BR-042 | Require account or card number | business rule | WHEN neither an account ID nor a card number is entered, THE Transaction Entry function SHALL reject the entry with 'Account or Card Number must be entered...' and put the cursor on Account ID. | medium | app/cbl/COTRN02C.cbl:193-230, app/cbl/COTRN02C.cbl:516-534 |
| OTEI-BR-043 | Validate account ID and derive card | business rule | WHEN the operator enters an Account ID that is not numeric, THE Add Transaction screen SHALL reject the entry with 'Account ID must be Numeric...' and add nothing. | high | app/cbl/COTRN02C.cbl:193-230, app/cbl/COTRN02C.cbl:576-604, app/cbl/COTRN02C.cbl:609-637, app/cbl/COTRN02C.cbl:516-534 |
| OTEI-BR-044 | Validate account ID and derive card | business rule | WHEN the operator enters a numeric Account ID, THE Add Transaction screen SHALL look the account up in the card cross-reference by account (CXACAIX), put the linked card number in the Card Number field (replacing any card number typed) and record that card on the new transaction. | high | app/cbl/COTRN02C.cbl:193-230, app/cbl/COTRN02C.cbl:576-604, app/cbl/COTRN02C.cbl:609-637, app/cbl/COTRN02C.cbl:516-534 |
| OTEI-BR-045 | Look up card by account ID | business rule | WHEN the entered Account ID is not in the card cross-reference, THE Add Transaction screen SHALL reject the entry with 'Account ID NOT found...' and add nothing. | high | app/cbl/COTRN02C.cbl:193-230, app/cbl/COTRN02C.cbl:576-604, app/cbl/COTRN02C.cbl:609-637, app/cbl/COTRN02C.cbl:516-534 |
| OTEI-BR-046 | Look up card by account ID | error handling | WHEN looking up the Account ID in the card cross-reference fails for any reason other than not found, THE Add Transaction screen SHALL show 'Unable to lookup Acct in XREF AIX file...', log the response codes and add nothing. | high | app/cbl/COTRN02C.cbl:193-230, app/cbl/COTRN02C.cbl:576-604, app/cbl/COTRN02C.cbl:609-637, app/cbl/COTRN02C.cbl:516-534 |
| OTEI-BR-047 | Validate card number and derive account | business rule | WHEN the Account ID is blank and the operator enters a Card Number that is not numeric, THE Add Transaction screen SHALL reject the entry with 'Card Number must be Numeric...' and add nothing. | high | app/cbl/COTRN02C.cbl:193-230, app/cbl/COTRN02C.cbl:576-604, app/cbl/COTRN02C.cbl:609-637, app/cbl/COTRN02C.cbl:516-534 |
| OTEI-BR-048 | Validate card number and derive account | business rule | WHEN the Account ID is blank and the operator enters a numeric Card Number, THE Add Transaction screen SHALL look the card up in the card cross-reference (CCXREF), fill in the Account ID linked to it, and record the entered card on the new transaction. | high | app/cbl/COTRN02C.cbl:193-230, app/cbl/COTRN02C.cbl:576-604, app/cbl/COTRN02C.cbl:609-637, app/cbl/COTRN02C.cbl:516-534 |
| OTEI-BR-049 | Look up account by card number | business rule | WHEN the entered Card Number is not in the card cross-reference, THE Add Transaction screen SHALL reject the entry with 'Card Number NOT found...' and add nothing. | high | app/cbl/COTRN02C.cbl:193-230, app/cbl/COTRN02C.cbl:576-604, app/cbl/COTRN02C.cbl:609-637, app/cbl/COTRN02C.cbl:516-534 |
| OTEI-BR-050 | Look up account by card number | error handling | WHEN looking up the Card Number in the card cross-reference fails for any reason other than not found, THE Add Transaction screen SHALL show 'Unable to lookup Card # in XREF file...', log the response codes and add nothing. | high | app/cbl/COTRN02C.cbl:193-230, app/cbl/COTRN02C.cbl:576-604, app/cbl/COTRN02C.cbl:609-637, app/cbl/COTRN02C.cbl:516-534 |

### Key entities

- CVACT03Y (file record)
- CVTRA05Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CVACT01Y (working storage)

### Needs clarification

- DEF-017: Is this intended? When both an Account ID and a Card Number are entered, the account wins: the typed card number is overwritten with the card that the cross-reference links to the account, and nothing checks that the typed card belongs to that account. If an account has more than one card, the account path always takes the one card that the alternate-index read returns. (Subject-matter expert) On OTEI-BR-044, OTEI-BR-046, OTEI-BR-048, OTEI-BR-050.

### Decision table gaps

None.
