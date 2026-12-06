# Feature specification: Keep fetched details as the change baseline

**Feature:** APPA-C02 · Account Profile and Payment Administration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (APPA-C02)

As a staff operator, I want the account and customer details as read to be kept and protected against others' changes, so that my update never overwrites a change someone else made in the meantime.

Keeps the account and customer details exactly as they were read when the operator opened them, so that every change is measured against them and a save can tell whether anyone else changed the record in the meantime. It must never overwrite another person's change: if the stored details no longer match what was read, nothing is saved.

**Acceptance scenarios:**

1. **Given** Account credit limit when the account was shown: 5000.00; Account credit limit on file when PF5 confirms the save: 6000.00 (changed by another user), **when** the Account Update Concurrency Check processes these inputs, **then** The save stops without writing; the screen shows 'Record changed by some one else. Please review' and shows the details again (APPA-C02-AC-01)
2. **Given** Customer first name when the account was shown: JOHN; Customer first name on file when PF5 confirms the save: john, **when** the Account Update Concurrency Check processes these inputs, **then** Not treated as a change (names are compared ignoring case); the save goes ahead (APPA-C02-AC-02)
3. **Given** Account and customer values on file when PF5 confirms the save: same as when shown, **when** the Account Update Concurrency Check processes these inputs, **then** No message; the account and customer records are updated (APPA-C02-AC-03)
4. **Given** The operator has requested an account whose account record, card cross-reference and customer record all exist, **when** all three have been read, **then** every read account and customer value is held as the original value for comparison, with the open, expiry, reissue and birth dates each held as separate year, month and day parts matching the stored dates (APPA-C02-AC-04)
5. **Given** The account and customer have been read and held as original values, and the operator then enters no different value in any field, **when** the entries are compared with the held original values, **then** no field is found to differ from the original values (APPA-C02-AC-05)
6. **Given** The account and its customer have been read and are shown on the account update screen, **when** the operator leaves the account update for another function, **then** that function receives the account number, customer number, customer first, middle and last names, account status and card number of the account just read (APPA-C02-AC-06)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C02-N-01**: The system shall keep the account and customer details as they were when retrieved as the baseline for the operator's changes, and refuse to save, showing 'Record changed by some one else. Please review', if any of those details has been changed by someone else since they were retrieved. (restates APPA-REQ-F-006, APPA-REQ-F-008)
- **APPA-C02-N-02**: The system shall carry the selected account's number, customer number, customer first, middle and last names, account status and card number on to whichever function the operator goes to next. (restates APPA-REQ-F-007)

## Requirements

### Functional requirements

- **APPA-REQ-F-006** (design note): The system shall keep the account and customer details as they were when retrieved as the baseline for the operator's changes, and refuse to save, showing 'Record changed by some one else. Please review', if any of those details has been changed by someone else since they were retrieved. *As built today:* When the account, its card cross-reference and its customer have all been read, the system shall keep the read account and customer values, with open, expiry, reissue and birth dates split into year, month and day, as the original values against which entered changes are compared. Rules: APPA-BR-007.
- **APPA-REQ-F-007** (design note): The system shall carry the selected account's number, customer number, customer first, middle and last names, account status and card number on to whichever function the operator goes to next. *As built today:* When the account and customer have been read, the system shall pass on the account number, customer number, customer first, middle and last names, account status and card number to the programs it hands control to. Rules: APPA-BR-008.
- **APPA-REQ-F-008** (error handling): The system shall keep the account and customer details as they were when retrieved as the baseline for the operator's changes, and refuse to save, showing 'Record changed by some one else. Please review', if any of those details has been changed by someone else since they were retrieved. *As built today:* If any stored account or customer value differs from the originally fetched value, then the system shall show 'Record changed by some one else. Please review' and stop the save without writing. Rules: APPA-BR-009.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-007 | Store fetched data as change baseline | design note | WHEN the account, its card cross-reference and its customer have all been read, THE Account Update function SHALL keep the read account and customer values, with open, expiry, reissue and birth dates split into year, month and day, as the original values against which entered changes are compared. | medium | app/cbl/COACTUPC.cbl:3801-3884, app/cbl/COACTUPC.cbl:3614-3643 |
| APPA-BR-008 | Store fetched data as change baseline | design note | WHEN the account and customer have been read, THE Account Update function SHALL pass on the account number, customer number, customer first, middle and last names, account status and card number to the programs it hands control to. | medium | app/cbl/COACTUPC.cbl:3801-3884, app/cbl/COACTUPC.cbl:3614-3643 |
| APPA-BR-009 | Stop save when concurrent change detected | error handling | IF any stored account or customer value differs from the originally fetched value, THEN THE Account Update Concurrency Check SHALL set 'Record changed by some one else. Please review' and stop the save without writing | medium | app/cbl/COACTUPC.cbl:3947-3948,3950-3952,4109,4115,4117,4119,4121,4123,4125,4127-4129,4131-4133,4135-4137,4139-4145,4152-4179,4181-4191, app/cbl/COACTUPC.cbl:4109-4195 |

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
