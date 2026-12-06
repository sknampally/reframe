# Feature specification: Edit account and customer details

**Feature:** APPA-C07 · Account Profile and Payment Administration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (APPA-C07)

As an operator, I want to edit the account and customer details shown for review, while key identifiers stay protected, so that I can correct the profile without changing which account and customer it belongs to.

Lets the operator edit an account's and its customer's details once they are shown or after a failed check, while keeping the identifiers that tie the record together locked. It must never let the account number, customer number or country be changed from this screen.

**Acceptance scenarios:**

1. **Given** Screen state: 'S', **when** the account update screen processes these inputs, **then** The credit limit, address and phone fields accept typing. (APPA-C07-AC-01)
2. **Given** Screen state: 'E', **when** the account update screen processes these inputs, **then** The same fields stay editable so the operator can correct them. (APPA-C07-AC-02)
3. **Given** Screen state: 'S'; Field: Country, **when** the account update screen processes these inputs, **then** The country field cannot be typed into. (APPA-C07-AC-03)
4. **Given** Screen state: 'E'; Field: Account number, **when** the account update screen processes these inputs, **then** The account number cannot be changed. (APPA-C07-AC-04)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C07-N-01**: The system shall let the operator edit the account status, credit and cash credit limits, current balance, cycle credit and debit, open, expiry and reissue dates, account group, SSN, FICO score, date of birth, names, address, state, ZIP, both phone numbers, government ID, funds transfer account and primary card holder indicator while the details are under review or have failed validation. (restates APPA-REQ-F-040)
- **APPA-C07-N-02**: The system shall keep the account number, customer number and country protected from editing while the details are under review or have failed validation. (restates APPA-REQ-F-041)

## Requirements

### Functional requirements

- **APPA-REQ-F-040** (formatting): The system shall let the operator edit the account status, credit and cash credit limits, current balance, cycle credit and debit, open, expiry and reissue dates, account group, SSN, FICO score, date of birth, names, address, state, ZIP, both phone numbers, government ID, funds transfer account and primary card holder indicator while the details are under review or have failed validation. *As built today:* While account details are shown for review (state 'S') or were rejected by validation (state 'E'), the system shall let the operator edit status, credit and cash limits, current balance, cycle credit and debit, open, expiry and reissue dates, group, SSN, FICO score, date of birth, names, address, state, ZIP, both phones, government id, EFT account id and primary card holder flag. Rules: APPA-BR-068.
- **APPA-REQ-F-041** (formatting): The system shall keep the account number, customer number and country protected from editing while the details are under review or have failed validation. *As built today:* While account details are shown for review (state 'S') or were rejected by validation (state 'E'), the system shall keep the account number, customer number and country protected from editing. Rules: APPA-BR-069.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-068 | Which fields an operator may edit | formatting | WHEN account details are shown for review (state 'S') or were rejected by validation (state 'E'), THE account update screen SHALL let the operator edit status, credit and cash limits, current balance, cycle credit and debit, open, expiry and reissue dates, group, SSN, FICO score, date of birth, names, address, state, ZIP, both phones, government id, EFT account id and primary card holder flag. | medium | app/cbl/COACTUPC.cbl:2986-3006, app/cbl/COACTUPC.cbl:3500-3561 |
| APPA-BR-069 | Which fields an operator may edit | formatting | WHEN account details are shown for review (state 'S') or were rejected by validation (state 'E'), THE account update screen SHALL keep the account number, customer number and country protected from editing; the country is protected because most edits are USA-specific. | medium | app/cbl/COACTUPC.cbl:2986-3006, app/cbl/COACTUPC.cbl:3500-3561 |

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

None.

### Decision table gaps

None.
