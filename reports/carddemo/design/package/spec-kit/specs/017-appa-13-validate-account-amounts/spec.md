# Feature specification: Validate account amounts

**Feature:** APPA-C13 · Account Profile and Payment Administration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (APPA-C13)

As an operator, I want the credit limits, balance and cycle amounts checked as valid currency amounts, so that only well-formed amounts are saved on the account.

Checks the five money amounts an operator can change on an account: Credit Limit, Cash Credit Limit, Current Balance, Current Cycle Credit and Current Cycle Debit. Each must be filled in and must be a valid currency amount before the change can be saved. It must never save a missing or badly formed amount. It must not add limit checks the business has not asked for: negative amounts are allowed, and the amounts are not compared with each other.

**Acceptance scenarios:**

1. **Given** Credit Limit entered: 5,000.00, **when** the Account Update screen processes these inputs, **then** The new credit limit is 5000.00 (APPA-C13-AC-01)
2. **Given** Current Balance entered: -125.50, **when** the Account Update screen processes these inputs, **then** The new current balance is -125.50 (APPA-C13-AC-02)
3. **Given** Cash Credit Limit entered: ABC, **when** the Account Update screen processes these inputs, **then** The entry is kept as typed and no amount is converted (APPA-C13-AC-03)
4. **Given** Credit Limit entered: *, **when** the Account Update screen processes these inputs, **then** Credit limit is treated as not supplied (APPA-C13-AC-04)
5. **Given** Credit Limit entered: ABC, **when** the Account Update validation processes these inputs, **then** Error 'Credit Limit is not valid' (APPA-C13-AC-05)
6. **Given** Credit Limit entered: -1,000.00; Cash Credit Limit entered: 9,999,999.00, **when** the Account Update validation processes these inputs, **then** Both amounts pass validation (APPA-C13-AC-06)
7. **Given** An account has been fetched on the Update account screen, the operator has changed at least one value, and Credit Limit is cleared to blank, **when** The operator submits the changes, **then** The changes are rejected, Credit Limit is flagged and the message 'Credit Limit must be supplied.' is shown (APPA-C13-AC-07)
8. **Given** An account has been fetched and changed, and Current Cycle Debit is entered as '*', **when** The operator submits the changes, **then** The changes are rejected with 'Current Cycle Debit Limit must be supplied.' (APPA-C13-AC-08)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C13-N-01**: The system shall accept each of the five account amounts (Credit Limit, Cash Credit Limit, Current Balance, Current Cycle Credit, Current Cycle Debit) as a signed currency amount with two decimal places, keeping what the operator typed so it can be shown back. (restates APPA-REQ-F-070)
- **APPA-C13-N-02**: The system shall treat an amount left blank or entered as '*' as not supplied, and once an account has been fetched and changed, shall reject it with '<field name> must be supplied.' using the names 'Credit Limit', 'Cash Credit Limit', 'Current Balance', 'Current Cycle Credit Limit' and 'Current Cycle Debit Limit'. (restates APPA-REQ-F-071, APPA-REQ-F-072)
- **APPA-C13-N-03**: The system shall reject an amount that is not a valid currency amount with '<field name> is not valid'. (restates APPA-REQ-F-073)
- **APPA-C13-N-04**: The system shall accept any valid currency amount, including negative values, without checking minimum or maximum values or comparing one amount with another (for example, cash credit limit against credit limit). (restates APPA-REQ-F-074)

## Requirements

### Functional requirements

- **APPA-REQ-F-070** (design note): The system shall accept each of the five account amounts (Credit Limit, Cash Credit Limit, Current Balance, Current Cycle Credit, Current Cycle Debit) as a signed currency amount with two decimal places, keeping what the operator typed so it can be shown back. *As built today:* When the operator types anything other than '*' or blank into Credit Limit, Cash Credit Limit, Current Balance, Current Cycle Credit or Current Cycle Debit, the system shall keep the entry as typed and, if it is a valid currency-formatted number, convert it to a signed amount with two decimals. Rules: APPA-BR-098.
- **APPA-REQ-F-071** (design note): The system shall treat an amount left blank or entered as '*' as not supplied, and once an account has been fetched and changed, shall reject it with '<field name> must be supplied.' using the names 'Credit Limit', 'Cash Credit Limit', 'Current Balance', 'Current Cycle Credit Limit' and 'Current Cycle Debit Limit'. *As built today:* When the operator enters '*' or leaves blank any of the five amount fields, the system shall treat that amount as not supplied. Rules: APPA-BR-099.
- **APPA-REQ-F-072** (business rule): The system shall treat an amount left blank or entered as '*' as not supplied, and once an account has been fetched and changed, shall reject it with '<field name> must be supplied.' using the names 'Credit Limit', 'Cash Credit Limit', 'Current Balance', 'Current Cycle Credit Limit' and 'Current Cycle Debit Limit'. *As built today:* If the account has been fetched, the operator has changed it, and an amount field is not supplied, then the system shall reject it with '<field name> must be supplied.', the field names being 'Credit Limit', 'Cash Credit Limit', 'Current Balance', 'Current Cycle Credit Limit' and 'Current Cycle Debit Limit'. Rules: APPA-BR-100.
- **APPA-REQ-F-073** (business rule): The system shall reject an amount that is not a valid currency amount with '<field name> is not valid'. *As built today:* If an amount field is supplied but is not a valid currency-formatted number, then the system shall reject it with '<field name> is not valid'. Rules: APPA-BR-101.
- **APPA-REQ-F-074** (business rule): The system shall accept any valid currency amount, including negative values, without checking minimum or maximum values or comparing one amount with another (for example, cash credit limit against credit limit). *As built today:* The system shall accept any validly formatted amount, including negative values, without checking minimum or maximum values or comparing one amount with another (such as cash credit limit against credit limit). Rules: APPA-BR-102.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-098 | Capture entered credit limit amount | design note | WHEN the operator types anything other than '*' or blank into Credit Limit, Cash Credit Limit, Current Balance, Current Cycle Credit or Current Cycle Debit, THE Account Update screen SHALL keep the entry as typed and, if it is a valid currency-formatted number, convert it to a signed amount with two decimals. | high | app/cbl/COACTUPC.cbl:1073-1140, app/cbl/COACTUPC.cbl:2180-2223, app/cbl/COACTUPC.cbl:1462-1527, app/cbl/COACTUPC.cbl:757-795 |
| APPA-BR-099 | Capture entered credit limit amount | design note | WHEN the operator enters '*' or leaves blank any of the five amount fields, THE Account Update screen SHALL treat that amount as not supplied. | high | app/cbl/COACTUPC.cbl:1073-1140, app/cbl/COACTUPC.cbl:2180-2223, app/cbl/COACTUPC.cbl:1462-1527, app/cbl/COACTUPC.cbl:757-795 |
| APPA-BR-100 | Validate signed monetary amount | business rule | WHEN the account has been fetched, the operator has changed it, and an amount field is not supplied, THE Account Update validation SHALL reject it with '<field name> must be supplied.', the field names being 'Credit Limit', 'Cash Credit Limit', 'Current Balance', 'Current Cycle Credit Limit' and 'Current Cycle Debit Limit'. | high | app/cbl/COACTUPC.cbl:1073-1140, app/cbl/COACTUPC.cbl:2180-2223, app/cbl/COACTUPC.cbl:1462-1527, app/cbl/COACTUPC.cbl:757-795 |
| APPA-BR-101 | Validate signed monetary amount | business rule | WHEN an amount field is supplied but is not a valid currency-formatted number, THE Account Update validation SHALL reject it with '<field name> is not valid'. | high | app/cbl/COACTUPC.cbl:1073-1140, app/cbl/COACTUPC.cbl:2180-2223, app/cbl/COACTUPC.cbl:1462-1527, app/cbl/COACTUPC.cbl:757-795 |
| APPA-BR-102 | Validate signed currency amounts | business rule | THE Account Update validation SHALL accept any validly formatted amount, including negative values, without checking minimum or maximum values or comparing one amount with another (such as cash credit limit against credit limit). | high | app/cbl/COACTUPC.cbl:1073-1140, app/cbl/COACTUPC.cbl:2180-2223, app/cbl/COACTUPC.cbl:1462-1527, app/cbl/COACTUPC.cbl:757-795 |

### Key entities

- CSMSG02Y (file record)
- CVACT01Y (file record)
- CVACT03Y (file record)
- CVCUS01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSLKPCDY (working storage)
- CSMSG01Y (working storage)
- CSSETATY (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CSUTLDPY (working storage)
- CSUTLDWY (working storage)
- CVCRD01Y (working storage)

### Needs clarification

- SME-065: Which telephone area codes are valid (the list runs from '201' to '989'), what is the full list, and how is it kept up to date? (Data governance) On APPA-BR-101.
- SME-067: Should operators be able to change an account's customer identifier on the account update screen? The legacy screen collects it and checks it for changes, but a note in the source says it is not editable. (Product owner, account administration) On APPA-BR-099.
- SME-069: If an operator enters only the last part of a phone number (the line number) and leaves the area code and prefix blank, the phone is treated as not entered and is not checked. Is that intended, or should a line number on its own trigger phone validation? (Business owner, account administration) On APPA-BR-101.
- SME-071: On the account update screen, must the credit limit be zero or more, must the cash credit limit be no higher than the credit limit, and should the current balance and the cycle credit and debit amounts be editable there at all? (Credit policy owner) On APPA-BR-102.
- DEF-037: Is this intended? The edit has no size or range check. A valid number with more than 10 whole digits fits the 15-character input but is converted into a 10-digit amount with no size-error handling, so it may be stored truncated. The cycle credit and cycle debit amounts are also labelled 'Current Cycle Credit Limit' and 'Current Cycle Debit Limit' in messages. (Subject-matter expert) On APPA-BR-099, APPA-BR-101, APPA-BR-102.

### Decision table gaps

None.
