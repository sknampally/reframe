# Update account balances for posted transactions (DTPIP-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Daily Transaction Processing and Interest Posting · runs as scheduled job · risk high

## Introduction

Each posted transaction updates its account: the signed amount goes into the current balance, and into the current cycle's credit (zero or positive) or debit (negative). The credit-limit check and the statement rely on these totals, so a posted amount must never be left out of them or put in the wrong cycle total.

**User story:** As a finance controller, I want each posted transaction to update the account's current balance and current-cycle credit or debit, so that the account reflects its activity for the cycle.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **DTPIP-C05-N-01**: The system shall add the signed amount of every posted transaction to its account's current balance. (restates DTPIP-REQ-F-023)
- **DTPIP-C05-N-02**: The system shall add a posted amount of zero or more to the account's current cycle credit and a negative amount to its current cycle debit, so the cycle debit accumulates as a negative number. (restates DTPIP-REQ-F-024)
- **DTPIP-C05-N-03**: The system shall save the updated balances to the same account that was checked when the transaction was validated. (restates DTPIP-REQ-F-025)
- **DTPIP-C05-N-04**: The system shall still record a transaction as posted, and not count it as rejected, if its account cannot be found when its balances are saved (reason 109 'ACCOUNT RECORD NOT FOUND' is noted but not acted on). (restates DTPIP-REQ-F-026)

## Requirements

### Requirement 1: DTPIP-REQ-F-023 (business rule)

**Business need (DTPIP-C05-N-01):** The system shall add the signed amount of every posted transaction to its account's current balance.

**As built today:** When a valid transaction is posted, the system shall add the transaction amount, with its sign, to the account's current balance.

#### Acceptance criteria

1. When a valid transaction is posted, the system shall add the transaction amount, with its sign, to the account's current balance. (rules DTPIP-BR-029)
2. GIVEN Current balance: 1000.00; Amount: 150.00 WHEN the Account Balance Posting processes these inputs THEN Current balance becomes 1150.00. (DTPIP-C05-AC-01; DTPIP-BR-029)
3. GIVEN Current balance: 1150.00; Amount: -200.00 WHEN the Account Balance Posting processes these inputs THEN Current balance becomes 950.00. (DTPIP-C05-AC-02; DTPIP-BR-029)

### Requirement 2: DTPIP-REQ-F-024 (business rule)

**Business need (DTPIP-C05-N-02):** The system shall add a posted amount of zero or more to the account's current cycle credit and a negative amount to its current cycle debit, so the cycle debit accumulates as a negative number.

**As built today:** When the posted amount is zero or positive, the system shall add it to the current cycle credit, and otherwise add it to the current cycle debit, so the cycle debit accumulates as a negative number.

#### Acceptance criteria

1. When the posted amount is zero or positive, the system shall add it to the current cycle credit, and otherwise add it to the current cycle debit, so the cycle debit accumulates as a negative number. (rules DTPIP-BR-030)
2. GIVEN Cycle credit: 300.00; Amount: 150.00 WHEN the Account Balance Posting processes these inputs THEN Cycle credit becomes 450.00; cycle debit unchanged. (DTPIP-C05-AC-03; DTPIP-BR-030)
3. GIVEN Cycle debit: 0.00; Amount: -200.00 WHEN the Account Balance Posting processes these inputs THEN Cycle debit becomes -200.00; cycle credit unchanged. (DTPIP-C05-AC-04; DTPIP-BR-030)

### Requirement 3: DTPIP-REQ-F-025 (design note)

**Business need (DTPIP-C05-N-03):** The system shall save the updated balances to the same account that was checked when the transaction was validated.

**As built today:** The system shall save the updated balances back to the account record read during validation.

#### Acceptance criteria

1. The system shall save the updated balances back to the account record read during validation. (rules DTPIP-BR-031)
2. GIVEN Account: 00000000001; Amount: 150.00 WHEN the Account Balance Posting processes these inputs THEN Account 00000000001 is rewritten with the new current balance and cycle credit. (DTPIP-C05-AC-05; DTPIP-BR-031)

### Requirement 4: DTPIP-REQ-F-026 (historical artifact)

**Business need (DTPIP-C05-N-04):** The system shall still record a transaction as posted, and not count it as rejected, if its account cannot be found when its balances are saved (reason 109 'ACCOUNT RECORD NOT FOUND' is noted but not acted on).

**As built today:** If saving the account finds no account record, then the system shall set failure reason 109 'ACCOUNT RECORD NOT FOUND' and still write the transaction as posted, without rejecting it or counting it as a reject.

#### Acceptance criteria

1. If saving the account finds no account record, then the system shall set failure reason 109 'ACCOUNT RECORD NOT FOUND' and still write the transaction as posted, without rejecting it or counting it as a reject. (rules DTPIP-BR-032)
2. GIVEN Account rewrite result: record not found WHEN the Account Balance Posting processes these inputs THEN Reason 109 'ACCOUNT RECORD NOT FOUND' is set internally; the transaction is still written to the transaction master and no reject record is written. (DTPIP-C05-AC-06; DTPIP-BR-032)

## Screens and components

No screens: it runs as scheduled job.

## Data models

#### CVACT01Y

File record of CBTRN02C. Source: `app/cpy/CVACT01Y.cpy`.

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

#### CVACT03Y

File record of CBTRN02C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVTRA01Y

File record of CBTRN02C. Source: `app/cpy/CVTRA01Y.cpy`.

Record `TRAN-CAT-BAL-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-CAT-KEY |  |  | group |  |  |  |
| TRANCAT-ACCT-ID | TRAN-CAT-KEY | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| TRANCAT-TYPE-CD | TRAN-CAT-KEY | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| TRANCAT-CD | TRAN-CAT-KEY | 9(04) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER |  |
| TRAN-CAT-BAL |  | S9(09)V99 | signed decimal, 9 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(11,2) |  |
| FILLER |  | X(22) | text, 22 characters | string | VARCHAR(22) |  |

#### CVTRA05Y

File record of CBTRN02C. Source: `app/cpy/CVTRA05Y.cpy`.

Record `TRAN-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-ID |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| TRAN-TYPE-CD |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| TRAN-CAT-CD |  | 9(04) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER |  |
| TRAN-SOURCE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| TRAN-DESC |  | X(100) | text, 100 characters | string | VARCHAR(100) |  |
| TRAN-AMT |  | S9(09)V99 | signed decimal, 9 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(11,2) |  |
| TRAN-MERCHANT-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| TRAN-MERCHANT-NAME |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| TRAN-MERCHANT-CITY |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| TRAN-MERCHANT-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| TRAN-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| TRAN-ORIG-TS |  | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| TRAN-PROC-TS |  | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| FILLER |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |

#### CVTRA06Y

File record of CBTRN02C. Source: `app/cpy/CVTRA06Y.cpy`.

Record `DALYTRAN-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| DALYTRAN-ID |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| DALYTRAN-TYPE-CD |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| DALYTRAN-CAT-CD |  | 9(04) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER |  |
| DALYTRAN-SOURCE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| DALYTRAN-DESC |  | X(100) | text, 100 characters | string | VARCHAR(100) |  |
| DALYTRAN-AMT |  | S9(09)V99 | signed decimal, 9 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(11,2) |  |
| DALYTRAN-MERCHANT-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| DALYTRAN-MERCHANT-NAME |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| DALYTRAN-MERCHANT-CITY |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| DALYTRAN-MERCHANT-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| DALYTRAN-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| DALYTRAN-ORIG-TS |  | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| DALYTRAN-PROC-TS |  | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| FILLER |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |


## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| DTPIP-BR-029 | Update account balances for posted transaction | business rule | WHEN a valid transaction is posted, THE Account Balance Posting SHALL add the transaction amount, with its sign, to the account's current balance. | high | app/cbl/CBTRN02C.cbl:545-560, app/cbl/CBTRN02C.cbl:393-400, app/cbl/CBTRN02C.cbl:202-216, app/cbl/CBTRN02C.cbl:440-442 |
| DTPIP-BR-030 | Update account balances for posted transaction | business rule | WHEN the posted amount is zero or positive, THE Account Balance Posting SHALL add it to the current cycle credit; otherwise it SHALL add it to the current cycle debit, so the cycle debit accumulates as a negative number. | high | app/cbl/CBTRN02C.cbl:545-560, app/cbl/CBTRN02C.cbl:393-400, app/cbl/CBTRN02C.cbl:202-216, app/cbl/CBTRN02C.cbl:440-442 |
| DTPIP-BR-031 | Update account balances for posted transaction | design note | THE Account Balance Posting SHALL save the updated balances back to the account record (ACCOUNT-FILE) read during validation. | high | app/cbl/CBTRN02C.cbl:545-560, app/cbl/CBTRN02C.cbl:393-400, app/cbl/CBTRN02C.cbl:202-216, app/cbl/CBTRN02C.cbl:440-442 |
| DTPIP-BR-032 | Update account balances for posted transaction | historical artifact | WHEN saving the account finds no account record, THE Account Balance Posting SHALL set failure reason 109 'ACCOUNT RECORD NOT FOUND', but nothing acts on it: the transaction is still written as posted and is neither rejected nor counted as a reject. | high | app/cbl/CBTRN02C.cbl:545-560, app/cbl/CBTRN02C.cbl:393-400, app/cbl/CBTRN02C.cbl:202-216, app/cbl/CBTRN02C.cbl:440-442 |

### Worked examples

- DTPIP-BR-029: Current balance = 1000.00; Amount = 150.00 → Current balance becomes 1150.00.
- DTPIP-BR-029: Current balance = 1150.00; Amount = -200.00 → Current balance becomes 950.00.
- DTPIP-BR-030: Cycle credit = 300.00; Amount = 150.00 → Cycle credit becomes 450.00; cycle debit unchanged.
- DTPIP-BR-030: Cycle debit = 0.00; Amount = -200.00 → Cycle debit becomes -200.00; cycle credit unchanged.
- DTPIP-BR-031: Account = 00000000001; Amount = 150.00 → Account 00000000001 is rewritten with the new current balance and cycle credit.
- DTPIP-BR-032: Account rewrite result = record not found → Reason 109 'ACCOUNT RECORD NOT FOUND' is set internally; the transaction is still written to the transaction master and no reject record is written.

## Decision tables

None.

## Design notes

- DTPIP-BR-031: Update the account by its account id in the same unit of work as the validation read, so the balances saved are the ones the credit-limit check saw (optimistic locking or a row lock).

## Open questions

- SME-047: During posting, failure reason 109 is set after the category balance has already been updated. Should the new system undo that balance update, reject the transaction, or both? (Business analyst, card operations) On DTPIP-BR-031, DTPIP-BR-032.
- SME-048: Posting updates category balances, accounts and transactions one after another, and a failure stops the run without undoing earlier updates. What must count as one unit of work, and how should a partly posted run be restarted? (Batch operations / architecture) On DTPIP-BR-031, DTPIP-BR-032.
- SME-049: The card-expiry check compares the account's expiration date with the first 10 characters of the transaction's timestamp. Is this meant as a calendar-date comparison, and what date format do both values use? (Data architecture) On DTPIP-BR-031, DTPIP-BR-032.
- DEF-003: Is this intended? A failed account rewrite sets failure reason 109 but nothing checks it after posting: the transaction is still written to the transaction master, its category balance has already been updated, and it is not written to the rejects file or counted as rejected. (Subject-matter expert) On DTPIP-BR-030, DTPIP-BR-031, DTPIP-BR-032.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (6 in all).
