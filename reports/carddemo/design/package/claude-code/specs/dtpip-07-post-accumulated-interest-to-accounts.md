# Post accumulated interest to accounts (DTPIP-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Daily Transaction Processing and Interest Posting · runs as scheduled job · risk high

## Introduction

After interest has been worked out for all of an account's category balances, the total is added to the account's current balance and its current-cycle credit and debit are set back to 0, starting a new cycle. Interest must be posted to the right account exactly once, and the run stops if an account or its card cannot be found or the account cannot be saved. As the legacy run does today, the last account in the run does not get its interest posted.

**User story:** As a finance controller, I want each account's accumulated interest added to its balance and its cycle totals reset, so that interest is charged and a new cycle starts.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **DTPIP-C07-N-01**: The system shall total the interest of each account across its category balances, starting from 0 for each account. (restates DTPIP-REQ-F-038)
- **DTPIP-C07-N-02**: The system shall add each account's total interest to its current balance and reset its current-cycle credit and debit to 0 once all of its category balances have been handled. (restates DTPIP-REQ-F-039)
- **DTPIP-C07-N-03**: The system shall stop the interest run (abend code 999) when a category balance's account or its card cannot be found, showing 'ACCOUNT NOT FOUND: ' with the account number and then 'ERROR READING ACCOUNT FILE' or 'ERROR READING XREF FILE' with the cause. (restates DTPIP-REQ-F-040, DTPIP-REQ-F-041)
- **DTPIP-C07-N-04**: The system shall stop the interest run with 'ERROR RE-WRITING ACCOUNT FILE' and the cause (abend code 999) if an account cannot be saved. (restates DTPIP-REQ-F-042)
- **DTPIP-C07-N-05**: The system shall handle every category balance in the run and, as the legacy run does, not post the last account's accumulated interest to its balance. (restates DTPIP-REQ-F-043)

## Requirements

### Requirement 1: DTPIP-REQ-F-038 (design note)

**Business need (DTPIP-C07-N-01):** The system shall total the interest of each account across its category balances, starting from 0 for each account.

**As built today:** When the interest batch reaches a new account, the system shall start that account's accumulated interest at 0 and read the account record and its card cross-reference.

#### Acceptance criteria

1. When the interest batch reaches a new account, the system shall start that account's accumulated interest at 0 and read the account record and its card cross-reference. (rules DTPIP-BR-043)
2. GIVEN First record of the run: category balance of account 00000000001 WHEN the Interest Posting Batch processes these inputs THEN No account is rewritten; account 00000000001 and its card cross-reference are read and its interest total starts at 0. (DTPIP-C07-AC-01; DTPIP-BR-043)

### Requirement 2: DTPIP-REQ-F-039 (business rule)

**Business need (DTPIP-C07-N-02):** The system shall add each account's total interest to its current balance and reset its current-cycle credit and debit to 0 once all of its category balances have been handled.

**As built today:** When the interest batch reads a category balance for a different account than the one before it, and it is not the first account of the run, the system shall add the previous account's accumulated interest to its current balance, set its current-cycle credit and debit to 0, and rewrite the account record.

#### Acceptance criteria

1. When the interest batch reads a category balance for a different account than the one before it, and it is not the first account of the run, the system shall add the previous account's accumulated interest to its current balance, set its current-cycle credit and debit to 0, and rewrite the account record. (rules DTPIP-BR-044, DTPIP-BR-043)
2. GIVEN Previous account: 00000000001; Current balance: $2,000.00; Cycle credit / cycle debit: $150.00 / $900.00; Interest on its two categories: $20.82 and $5.00; Next record read: category balance of account 00000000002 WHEN the Interest Posting Batch processes these inputs THEN Account 00000000001 is rewritten with current balance $2,025.82 and cycle credit and debit both 0. (DTPIP-C07-AC-02; DTPIP-BR-044)
3. GIVEN Previous account: 00000000003; Interest rate of all its categories: 0; Cycle credit / cycle debit: $40.00 / $75.00 WHEN the Interest Posting Batch processes these inputs THEN The balance is unchanged, but cycle credit and debit are still set to 0 and the account is rewritten. (DTPIP-C07-AC-03; DTPIP-BR-044)

### Requirement 3: DTPIP-REQ-F-040 (error handling)

**Business need (DTPIP-C07-N-03):** The system shall stop the interest run (abend code 999) when a category balance's account or its card cannot be found, showing 'ACCOUNT NOT FOUND: ' with the account number and then 'ERROR READING ACCOUNT FILE' or 'ERROR READING XREF FILE' with the cause.

**As built today:** If the account record for a category balance's account is not on the account master file, then the system shall display 'ACCOUNT NOT FOUND: ' with the account number, then 'ERROR READING ACCOUNT FILE' with the file status, and abend the job with code 999.

#### Acceptance criteria

1. If the account record for a category balance's account is not on the account master file, then the system shall display 'ACCOUNT NOT FOUND: ' with the account number, then 'ERROR READING ACCOUNT FILE' with the file status, and abend the job with code 999. (rules DTPIP-BR-045)
2. GIVEN a category balance for account 00000000011 and no account 00000000011 on the account master WHEN the interest batch reaches that account THEN 'ACCOUNT NOT FOUND: ' with 00000000011 is displayed, then 'ERROR READING ACCOUNT FILE' with the file status, and the job abends with code 999 (DTPIP-C07-AC-06; DTPIP-BR-045)

### Requirement 4: DTPIP-REQ-F-041 (error handling)

**Business need (DTPIP-C07-N-03):** The system shall stop the interest run (abend code 999) when a category balance's account or its card cannot be found, showing 'ACCOUNT NOT FOUND: ' with the account number and then 'ERROR READING ACCOUNT FILE' or 'ERROR READING XREF FILE' with the cause.

**As built today:** If no card cross-reference exists for a category balance's account, then the system shall display 'ACCOUNT NOT FOUND: ' with the account number, then 'ERROR READING XREF FILE' with the file status, and abend the job with code 999.

#### Acceptance criteria

1. If no card cross-reference exists for a category balance's account, then the system shall display 'ACCOUNT NOT FOUND: ' with the account number, then 'ERROR READING XREF FILE' with the file status, and abend the job with code 999. (rules DTPIP-BR-046)
2. GIVEN a category balance for account 00000000011, which is on the account master, and no card cross-reference for account 00000000011 WHEN the interest batch reaches that account THEN 'ACCOUNT NOT FOUND: ' with 00000000011 is displayed, then 'ERROR READING XREF FILE' with the file status, and the job abends with code 999 (DTPIP-C07-AC-07; DTPIP-BR-046)

### Requirement 5: DTPIP-REQ-F-042 (error handling)

**Business need (DTPIP-C07-N-04):** The system shall stop the interest run with 'ERROR RE-WRITING ACCOUNT FILE' and the cause (abend code 999) if an account cannot be saved.

**As built today:** If rewriting an account record fails, then the system shall display 'ERROR RE-WRITING ACCOUNT FILE' with the file status and abend the job with code 999.

#### Acceptance criteria

1. If rewriting an account record fails, then the system shall display 'ERROR RE-WRITING ACCOUNT FILE' with the file status and abend the job with code 999. (rules DTPIP-BR-047)
2. GIVEN Account rewrite file status: not '00' WHEN the Interest Posting Batch processes these inputs THEN 'ERROR RE-WRITING ACCOUNT FILE' is displayed and the job abends with code 999. (DTPIP-C07-AC-04; DTPIP-BR-047)

### Requirement 6: DTPIP-REQ-F-043 (business rule)

**Business need (DTPIP-C07-N-05):** The system shall handle every category balance in the run and, as the legacy run does, not post the last account's accumulated interest to its balance.

**As built today:** The system shall read category balance records one at a time until the end of the file and then close its files and stop, without posting the accumulated interest of the last account in the file to that account's balance.

#### Acceptance criteria

1. The system shall read category balance records one at a time until the end of the file and then close its files and stop, without posting the accumulated interest of the last account in the file to that account's balance. (rules DTPIP-BR-048)
2. GIVEN Last account in the category balance file: 00000000050; Its computed interest: $12.40 WHEN the Interest Posting Batch processes these inputs THEN The $12.40 interest transaction is written, but account 00000000050's current balance and cycle totals are left unchanged. (DTPIP-C07-AC-05; DTPIP-BR-048)

## Screens and components

No screens: it runs as scheduled job.

## Data models

#### CVACT01Y

File record of CBACT04C. Source: `app/cpy/CVACT01Y.cpy`.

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

File record of CBACT04C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVTRA01Y

File record of CBACT04C. Source: `app/cpy/CVTRA01Y.cpy`.

Record `TRAN-CAT-BAL-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-CAT-KEY |  |  | group |  |  |  |
| TRANCAT-ACCT-ID | TRAN-CAT-KEY | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| TRANCAT-TYPE-CD | TRAN-CAT-KEY | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| TRANCAT-CD | TRAN-CAT-KEY | 9(04) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER |  |
| TRAN-CAT-BAL |  | S9(09)V99 | signed decimal, 9 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(11,2) |  |
| FILLER |  | X(22) | text, 22 characters | string | VARCHAR(22) |  |

#### CVTRA02Y

File record of CBACT04C. Source: `app/cpy/CVTRA02Y.cpy`.

Record `DIS-GROUP-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| DIS-GROUP-KEY |  |  | group |  |  |  |
| DIS-ACCT-GROUP-ID | DIS-GROUP-KEY | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| DIS-TRAN-TYPE-CD | DIS-GROUP-KEY | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| DIS-TRAN-CAT-CD | DIS-GROUP-KEY | 9(04) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER |  |
| DIS-INT-RATE |  | S9(04)V99 | signed decimal, 4 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(6,2) |  |
| FILLER |  | X(28) | text, 28 characters | string | VARCHAR(28) |  |

#### CVTRA05Y

File record of CBACT04C. Source: `app/cpy/CVTRA05Y.cpy`.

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


## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| DTPIP-BR-043 | Handle account change between balances | design note | WHEN the interest batch reaches a new account, THE Interest Posting Batch SHALL start that account's accumulated interest at 0 and read the account record and its card cross-reference; for the very first account of the run it SHALL post nothing beforehand (first-time indicator WS-FIRST-TIME 'Y', then set to 'N'). | high | app/cbl/CBACT04C.cbl:137, app/cbl/CBACT04C.cbl:188-222, app/cbl/CBACT04C.cbl:350-370, app/cbl/CBACT04C.cbl:628-632 |
| DTPIP-BR-044 | Handle account change between balances | business rule | WHEN the interest batch reads a category balance for a different account than the one before it, and it is not the first account of the run, THE Interest Posting Batch SHALL add the previous account's accumulated interest to its current balance, set its current-cycle credit and debit to 0, and rewrite the account record. | high | app/cbl/CBACT04C.cbl:137, app/cbl/CBACT04C.cbl:188-222, app/cbl/CBACT04C.cbl:350-370, app/cbl/CBACT04C.cbl:628-632 |
| DTPIP-BR-045 | Account and card cross-reference must exist for interest posting | error handling | WHEN the account record for a category balance's account is not on the account master file, THE Interest Posting Batch SHALL display 'ACCOUNT NOT FOUND: ' with the account number, then 'ERROR READING ACCOUNT FILE' with the file status, and abend the job with code 999. | medium | app/cbl/CBACT04C.cbl:201-205, app/cbl/CBACT04C.cbl:372-413, app/cbl/CBACT04C.cbl:628-632 |
| DTPIP-BR-046 | Account and card cross-reference must exist for interest posting | error handling | WHEN no card cross-reference exists for a category balance's account, THE Interest Posting Batch SHALL display 'ACCOUNT NOT FOUND: ' with the account number, then 'ERROR READING XREF FILE' with the file status, and abend the job with code 999. | medium | app/cbl/CBACT04C.cbl:201-205, app/cbl/CBACT04C.cbl:372-413, app/cbl/CBACT04C.cbl:628-632 |
| DTPIP-BR-047 | Post accumulated interest to account | error handling | WHEN rewriting an account record fails, THE Interest Posting Batch SHALL display 'ERROR RE-WRITING ACCOUNT FILE' with the file status and abend the job with code 999. | high | app/cbl/CBACT04C.cbl:137, app/cbl/CBACT04C.cbl:188-222, app/cbl/CBACT04C.cbl:350-370, app/cbl/CBACT04C.cbl:628-632 |
| DTPIP-BR-048 | Drive interest posting over category balances | business rule | THE Interest Posting Batch SHALL read category balance records one at a time until the end of the file and then close its files and stop, without posting the accumulated interest of the last account in the file to that account's balance. | high | app/cbl/CBACT04C.cbl:137, app/cbl/CBACT04C.cbl:188-222, app/cbl/CBACT04C.cbl:350-370, app/cbl/CBACT04C.cbl:628-632 |

### Worked examples

- DTPIP-BR-043: First record of the run = category balance of account 00000000001 → No account is rewritten; account 00000000001 and its card cross-reference are read and its interest total starts at 0.
- DTPIP-BR-044: Previous account = 00000000001; Current balance = $2,000.00; Cycle credit / cycle debit = $150.00 / $900.00; Interest on its two categories = $20.82 and $5.00; Next record read = category balance of account 00000000002 → Account 00000000001 is rewritten with current balance $2,025.82 and cycle credit and debit both 0.
- DTPIP-BR-044: Previous account = 00000000003; Interest rate of all its categories = 0; Cycle credit / cycle debit = $40.00 / $75.00 → The balance is unchanged, but cycle credit and debit are still set to 0 and the account is rewritten.
- DTPIP-BR-047: Account rewrite file status = not '00' → 'ERROR RE-WRITING ACCOUNT FILE' is displayed and the job abends with code 999.
- DTPIP-BR-048: Last account in the category balance file = 00000000050; Its computed interest = $12.40 → The $12.40 interest transaction is written, but account 00000000050's current balance and cycle totals are left unchanged.

## Decision tables

None.

## Design notes

- DTPIP-BR-043: Process category balances grouped by account (a control break on account id). On each new account, reset its interest total to 0 and look up the account and its card by account id. Post the previous account's total only when there was a previous account.

## Open questions

- SME-014: The interest run uses a fixed processing date of '2022071800'. Should the new run take the processing date from the business calendar or the scheduler instead? (Batch operations team) On DTPIP-BR-044, DTPIP-BR-047, DTPIP-BR-048.
- SME-015: The interest calculation divides the annual rate by 1,200, which gives monthly interest, but the job sits in the daily batch. How often should interest be posted? (Business finance team) On DTPIP-BR-044, DTPIP-BR-047, DTPIP-BR-048.
- SME-016: Interest transaction IDs are the run date followed by an increasing number. What are the required type and length of the transaction ID, how many digits is the number, and what value does it start from? (Data architecture team) On DTPIP-BR-044, DTPIP-BR-047, DTPIP-BR-048.
- SME-017: The interest run assumes category balances arrive grouped by account. Must the input always be sorted by account ID? (Data architecture team) On DTPIP-BR-044, DTPIP-BR-047, DTPIP-BR-048.
- SME-018: If the interest run stops abnormally partway, account updates already made are not undone. Should the new run post interest to accounts and write interest transactions as one all-or-nothing step, or be restartable without posting interest twice? (Batch operations team) On DTPIP-BR-044, DTPIP-BR-047, DTPIP-BR-048.
- SME-019: The interest run reads the card cross-reference both by its main key and by its alternate key. Which business lookup needs the alternate key? (Application development team) On DTPIP-BR-044, DTPIP-BR-047, DTPIP-BR-048.
- SME-020: What should the interest run do if it cannot read an account or its card cross-reference, or if looking up the account group's interest rate fails for a reason other than 'not found'? (Application development team) On DTPIP-BR-044, DTPIP-BR-047, DTPIP-BR-048.
- DEF-055: Is this intended? The last account in the category balance file never has its interest added to its balance or its cycle totals reset. The final-update branch (PERFORM 1050-UPDATE-ACCOUNT in the ELSE at line 220) is unreachable because the loop exits as soon as end-of-file is set, but that account's interest transactions are still written. (Subject-matter expert) On DTPIP-BR-044, DTPIP-BR-047, DTPIP-BR-048.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (7 in all).
