# Feature specification: Post accumulated interest to accounts

**Feature:** DTPIP-C07 · Daily Transaction Processing and Interest Posting · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (DTPIP-C07)

As a finance controller, I want each account's accumulated interest added to its balance and its cycle totals reset, so that interest is charged and a new cycle starts.

After interest has been worked out for all of an account's category balances, the total is added to the account's current balance and its current-cycle credit and debit are set back to 0, starting a new cycle. Interest must be posted to the right account exactly once, and the run stops if an account or its card cannot be found or the account cannot be saved. As the legacy run does today, the last account in the run does not get its interest posted.

**Acceptance scenarios:**

1. **Given** First record of the run: category balance of account 00000000001, **when** the Interest Posting Batch processes these inputs, **then** No account is rewritten; account 00000000001 and its card cross-reference are read and its interest total starts at 0. (DTPIP-C07-AC-01)
2. **Given** Previous account: 00000000001; Current balance: $2,000.00; Cycle credit / cycle debit: $150.00 / $900.00; Interest on its two categories: $20.82 and $5.00; Next record read: category balance of account 00000000002, **when** the Interest Posting Batch processes these inputs, **then** Account 00000000001 is rewritten with current balance $2,025.82 and cycle credit and debit both 0. (DTPIP-C07-AC-02)
3. **Given** Previous account: 00000000003; Interest rate of all its categories: 0; Cycle credit / cycle debit: $40.00 / $75.00, **when** the Interest Posting Batch processes these inputs, **then** The balance is unchanged, but cycle credit and debit are still set to 0 and the account is rewritten. (DTPIP-C07-AC-03)
4. **Given** Account rewrite file status: not '00', **when** the Interest Posting Batch processes these inputs, **then** 'ERROR RE-WRITING ACCOUNT FILE' is displayed and the job abends with code 999. (DTPIP-C07-AC-04)
5. **Given** Last account in the category balance file: 00000000050; Its computed interest: $12.40, **when** the Interest Posting Batch processes these inputs, **then** The $12.40 interest transaction is written, but account 00000000050's current balance and cycle totals are left unchanged. (DTPIP-C07-AC-05)
6. **Given** a category balance for account 00000000011 and no account 00000000011 on the account master, **when** the interest batch reaches that account, **then** 'ACCOUNT NOT FOUND: ' with 00000000011 is displayed, then 'ERROR READING ACCOUNT FILE' with the file status, and the job abends with code 999 (DTPIP-C07-AC-06)
7. **Given** a category balance for account 00000000011, which is on the account master, and no card cross-reference for account 00000000011, **when** the interest batch reaches that account, **then** 'ACCOUNT NOT FOUND: ' with 00000000011 is displayed, then 'ERROR READING XREF FILE' with the file status, and the job abends with code 999 (DTPIP-C07-AC-07)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **DTPIP-C07-N-01**: The system shall total the interest of each account across its category balances, starting from 0 for each account. (restates DTPIP-REQ-F-038)
- **DTPIP-C07-N-02**: The system shall add each account's total interest to its current balance and reset its current-cycle credit and debit to 0 once all of its category balances have been handled. (restates DTPIP-REQ-F-039)
- **DTPIP-C07-N-03**: The system shall stop the interest run (abend code 999) when a category balance's account or its card cannot be found, showing 'ACCOUNT NOT FOUND: ' with the account number and then 'ERROR READING ACCOUNT FILE' or 'ERROR READING XREF FILE' with the cause. (restates DTPIP-REQ-F-040, DTPIP-REQ-F-041)
- **DTPIP-C07-N-04**: The system shall stop the interest run with 'ERROR RE-WRITING ACCOUNT FILE' and the cause (abend code 999) if an account cannot be saved. (restates DTPIP-REQ-F-042)
- **DTPIP-C07-N-05**: The system shall handle every category balance in the run and, as the legacy run does, not post the last account's accumulated interest to its balance. (restates DTPIP-REQ-F-043)

## Requirements

### Functional requirements

- **DTPIP-REQ-F-038** (design note): The system shall total the interest of each account across its category balances, starting from 0 for each account. *As built today:* When the interest batch reaches a new account, the system shall start that account's accumulated interest at 0 and read the account record and its card cross-reference. Rules: DTPIP-BR-043.
- **DTPIP-REQ-F-039** (business rule): The system shall add each account's total interest to its current balance and reset its current-cycle credit and debit to 0 once all of its category balances have been handled. *As built today:* When the interest batch reads a category balance for a different account than the one before it, and it is not the first account of the run, the system shall add the previous account's accumulated interest to its current balance, set its current-cycle credit and debit to 0, and rewrite the account record. Rules: DTPIP-BR-044, DTPIP-BR-043.
- **DTPIP-REQ-F-040** (error handling): The system shall stop the interest run (abend code 999) when a category balance's account or its card cannot be found, showing 'ACCOUNT NOT FOUND: ' with the account number and then 'ERROR READING ACCOUNT FILE' or 'ERROR READING XREF FILE' with the cause. *As built today:* If the account record for a category balance's account is not on the account master file, then the system shall display 'ACCOUNT NOT FOUND: ' with the account number, then 'ERROR READING ACCOUNT FILE' with the file status, and abend the job with code 999. Rules: DTPIP-BR-045.
- **DTPIP-REQ-F-041** (error handling): The system shall stop the interest run (abend code 999) when a category balance's account or its card cannot be found, showing 'ACCOUNT NOT FOUND: ' with the account number and then 'ERROR READING ACCOUNT FILE' or 'ERROR READING XREF FILE' with the cause. *As built today:* If no card cross-reference exists for a category balance's account, then the system shall display 'ACCOUNT NOT FOUND: ' with the account number, then 'ERROR READING XREF FILE' with the file status, and abend the job with code 999. Rules: DTPIP-BR-046.
- **DTPIP-REQ-F-042** (error handling): The system shall stop the interest run with 'ERROR RE-WRITING ACCOUNT FILE' and the cause (abend code 999) if an account cannot be saved. *As built today:* If rewriting an account record fails, then the system shall display 'ERROR RE-WRITING ACCOUNT FILE' with the file status and abend the job with code 999. Rules: DTPIP-BR-047.
- **DTPIP-REQ-F-043** (business rule): The system shall handle every category balance in the run and, as the legacy run does, not post the last account's accumulated interest to its balance. *As built today:* The system shall read category balance records one at a time until the end of the file and then close its files and stop, without posting the accumulated interest of the last account in the file to that account's balance. Rules: DTPIP-BR-048.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| DTPIP-BR-043 | Handle account change between balances | design note | WHEN the interest batch reaches a new account, THE Interest Posting Batch SHALL start that account's accumulated interest at 0 and read the account record and its card cross-reference; for the very first account of the run it SHALL post nothing beforehand (first-time indicator WS-FIRST-TIME 'Y', then set to 'N'). | high | app/cbl/CBACT04C.cbl:137, app/cbl/CBACT04C.cbl:188-222, app/cbl/CBACT04C.cbl:350-370, app/cbl/CBACT04C.cbl:628-632 |
| DTPIP-BR-044 | Handle account change between balances | business rule | WHEN the interest batch reads a category balance for a different account than the one before it, and it is not the first account of the run, THE Interest Posting Batch SHALL add the previous account's accumulated interest to its current balance, set its current-cycle credit and debit to 0, and rewrite the account record. | high | app/cbl/CBACT04C.cbl:137, app/cbl/CBACT04C.cbl:188-222, app/cbl/CBACT04C.cbl:350-370, app/cbl/CBACT04C.cbl:628-632 |
| DTPIP-BR-045 | Account and card cross-reference must exist for interest posting | error handling | WHEN the account record for a category balance's account is not on the account master file, THE Interest Posting Batch SHALL display 'ACCOUNT NOT FOUND: ' with the account number, then 'ERROR READING ACCOUNT FILE' with the file status, and abend the job with code 999. | medium | app/cbl/CBACT04C.cbl:201-205, app/cbl/CBACT04C.cbl:372-413, app/cbl/CBACT04C.cbl:628-632 |
| DTPIP-BR-046 | Account and card cross-reference must exist for interest posting | error handling | WHEN no card cross-reference exists for a category balance's account, THE Interest Posting Batch SHALL display 'ACCOUNT NOT FOUND: ' with the account number, then 'ERROR READING XREF FILE' with the file status, and abend the job with code 999. | medium | app/cbl/CBACT04C.cbl:201-205, app/cbl/CBACT04C.cbl:372-413, app/cbl/CBACT04C.cbl:628-632 |
| DTPIP-BR-047 | Post accumulated interest to account | error handling | WHEN rewriting an account record fails, THE Interest Posting Batch SHALL display 'ERROR RE-WRITING ACCOUNT FILE' with the file status and abend the job with code 999. | high | app/cbl/CBACT04C.cbl:137, app/cbl/CBACT04C.cbl:188-222, app/cbl/CBACT04C.cbl:350-370, app/cbl/CBACT04C.cbl:628-632 |
| DTPIP-BR-048 | Drive interest posting over category balances | business rule | THE Interest Posting Batch SHALL read category balance records one at a time until the end of the file and then close its files and stop, without posting the accumulated interest of the last account in the file to that account's balance. | high | app/cbl/CBACT04C.cbl:137, app/cbl/CBACT04C.cbl:188-222, app/cbl/CBACT04C.cbl:350-370, app/cbl/CBACT04C.cbl:628-632 |

### Key entities

- CVACT01Y (file record)
- CVACT03Y (file record)
- CVTRA01Y (file record)
- CVTRA02Y (file record)
- CVTRA05Y (file record)

### Needs clarification

- SME-014: The interest run uses a fixed processing date of '2022071800'. Should the new run take the processing date from the business calendar or the scheduler instead? (Batch operations team) On DTPIP-BR-044, DTPIP-BR-047, DTPIP-BR-048.
- SME-015: The interest calculation divides the annual rate by 1,200, which gives monthly interest, but the job sits in the daily batch. How often should interest be posted? (Business finance team) On DTPIP-BR-044, DTPIP-BR-047, DTPIP-BR-048.
- SME-016: Interest transaction IDs are the run date followed by an increasing number. What are the required type and length of the transaction ID, how many digits is the number, and what value does it start from? (Data architecture team) On DTPIP-BR-044, DTPIP-BR-047, DTPIP-BR-048.
- SME-017: The interest run assumes category balances arrive grouped by account. Must the input always be sorted by account ID? (Data architecture team) On DTPIP-BR-044, DTPIP-BR-047, DTPIP-BR-048.
- SME-018: If the interest run stops abnormally partway, account updates already made are not undone. Should the new run post interest to accounts and write interest transactions as one all-or-nothing step, or be restartable without posting interest twice? (Batch operations team) On DTPIP-BR-044, DTPIP-BR-047, DTPIP-BR-048.
- SME-019: The interest run reads the card cross-reference both by its main key and by its alternate key. Which business lookup needs the alternate key? (Application development team) On DTPIP-BR-044, DTPIP-BR-047, DTPIP-BR-048.
- SME-020: What should the interest run do if it cannot read an account or its card cross-reference, or if looking up the account group's interest rate fails for a reason other than 'not found'? (Application development team) On DTPIP-BR-044, DTPIP-BR-047, DTPIP-BR-048.
- DEF-055: Is this intended? The last account in the category balance file never has its interest added to its balance or its cycle totals reset. The final-update branch (PERFORM 1050-UPDATE-ACCOUNT in the ELSE at line 220) is unreachable because the loop exits as soon as end-of-file is set, but that account's interest transactions are still written. (Subject-matter expert) On DTPIP-BR-044, DTPIP-BR-047, DTPIP-BR-048.

### Decision table gaps

None.
