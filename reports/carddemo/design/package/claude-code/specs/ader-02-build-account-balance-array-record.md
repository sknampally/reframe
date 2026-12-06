# Build account balance array record (ADER-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of ADER-C01 Extract account master into account extract file.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

Account Administration · Account Data Extraction and Reporting · runs as scheduled job · risk high

## Introduction

Builds, for each extracted account, a balance record in array form for downstream processes that consume balances that way. It is part of the account extract run. It must carry the account's identifier and current balance exactly, and the fixed debit and balance values exactly as specified.

**User story:** As an operations analyst, I want an array-structured balance record for each account, so that downstream processes can consume account balances in array form.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ADER-C02-N-01**: The system shall give downstream processes, for each account, an array-form balance record that carries the account identifier and current balance, with fixed debits of 1005.00 and 1525.00 and a fixed balance of -1025.00 with a fixed debit of -2500.00. (restates ADER-REQ-F-011)

## Requirements

### Requirement 1: ADER-REQ-F-011 (design note)

**Business need (ADER-C02-N-01):** The system shall give downstream processes, for each account, an array-form balance record that carries the account identifier and current balance, with fixed debits of 1005.00 and 1525.00 and a fixed balance of -1025.00 with a fixed debit of -2500.00.

**As built today:** When an account has been successfully read, the system shall copy the account identifier and current balance into slots 1 and 2, and set fixed debits 1005.00 (slot 1) and 1525.00 (slot 2), plus a fixed balance of -1025.00 and a fixed debit of -2500.00 in slot 3.

#### Acceptance criteria

1. When an account has been successfully read, the system shall copy the account identifier and current balance into slots 1 and 2, and set fixed debits 1005.00 (slot 1) and 1525.00 (slot 2), plus a fixed balance of -1025.00 and a fixed debit of -2500.00 in slot 3. (rules ADER-BR-011)
2. GIVEN ACCT-ID: 00000000001; ACCT-CURR-BAL: 2500.00 WHEN the Account Balance Array Builder processes these inputs THEN Array record: account 00000000001; slot 1 balance 2500.00, debit 1005.00; slot 2 balance 2500.00, debit 1525.00; slot 3 balance -1025.00, debit -2500.00 (ADER-C02-AC-01; ADER-BR-011)
3. GIVEN ACCT-ID: 00000000002; ACCT-CURR-BAL: 0.00 WHEN the Account Balance Array Builder processes these inputs THEN Slots 1 and 2 balance 0.00 with debits 1005.00 and 1525.00; slot 3 still -1025.00 and -2500.00, whatever the account holds (ADER-C02-AC-02; ADER-BR-011)

## Screens and components

No screens: it runs as scheduled job.

## Data models

#### CVACT01Y

File record of CBACT01C. Source: `app/cpy/CVACT01Y.cpy`.

Record `ACCOUNT-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| ACCT-ACTIVE-STATUS |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| ACCT-CURR-BAL |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CASH-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-OPEN-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-EXPIRAION-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-REISSUE-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-CURR-CYC-CREDIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CURR-CYC-DEBIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-ADDR-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-GROUP-ID |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| FILLER |  | X(178) | text, 178 characters | string | VARCHAR(178) |  |

- CODATECN (working storage of CBACT01C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ADER-BR-011 | Build account balance array record | design note | WHEN an account has been successfully read, THE Account Balance Array Builder SHALL copy the account identifier and current balance into slots 1 and 2, and set fixed debits 1005.00 (slot 1) and 1525.00 (slot 2), plus a fixed balance of -1025.00 and a fixed debit of -2500.00 in slot 3 | medium | app/cbl/CBACT01C.cbl:253-260, app/cbl/CBACT01C.cbl:253-261 |

### Worked examples

- ADER-BR-011: ACCT-ID = 00000000001; ACCT-CURR-BAL = 2500.00 → Array record: account 00000000001; slot 1 balance 2500.00, debit 1005.00; slot 2 balance 2500.00, debit 1525.00; slot 3 balance -1025.00, debit -2500.00
- ADER-BR-011: ACCT-ID = 00000000002; ACCT-CURR-BAL = 0.00 → Slots 1 and 2 balance 0.00 with debits 1005.00 and 1525.00; slot 3 still -1025.00 and -2500.00, whatever the account holds

## Decision tables

None.

## Design notes

- ADER-BR-011: Write one array-form record per account in the extract run: slots 1 and 2 hold the account ID and current balance with debits 1005.00 and 1525.00, and slot 3 holds balance -1025.00 and debit -2500.00. These fixed values are agreed behaviour; keep them as named constants.

## Open questions

- SME-008: In the account extract, an account with no current-cycle debit gets a default debit of 2,525.00. Is that a real business default or test data? And when the account does have a cycle debit, should the extract carry that real value unchanged? (Business owner for account data) On ADER-BR-011.
- SME-009: The account array extract file (ARRYFILE) holds fixed cycle debits (1,005.00 and 1,525.00) and, in slot 3, a fixed balance of -1,025.00 and debit of -2,500.00. Does anything downstream use this file for a business purpose, or is it only test or demonstration data? If it is used, what should each of its 5 slots hold, and must these fixed values be kept? (Business owner for account data) On ADER-BR-011.
- SME-010: Which output file of the account extract gets the account record, and which gets the array record? Please confirm the mapping of each record type to the account extract file and the account array file. (Integration team) On ADER-BR-011.
- SME-011: When writing the variable-length account extract records, a write status of '10' (end of data) is treated as not a failure. Should the new system treat this status as a successful write? (Technical lead) On ADER-BR-011.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (2 in all).
