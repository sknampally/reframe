# Requirements: Keep fetched details as the change baseline (APPA-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk high

## Introduction

Keeps the account and customer details exactly as they were read when the operator opened them, so that every change is measured against them and a save can tell whether anyone else changed the record in the meantime. It must never overwrite another person's change: if the stored details no longer match what was read, nothing is saved.

**User story:** As a staff operator, I want the account and customer details as read to be kept and protected against others' changes, so that my update never overwrites a change someone else made in the meantime.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C02-N-01**: The system shall keep the account and customer details as they were when retrieved as the baseline for the operator's changes, and refuse to save, showing 'Record changed by some one else. Please review', if any of those details has been changed by someone else since they were retrieved. (restates APPA-REQ-F-006, APPA-REQ-F-008)
- **APPA-C02-N-02**: The system shall carry the selected account's number, customer number, customer first, middle and last names, account status and card number on to whichever function the operator goes to next. (restates APPA-REQ-F-007)

## Requirements

### Requirement 1: APPA-REQ-F-006 (design note)

**Business need (APPA-C02-N-01):** The system shall keep the account and customer details as they were when retrieved as the baseline for the operator's changes, and refuse to save, showing 'Record changed by some one else. Please review', if any of those details has been changed by someone else since they were retrieved.

**As built today:** When the account, its card cross-reference and its customer have all been read, the system shall keep the read account and customer values, with open, expiry, reissue and birth dates split into year, month and day, as the original values against which entered changes are compared.

#### Acceptance criteria

1. When the account, its card cross-reference and its customer have all been read, the system shall keep the read account and customer values, with open, expiry, reissue and birth dates split into year, month and day, as the original values against which entered changes are compared. (rules APPA-BR-007)
2. GIVEN The operator has requested an account whose account record, card cross-reference and customer record all exist WHEN all three have been read THEN every read account and customer value is held as the original value for comparison, with the open, expiry, reissue and birth dates each held as separate year, month and day parts matching the stored dates (APPA-C02-AC-04; APPA-BR-007)
3. GIVEN The account and customer have been read and held as original values, and the operator then enters no different value in any field WHEN the entries are compared with the held original values THEN no field is found to differ from the original values (APPA-C02-AC-05; APPA-BR-007)

### Requirement 2: APPA-REQ-F-007 (design note)

**Business need (APPA-C02-N-02):** The system shall carry the selected account's number, customer number, customer first, middle and last names, account status and card number on to whichever function the operator goes to next.

**As built today:** When the account and customer have been read, the system shall pass on the account number, customer number, customer first, middle and last names, account status and card number to the programs it hands control to.

#### Acceptance criteria

1. When the account and customer have been read, the system shall pass on the account number, customer number, customer first, middle and last names, account status and card number to the programs it hands control to. (rules APPA-BR-008)
2. GIVEN The account and its customer have been read and are shown on the account update screen WHEN the operator leaves the account update for another function THEN that function receives the account number, customer number, customer first, middle and last names, account status and card number of the account just read (APPA-C02-AC-06; APPA-BR-008)

### Requirement 3: APPA-REQ-F-008 (error handling)

**Business need (APPA-C02-N-01):** The system shall keep the account and customer details as they were when retrieved as the baseline for the operator's changes, and refuse to save, showing 'Record changed by some one else. Please review', if any of those details has been changed by someone else since they were retrieved.

**As built today:** If any stored account or customer value differs from the originally fetched value, then the system shall show 'Record changed by some one else. Please review' and stop the save without writing.

#### Acceptance criteria

1. If any stored account or customer value differs from the originally fetched value, then the system shall show 'Record changed by some one else. Please review' and stop the save without writing. (rules APPA-BR-009)
2. GIVEN Account credit limit when the account was shown: 5000.00; Account credit limit on file when PF5 confirms the save: 6000.00 (changed by another user) WHEN the Account Update Concurrency Check processes these inputs THEN The save stops without writing; the screen shows 'Record changed by some one else. Please review' and shows the details again (APPA-C02-AC-01; APPA-BR-009)
3. GIVEN Customer first name when the account was shown: JOHN; Customer first name on file when PF5 confirms the save: john WHEN the Account Update Concurrency Check processes these inputs THEN Not treated as a change (names are compared ignoring case); the save goes ahead (APPA-C02-AC-02; APPA-BR-009)
4. GIVEN Account and customer values on file when PF5 confirms the save: same as when shown WHEN the Account Update Concurrency Check processes these inputs THEN No message; the account and customer records are updated (APPA-C02-AC-03; APPA-BR-009)
