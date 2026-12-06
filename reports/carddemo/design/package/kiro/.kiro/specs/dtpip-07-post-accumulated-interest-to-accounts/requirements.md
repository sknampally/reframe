# Requirements: Post accumulated interest to accounts (DTPIP-C07)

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
