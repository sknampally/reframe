# Maintain transaction category balances during posting (DTPIP-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Daily Transaction Processing and Interest Posting · runs as scheduled job · risk high

## Introduction

Each posted transaction's amount is added to a running balance kept per account, transaction type and transaction category; the balance is created the first time that combination is seen. Monthly interest is calculated from these balances, so they must never miss or double-count a posted amount, and the run stops if a balance cannot be read or saved.

**User story:** As a finance controller, I want each posted transaction's amount accumulated into the balance for its account, transaction type and category, so that interest can later be calculated per category.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **DTPIP-C04-N-01**: The system shall keep, for each account, transaction type and transaction category, a balance that includes the signed amount of every posted transaction of that type and category. (restates DTPIP-REQ-F-017, DTPIP-REQ-F-019)
- **DTPIP-C04-N-02**: The system shall start a new category balance equal to the transaction amount the first time an account posts a transaction of that type and category, logging 'TCATBAL record not found for key : <key>.. Creating.'. (restates DTPIP-REQ-F-018)
- **DTPIP-C04-N-03**: The system shall stop the run (abend code 999) rather than post with an unreliable category balance, showing 'ERROR READING TRANSACTION BALANCE FILE', 'ERROR WRITING TRANSACTION BALANCE FILE' or 'ERROR REWRITING TRANSACTION BALANCE FILE' with the cause when a balance cannot be read, created or updated. (restates DTPIP-REQ-F-020, DTPIP-REQ-F-021, DTPIP-REQ-F-022)

## Requirements

### Requirement 1: DTPIP-REQ-F-017 (business rule)

**Business need (DTPIP-C04-N-01):** The system shall keep, for each account, transaction type and transaction category, a balance that includes the signed amount of every posted transaction of that type and category.

**As built today:** When a transaction passes validation and is posted, the system shall look up the transaction category balance record for the transaction's account (taken from the card cross-reference), transaction type and transaction category.

#### Acceptance criteria

1. When a transaction passes validation and is posted, the system shall look up the transaction category balance record for the transaction's account (taken from the card cross-reference), transaction type and transaction category. (rules DTPIP-BR-023)
2. GIVEN card's account (from cross-reference): 00000000001; transaction type: 01; transaction category: 0001 WHEN the nightly posting batch processes these inputs THEN The batch looks for the category balance record keyed account 00000000001, type '01', category 0001. (DTPIP-C04-AC-01; DTPIP-BR-023)

### Requirement 2: DTPIP-REQ-F-018 (business rule)

**Business need (DTPIP-C04-N-02):** The system shall start a new category balance equal to the transaction amount the first time an account posts a transaction of that type and category, logging 'TCATBAL record not found for key : <key>.. Creating.'.

**As built today:** When no category balance record exists for the transaction's account, type and category, the system shall create a new record whose balance equals the transaction amount and log 'TCATBAL record not found for key : <key>.. Creating.'.

#### Acceptance criteria

1. When no category balance record exists for the transaction's account, type and category, the system shall create a new record whose balance equals the transaction amount and log 'TCATBAL record not found for key : <key>.. Creating.'. (rules DTPIP-BR-024)
2. GIVEN account: 00000000001; transaction type: 02; transaction category: 0005; existing category balance record: none; transaction amount: 40.00 WHEN the nightly posting batch processes these inputs THEN A new category balance record for 00000000001 / '02' / 0005 is written with balance 40.00. (DTPIP-C04-AC-02; DTPIP-BR-024)

### Requirement 3: DTPIP-REQ-F-019 (business rule)

**Business need (DTPIP-C04-N-01):** The system shall keep, for each account, transaction type and transaction category, a balance that includes the signed amount of every posted transaction of that type and category.

**As built today:** When a category balance record already exists for the transaction's account, type and category, the system shall add the transaction amount (positive or negative) to that balance and rewrite the record.

#### Acceptance criteria

1. When a category balance record already exists for the transaction's account, type and category, the system shall add the transaction amount (positive or negative) to that balance and rewrite the record. (rules DTPIP-BR-025)
2. GIVEN account: 00000000001; transaction type: 01; transaction category: 0001; existing category balance: 500.00; transaction amount: 75.25 WHEN the nightly posting batch processes these inputs THEN The record is rewritten with balance 575.25. (DTPIP-C04-AC-03; DTPIP-BR-025)
3. GIVEN existing category balance: 500.00; transaction amount: -20.00 WHEN the nightly posting batch processes these inputs THEN The record is rewritten with balance 480.00. (DTPIP-C04-AC-04; DTPIP-BR-025)

### Requirement 4: DTPIP-REQ-F-020 (error handling)

**Business need (DTPIP-C04-N-03):** The system shall stop the run (abend code 999) rather than post with an unreliable category balance, showing 'ERROR READING TRANSACTION BALANCE FILE', 'ERROR WRITING TRANSACTION BALANCE FILE' or 'ERROR REWRITING TRANSACTION BALANCE FILE' with the cause when a balance cannot be read, created or updated.

**As built today:** If the category balance lookup ends with any file status other than found ('00') or not found ('23'), then the system shall display 'ERROR READING TRANSACTION BALANCE FILE' with the file status and abend the job with code 999.

#### Acceptance criteria

1. If the category balance lookup ends with any file status other than found ('00') or not found ('23'), then the system shall display 'ERROR READING TRANSACTION BALANCE FILE' with the file status and abend the job with code 999. (rules DTPIP-BR-026)
2. GIVEN category balance file status on lookup: '92' WHEN the nightly posting batch processes these inputs THEN 'ERROR READING TRANSACTION BALANCE FILE' is displayed and the job abends with code 999. (DTPIP-C04-AC-05; DTPIP-BR-026)
3. GIVEN category balance file status on lookup: '23' WHEN the nightly posting batch processes these inputs THEN No abend; a new category balance record is created. (DTPIP-C04-AC-06; DTPIP-BR-026)

### Requirement 5: DTPIP-REQ-F-021 (error handling)

**Business need (DTPIP-C04-N-03):** The system shall stop the run (abend code 999) rather than post with an unreliable category balance, showing 'ERROR READING TRANSACTION BALANCE FILE', 'ERROR WRITING TRANSACTION BALANCE FILE' or 'ERROR REWRITING TRANSACTION BALANCE FILE' with the cause when a balance cannot be read, created or updated.

**As built today:** If writing a new category balance record fails, then the system shall display 'ERROR WRITING TRANSACTION BALANCE FILE' with the file status and abend the job with code 999.

#### Acceptance criteria

1. If writing a new category balance record fails, then the system shall display 'ERROR WRITING TRANSACTION BALANCE FILE' with the file status and abend the job with code 999. (rules DTPIP-BR-027)
2. GIVEN existing category balance record: none; file status on write: '22' WHEN the nightly posting batch processes these inputs THEN 'ERROR WRITING TRANSACTION BALANCE FILE' is displayed and the job abends with code 999. (DTPIP-C04-AC-07; DTPIP-BR-027)

### Requirement 6: DTPIP-REQ-F-022 (error handling)

**Business need (DTPIP-C04-N-03):** The system shall stop the run (abend code 999) rather than post with an unreliable category balance, showing 'ERROR READING TRANSACTION BALANCE FILE', 'ERROR WRITING TRANSACTION BALANCE FILE' or 'ERROR REWRITING TRANSACTION BALANCE FILE' with the cause when a balance cannot be read, created or updated.

**As built today:** If rewriting an existing category balance record fails, then the system shall display 'ERROR REWRITING TRANSACTION BALANCE FILE' with the file status and abend the job with code 999.

#### Acceptance criteria

1. If rewriting an existing category balance record fails, then the system shall display 'ERROR REWRITING TRANSACTION BALANCE FILE' with the file status and abend the job with code 999. (rules DTPIP-BR-028)
2. GIVEN a valid transaction whose account, type and category already have a category balance record, and the rewrite of that record fails WHEN the posting run adds the transaction amount to the existing balance and rewrites the record THEN 'ERROR REWRITING TRANSACTION BALANCE FILE' is displayed with the file status and the job abends with code 999 (DTPIP-C04-AC-08; DTPIP-BR-028)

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
| DTPIP-BR-023 | Locate category balance for posting | business rule | WHEN a transaction passes validation and is posted, THE nightly posting batch SHALL look up the transaction category balance record for the transaction's account (taken from the card cross-reference), transaction type and transaction category. | high | app/cbl/CBTRN02C.cbl:424-442, app/cbl/CBTRN02C.cbl:467-501, app/cbl/CBTRN02C.cbl:503-524, app/cbl/CBTRN02C.cbl:526-542 |
| DTPIP-BR-024 | Create or update category balance | business rule | WHEN no category balance record exists for the transaction's account, type and category, THE nightly posting batch SHALL create a new record whose balance equals the transaction amount, and log 'TCATBAL record not found for key : <key>.. Creating.' | high | app/cbl/CBTRN02C.cbl:424-442, app/cbl/CBTRN02C.cbl:467-501, app/cbl/CBTRN02C.cbl:503-524, app/cbl/CBTRN02C.cbl:526-542 |
| DTPIP-BR-025 | Create or update category balance | business rule | WHEN a category balance record already exists for the transaction's account, type and category, THE nightly posting batch SHALL add the transaction amount (positive or negative) to that balance and rewrite the record. | high | app/cbl/CBTRN02C.cbl:424-442, app/cbl/CBTRN02C.cbl:467-501, app/cbl/CBTRN02C.cbl:503-524, app/cbl/CBTRN02C.cbl:526-542 |
| DTPIP-BR-026 | Locate category balance for posting | error handling | WHEN the category balance lookup ends with any file status other than found ('00') or not found ('23'), THE nightly posting batch SHALL display 'ERROR READING TRANSACTION BALANCE FILE' with the file status and abend the job (abend code 999). | high | app/cbl/CBTRN02C.cbl:424-442, app/cbl/CBTRN02C.cbl:467-501, app/cbl/CBTRN02C.cbl:503-524, app/cbl/CBTRN02C.cbl:526-542 |
| DTPIP-BR-027 | Create new category balance record | error handling | WHEN writing a new category balance record fails, THE nightly posting batch SHALL display 'ERROR WRITING TRANSACTION BALANCE FILE' with the file status and abend the job (abend code 999). | high | app/cbl/CBTRN02C.cbl:424-442, app/cbl/CBTRN02C.cbl:467-501, app/cbl/CBTRN02C.cbl:503-524, app/cbl/CBTRN02C.cbl:526-542 |
| DTPIP-BR-028 | Accumulate amount into existing category balance | error handling | WHEN rewriting an existing category balance record fails, THE nightly posting batch SHALL display 'ERROR REWRITING TRANSACTION BALANCE FILE' with the file status and abend the job (abend code 999). | high | app/cbl/CBTRN02C.cbl:424-442, app/cbl/CBTRN02C.cbl:467-501, app/cbl/CBTRN02C.cbl:503-524, app/cbl/CBTRN02C.cbl:526-542 |

### Worked examples

- DTPIP-BR-023: card's account (from cross-reference) = 00000000001; transaction type = 01; transaction category = 0001 → The batch looks for the category balance record keyed account 00000000001, type '01', category 0001.
- DTPIP-BR-024: account = 00000000001; transaction type = 02; transaction category = 0005; existing category balance record = none; transaction amount = 40.00 → A new category balance record for 00000000001 / '02' / 0005 is written with balance 40.00.
- DTPIP-BR-025: account = 00000000001; transaction type = 01; transaction category = 0001; existing category balance = 500.00; transaction amount = 75.25 → The record is rewritten with balance 575.25.
- DTPIP-BR-025: existing category balance = 500.00; transaction amount = -20.00 → The record is rewritten with balance 480.00.
- DTPIP-BR-026: category balance file status on lookup = '92' → 'ERROR READING TRANSACTION BALANCE FILE' is displayed and the job abends with code 999.
- DTPIP-BR-026: category balance file status on lookup = '23' → No abend; a new category balance record is created.
- DTPIP-BR-027: existing category balance record = none; file status on write = '22' → 'ERROR WRITING TRANSACTION BALANCE FILE' is displayed and the job abends with code 999.

## Decision tables

#### Category balance lookup outcome

| Category balance lookup file status | Action | Rule |
|---|---|---|
| Found ('00') | Add transaction amount to existing balance and rewrite the record | DTPIP-BR-025 |
| Not found ('23') | Create new record with balance equal to the transaction amount and log 'Creating.' | DTPIP-BR-024 |
| Any other status | Display 'ERROR READING TRANSACTION BALANCE FILE' and abend with code 999 | DTPIP-BR-026 |


## Design notes

None.

## Open questions

- SME-047: During posting, failure reason 109 is set after the category balance has already been updated. Should the new system undo that balance update, reject the transaction, or both? (Business analyst, card operations) On DTPIP-BR-026, DTPIP-BR-027, DTPIP-BR-028.
- SME-048: Posting updates category balances, accounts and transactions one after another, and a failure stops the run without undoing earlier updates. What must count as one unit of work, and how should a partly posted run be restarted? (Batch operations / architecture) On DTPIP-BR-026, DTPIP-BR-027, DTPIP-BR-028.
- SME-049: The card-expiry check compares the account's expiration date with the first 10 characters of the transaction's timestamp. Is this meant as a calendar-date comparison, and what date format do both values use? (Data architecture) On DTPIP-BR-026, DTPIP-BR-027, DTPIP-BR-028.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (8 in all).
