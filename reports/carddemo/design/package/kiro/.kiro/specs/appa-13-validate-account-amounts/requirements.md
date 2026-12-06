# Requirements: Validate account amounts (APPA-C13)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk high

## Introduction

Checks the five money amounts an operator can change on an account: Credit Limit, Cash Credit Limit, Current Balance, Current Cycle Credit and Current Cycle Debit. Each must be filled in and must be a valid currency amount before the change can be saved. It must never save a missing or badly formed amount. It must not add limit checks the business has not asked for: negative amounts are allowed, and the amounts are not compared with each other.

**User story:** As an operator, I want the credit limits, balance and cycle amounts checked as valid currency amounts, so that only well-formed amounts are saved on the account.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C13-N-01**: The system shall accept each of the five account amounts (Credit Limit, Cash Credit Limit, Current Balance, Current Cycle Credit, Current Cycle Debit) as a signed currency amount with two decimal places, keeping what the operator typed so it can be shown back. (restates APPA-REQ-F-070)
- **APPA-C13-N-02**: The system shall treat an amount left blank or entered as '*' as not supplied, and once an account has been fetched and changed, shall reject it with '<field name> must be supplied.' using the names 'Credit Limit', 'Cash Credit Limit', 'Current Balance', 'Current Cycle Credit Limit' and 'Current Cycle Debit Limit'. (restates APPA-REQ-F-071, APPA-REQ-F-072)
- **APPA-C13-N-03**: The system shall reject an amount that is not a valid currency amount with '<field name> is not valid'. (restates APPA-REQ-F-073)
- **APPA-C13-N-04**: The system shall accept any valid currency amount, including negative values, without checking minimum or maximum values or comparing one amount with another (for example, cash credit limit against credit limit). (restates APPA-REQ-F-074)

## Requirements

### Requirement 1: APPA-REQ-F-070 (design note)

**Business need (APPA-C13-N-01):** The system shall accept each of the five account amounts (Credit Limit, Cash Credit Limit, Current Balance, Current Cycle Credit, Current Cycle Debit) as a signed currency amount with two decimal places, keeping what the operator typed so it can be shown back.

**As built today:** When the operator types anything other than '*' or blank into Credit Limit, Cash Credit Limit, Current Balance, Current Cycle Credit or Current Cycle Debit, the system shall keep the entry as typed and, if it is a valid currency-formatted number, convert it to a signed amount with two decimals.

#### Acceptance criteria

1. When the operator types anything other than '*' or blank into Credit Limit, Cash Credit Limit, Current Balance, Current Cycle Credit or Current Cycle Debit, the system shall keep the entry as typed and, if it is a valid currency-formatted number, convert it to a signed amount with two decimals. (rules APPA-BR-098)
2. GIVEN Credit Limit entered: 5,000.00 WHEN the Account Update screen processes these inputs THEN The new credit limit is 5000.00 (APPA-C13-AC-01; APPA-BR-098)
3. GIVEN Current Balance entered: -125.50 WHEN the Account Update screen processes these inputs THEN The new current balance is -125.50 (APPA-C13-AC-02; APPA-BR-098)
4. GIVEN Cash Credit Limit entered: ABC WHEN the Account Update screen processes these inputs THEN The entry is kept as typed and no amount is converted (APPA-C13-AC-03; APPA-BR-098)

### Requirement 2: APPA-REQ-F-071 (design note)

**Business need (APPA-C13-N-02):** The system shall treat an amount left blank or entered as '*' as not supplied, and once an account has been fetched and changed, shall reject it with '<field name> must be supplied.' using the names 'Credit Limit', 'Cash Credit Limit', 'Current Balance', 'Current Cycle Credit Limit' and 'Current Cycle Debit Limit'.

**As built today:** When the operator enters '*' or leaves blank any of the five amount fields, the system shall treat that amount as not supplied.

#### Acceptance criteria

1. When the operator enters '*' or leaves blank any of the five amount fields, the system shall treat that amount as not supplied. (rules APPA-BR-099)
2. GIVEN Credit Limit entered: * WHEN the Account Update screen processes these inputs THEN Credit limit is treated as not supplied (APPA-C13-AC-04; APPA-BR-099)

### Requirement 3: APPA-REQ-F-072 (business rule)

**Business need (APPA-C13-N-02):** The system shall treat an amount left blank or entered as '*' as not supplied, and once an account has been fetched and changed, shall reject it with '<field name> must be supplied.' using the names 'Credit Limit', 'Cash Credit Limit', 'Current Balance', 'Current Cycle Credit Limit' and 'Current Cycle Debit Limit'.

**As built today:** If the account has been fetched, the operator has changed it, and an amount field is not supplied, then the system shall reject it with '<field name> must be supplied.', the field names being 'Credit Limit', 'Cash Credit Limit', 'Current Balance', 'Current Cycle Credit Limit' and 'Current Cycle Debit Limit'.

#### Acceptance criteria

1. If the account has been fetched, the operator has changed it, and an amount field is not supplied, then the system shall reject it with '<field name> must be supplied.', the field names being 'Credit Limit', 'Cash Credit Limit', 'Current Balance', 'Current Cycle Credit Limit' and 'Current Cycle Debit Limit'. (rules APPA-BR-100)
2. GIVEN An account has been fetched on the Update account screen, the operator has changed at least one value, and Credit Limit is cleared to blank WHEN The operator submits the changes THEN The changes are rejected, Credit Limit is flagged and the message 'Credit Limit must be supplied.' is shown (APPA-C13-AC-07; APPA-BR-100)
3. GIVEN An account has been fetched and changed, and Current Cycle Debit is entered as '*' WHEN The operator submits the changes THEN The changes are rejected with 'Current Cycle Debit Limit must be supplied.' (APPA-C13-AC-08; APPA-BR-100)

### Requirement 4: APPA-REQ-F-073 (business rule)

**Business need (APPA-C13-N-03):** The system shall reject an amount that is not a valid currency amount with '<field name> is not valid'.

**As built today:** If an amount field is supplied but is not a valid currency-formatted number, then the system shall reject it with '<field name> is not valid'.

#### Acceptance criteria

1. If an amount field is supplied but is not a valid currency-formatted number, then the system shall reject it with '<field name> is not valid'. (rules APPA-BR-101)
2. GIVEN Credit Limit entered: ABC WHEN the Account Update validation processes these inputs THEN Error 'Credit Limit is not valid' (APPA-C13-AC-05; APPA-BR-101)

### Requirement 5: APPA-REQ-F-074 (business rule)

**Business need (APPA-C13-N-04):** The system shall accept any valid currency amount, including negative values, without checking minimum or maximum values or comparing one amount with another (for example, cash credit limit against credit limit).

**As built today:** The system shall accept any validly formatted amount, including negative values, without checking minimum or maximum values or comparing one amount with another (such as cash credit limit against credit limit).

#### Acceptance criteria

1. The system shall accept any validly formatted amount, including negative values, without checking minimum or maximum values or comparing one amount with another (such as cash credit limit against credit limit). (rules APPA-BR-102)
2. GIVEN Credit Limit entered: -1,000.00; Cash Credit Limit entered: 9,999,999.00 WHEN the Account Update validation processes these inputs THEN Both amounts pass validation (APPA-C13-AC-06; APPA-BR-102)
