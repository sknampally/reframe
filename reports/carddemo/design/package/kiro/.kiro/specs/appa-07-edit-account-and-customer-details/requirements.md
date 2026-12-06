# Requirements: Edit account and customer details (APPA-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk high

## Introduction

Lets the operator edit an account's and its customer's details once they are shown or after a failed check, while keeping the identifiers that tie the record together locked. It must never let the account number, customer number or country be changed from this screen.

**User story:** As an operator, I want to edit the account and customer details shown for review, while key identifiers stay protected, so that I can correct the profile without changing which account and customer it belongs to.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C07-N-01**: The system shall let the operator edit the account status, credit and cash credit limits, current balance, cycle credit and debit, open, expiry and reissue dates, account group, SSN, FICO score, date of birth, names, address, state, ZIP, both phone numbers, government ID, funds transfer account and primary card holder indicator while the details are under review or have failed validation. (restates APPA-REQ-F-040)
- **APPA-C07-N-02**: The system shall keep the account number, customer number and country protected from editing while the details are under review or have failed validation. (restates APPA-REQ-F-041)

## Requirements

### Requirement 1: APPA-REQ-F-040 (formatting)

**Business need (APPA-C07-N-01):** The system shall let the operator edit the account status, credit and cash credit limits, current balance, cycle credit and debit, open, expiry and reissue dates, account group, SSN, FICO score, date of birth, names, address, state, ZIP, both phone numbers, government ID, funds transfer account and primary card holder indicator while the details are under review or have failed validation.

**As built today:** While account details are shown for review (state 'S') or were rejected by validation (state 'E'), the system shall let the operator edit status, credit and cash limits, current balance, cycle credit and debit, open, expiry and reissue dates, group, SSN, FICO score, date of birth, names, address, state, ZIP, both phones, government id, EFT account id and primary card holder flag.

#### Acceptance criteria

1. While account details are shown for review (state 'S') or were rejected by validation (state 'E'), the system shall let the operator edit status, credit and cash limits, current balance, cycle credit and debit, open, expiry and reissue dates, group, SSN, FICO score, date of birth, names, address, state, ZIP, both phones, government id, EFT account id and primary card holder flag. (rules APPA-BR-068)
2. GIVEN Screen state: 'S' WHEN the account update screen processes these inputs THEN The credit limit, address and phone fields accept typing. (APPA-C07-AC-01; APPA-BR-068)
3. GIVEN Screen state: 'E' WHEN the account update screen processes these inputs THEN The same fields stay editable so the operator can correct them. (APPA-C07-AC-02; APPA-BR-068)

### Requirement 2: APPA-REQ-F-041 (formatting)

**Business need (APPA-C07-N-02):** The system shall keep the account number, customer number and country protected from editing while the details are under review or have failed validation.

**As built today:** While account details are shown for review (state 'S') or were rejected by validation (state 'E'), the system shall keep the account number, customer number and country protected from editing.

#### Acceptance criteria

1. While account details are shown for review (state 'S') or were rejected by validation (state 'E'), the system shall keep the account number, customer number and country protected from editing. (rules APPA-BR-069)
2. GIVEN Screen state: 'S'; Field: Country WHEN the account update screen processes these inputs THEN The country field cannot be typed into. (APPA-C07-AC-03; APPA-BR-069)
3. GIVEN Screen state: 'E'; Field: Account number WHEN the account update screen processes these inputs THEN The account number cannot be changed. (APPA-C07-AC-04; APPA-BR-069)
