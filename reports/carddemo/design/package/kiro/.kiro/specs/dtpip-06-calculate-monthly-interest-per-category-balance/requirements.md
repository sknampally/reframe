# Requirements: Calculate monthly interest per category balance (DTPIP-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds DTPIP-C09 Reload disclosure group and category balance masters**, which only move or prepare data for this capability: their business needs are built here.

Transaction Processing · Daily Transaction Processing and Interest Posting · runs as scheduled job · risk high

## Introduction

Once a month, interest is calculated on every category balance at the rate disclosed for the account's group, transaction type and category. When the group has no rate, the 'DEFAULT' group's rate is used, and each charge is recorded as a system interest transaction against the account's card. Customers must never be charged at a rate other than the disclosed one: interest is balance times rate divided by 1200, a zero rate means no charge, and the run stops if no rate can be found at all.

**User story:** As a finance controller, I want monthly interest calculated for each category balance using the disclosure group rate and written as a system interest transaction, so that customers are charged interest at the disclosed rates.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **DTPIP-C06-N-01**: The system shall give each interest transaction an ID that begins with the run's processing date ('2022071800'). (restates DTPIP-REQ-F-027)
- **DTPIP-C06-N-02**: The system shall take the interest rate for each category balance from the disclosure group for the account's group, transaction type and category, using the current category balances, and add the interest to the account. (restates DTPIP-REQ-F-028, DTPIP-REQ-F-029)
- **DTPIP-C06-N-03**: The system shall use the 'DEFAULT' group's rate for the same type and category when the account's group has none, reporting 'DISCLOSURE GROUP RECORD MISSING' and 'TRY WITH DEFAULT GROUP CODE', and stop the run (abend code 999) when the default rate is missing too. (restates DTPIP-REQ-F-030, DTPIP-REQ-F-031)
- **DTPIP-C06-N-04**: The system shall charge monthly interest on each category balance with a non-zero rate as balance times rate divided by 1200, add it to the account's total interest, and charge nothing when the rate is 0. (restates DTPIP-REQ-F-032, DTPIP-REQ-F-033)
- **DTPIP-C06-N-05**: The system shall record each interest charge as a transaction of type '01', category '05', source 'System', description 'Int. for a/c ' plus the account id, for the interest amount, against the account's card, and stop the run if it cannot be recorded. (restates DTPIP-REQ-F-034, DTPIP-REQ-F-035)
- **DTPIP-C06-N-06**: The system shall charge no fee during the interest run. (restates DTPIP-REQ-F-036)
- **DTPIP-C06-N-07**: The system shall keep each run's interest transactions as a set for that run, kept when the run completes and discarded when it fails. (restates DTPIP-REQ-F-037)

## Requirements

### Requirement 1: DTPIP-REQ-F-027 (business rule)

**Business need (DTPIP-C06-N-01):** The system shall give each interest transaction an ID that begins with the run's processing date ('2022071800').

**As built today:** The system shall run the interest calculation with the processing date '2022071800', which becomes the leading part of every interest transaction ID it creates.

#### Acceptance criteria

1. The system shall run the interest calculation with the processing date '2022071800', which becomes the leading part of every interest transaction ID it creates. (rules DTPIP-BR-033)
2. GIVEN Processing date: '2022071800'; Interest transaction: first one of the run WHEN the Interest Calculation job processes these inputs THEN The transaction ID is 2022071800 followed by 000001 (DTPIP-C06-AC-01; DTPIP-BR-033)

### Requirement 2: DTPIP-REQ-F-028 (design note)

**Business need (DTPIP-C06-N-02):** The system shall take the interest rate for each category balance from the disclosure group for the account's group, transaction type and category, using the current category balances, and add the interest to the account.

**As built today:** The system shall read the transaction category balances, the card cross-reference (with its account-number access path) and the disclosure groups, and update the account master, all under shared access.

#### Acceptance criteria

1. The system shall read the transaction category balances, the card cross-reference (with its account-number access path) and the disclosure groups, and update the account master, all under shared access. (rules DTPIP-BR-034)
2. GIVEN Account master: AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS WHEN the Interest Calculation job processes these inputs THEN The program opens it for update and rewrites account records (DTPIP-C06-AC-02; DTPIP-BR-034)

### Requirement 3: DTPIP-REQ-F-029 (business rule)

**Business need (DTPIP-C06-N-02):** The system shall take the interest rate for each category balance from the disclosure group for the account's group, transaction type and category, using the current category balances, and add the interest to the account.

**As built today:** The system shall look up each category balance's interest rate in the disclosure group file by the account's group, the transaction type and the transaction category.

#### Acceptance criteria

1. The system shall look up each category balance's interest rate in the disclosure group file by the account's group, the transaction type and the transaction category. (rules DTPIP-BR-035)
2. GIVEN Account group: GOLD; Transaction type / category: 01 / 0001 WHEN the Interest Posting Batch processes these inputs THEN The rate is taken from the disclosure group record for GOLD, 01, 0001. (DTPIP-C06-AC-03; DTPIP-BR-035)

### Requirement 4: DTPIP-REQ-F-030 (business rule)

**Business need (DTPIP-C06-N-03):** The system shall use the 'DEFAULT' group's rate for the same type and category when the account's group has none, reporting 'DISCLOSURE GROUP RECORD MISSING' and 'TRY WITH DEFAULT GROUP CODE', and stop the run (abend code 999) when the default rate is missing too.

**As built today:** When no disclosure group record exists for the account's group, type and category, the system shall display 'DISCLOSURE GROUP RECORD MISSING' and 'TRY WITH DEFAULT GROUP CODE' and use the rate of the 'DEFAULT' group for the same type and category.

#### Acceptance criteria

1. When no disclosure group record exists for the account's group, type and category, the system shall display 'DISCLOSURE GROUP RECORD MISSING' and 'TRY WITH DEFAULT GROUP CODE' and use the rate of the 'DEFAULT' group for the same type and category. (rules DTPIP-BR-036, DTPIP-BR-037)
2. GIVEN Account group: PLATINUM (no record for type 01, category 0001) WHEN the Interest Posting Batch processes these inputs THEN The rate of group 'DEFAULT', type 01, category 0001 is used. (DTPIP-C06-AC-04; DTPIP-BR-036)
3. GIVEN Account group: GOLD01; Transaction type / category: 01 / 0001; Disclosure record GOLD01/01/0001: not on file; Disclosure record DEFAULT/01/0001: rate 15.00 WHEN the Interest Rate Lookup processes these inputs THEN The rate 15.00 from the 'DEFAULT' group is used (DTPIP-C06-AC-06; DTPIP-BR-037)

### Requirement 5: DTPIP-REQ-F-031 (business rule)

**Business need (DTPIP-C06-N-03):** The system shall use the 'DEFAULT' group's rate for the same type and category when the account's group has none, reporting 'DISCLOSURE GROUP RECORD MISSING' and 'TRY WITH DEFAULT GROUP CODE', and stop the run (abend code 999) when the default rate is missing too.

**As built today:** If the 'DEFAULT' group record for the same type and category is also missing, then the system shall abend the job with code 999.

#### Acceptance criteria

1. If the 'DEFAULT' group record for the same type and category is also missing, then the system shall abend the job with code 999. (rules DTPIP-BR-036, DTPIP-BR-037)
2. GIVEN Account group: PLATINUM (no record); 'DEFAULT' record for that type and category: missing WHEN the Interest Posting Batch processes these inputs THEN 'ERROR READING DEFAULT DISCLOSURE GROUP' is displayed and the job abends with code 999. (DTPIP-C06-AC-05; DTPIP-BR-036)
3. GIVEN Disclosure record GOLD01/01/0001: not on file; Disclosure record DEFAULT/01/0001: not on file WHEN the Interest Rate Lookup processes these inputs THEN 'ERROR READING DEFAULT DISCLOSURE GROUP' is displayed and the job abends (DTPIP-C06-AC-07; DTPIP-BR-037)

### Requirement 6: DTPIP-REQ-F-032 (business rule)

**Business need (DTPIP-C06-N-04):** The system shall charge monthly interest on each category balance with a non-zero rate as balance times rate divided by 1200, add it to the account's total interest, and charge nothing when the rate is 0.

**As built today:** When a category balance has a non-zero interest rate, the system shall compute monthly interest as balance times rate divided by 1200 and add it to the account's total interest.

#### Acceptance criteria

1. When a category balance has a non-zero interest rate, the system shall compute monthly interest as balance times rate divided by 1200 and add it to the account's total interest. (rules DTPIP-BR-038)
2. GIVEN Category balance (TRAN-CAT-BAL): 1200.00; Interest rate (DIS-INT-RATE): 18.00 WHEN the Interest Calculation processes these inputs THEN Monthly interest is 18.00 (1200.00 × 18.00 / 1200), added to the account's total interest and written as an interest transaction (DTPIP-C06-AC-08; DTPIP-BR-038)
3. GIVEN Category balance (TRAN-CAT-BAL): 500.00; Interest rate (DIS-INT-RATE): 0 WHEN the Interest Calculation processes these inputs THEN No interest is computed and no interest transaction is written (DTPIP-C06-AC-09; DTPIP-BR-038)
4. GIVEN Account: 00000000011; Category 1 balance / rate: 1200.00 / 12.00; Category 2 balance / rate: 600.00 / 24.00 WHEN the Interest Calculation processes these inputs THEN Interest is 12.00 and 12.00, and the account's total interest is 24.00 (DTPIP-C06-AC-10; DTPIP-BR-038)

### Requirement 7: DTPIP-REQ-F-033 (business rule)

**Business need (DTPIP-C06-N-04):** The system shall charge monthly interest on each category balance with a non-zero rate as balance times rate divided by 1200, add it to the account's total interest, and charge nothing when the rate is 0.

**As built today:** When the interest rate found for a category balance is 0, the system shall compute no interest for it, write no interest transaction, and leave the account's accumulated interest unchanged.

#### Acceptance criteria

1. When the interest rate found for a category balance is 0, the system shall compute no interest for it, write no interest transaction, and leave the account's accumulated interest unchanged. (rules DTPIP-BR-039)
2. GIVEN Category balance: $500.00; Interest rate: 0.00 WHEN the Interest Posting Batch processes these inputs THEN No interest transaction is written and the account's interest total does not change. (DTPIP-C06-AC-11; DTPIP-BR-039)
3. GIVEN Category balance: $500.00; Interest rate: 18.00 WHEN the Interest Posting Batch processes these inputs THEN Interest is computed and an interest transaction is written. (DTPIP-C06-AC-12; DTPIP-BR-039)

### Requirement 8: DTPIP-REQ-F-034 (business rule)

**Business need (DTPIP-C06-N-05):** The system shall record each interest charge as a transaction of type '01', category '05', source 'System', description 'Int. for a/c ' plus the account id, for the interest amount, against the account's card, and stop the run if it cannot be recorded.

**As built today:** When monthly interest is computed for a category balance, the system shall write a transaction with type '01', category '05', source 'System', description 'Int. for a/c ' plus the account id, amount equal to the monthly interest, and the cross-referenced card number.

#### Acceptance criteria

1. When monthly interest is computed for a category balance, the system shall write a transaction with type '01', category '05', source 'System', description 'Int. for a/c ' plus the account id, amount equal to the monthly interest, and the cross-referenced card number. (rules DTPIP-BR-040, DTPIP-BR-038)
2. GIVEN Category balance (TRAN-CAT-BAL): 1200.00; Interest rate (DIS-INT-RATE): 18.00 WHEN the Interest Calculation processes these inputs THEN Monthly interest is 18.00 (1200.00 × 18.00 / 1200), added to the account's total interest and written as an interest transaction (DTPIP-C06-AC-08; DTPIP-BR-038)

### Requirement 9: DTPIP-REQ-F-035 (side effect)

**Business need (DTPIP-C06-N-05):** The system shall record each interest charge as a transaction of type '01', category '05', source 'System', description 'Int. for a/c ' plus the account id, for the interest amount, against the account's card, and stop the run if it cannot be recorded.

**As built today:** If writing the interest transaction fails, then the system shall abend the job.

#### Acceptance criteria

1. If writing the interest transaction fails, then the system shall abend the job. (rules DTPIP-BR-040)
2. GIVEN Monthly interest: 5.25; Transaction file write status: not '00' WHEN the Interest Transaction Generation processes these inputs THEN 'ERROR WRITING TRANSACTION RECORD' is displayed and the job abends (DTPIP-C06-AC-13; DTPIP-BR-040)

### Requirement 10: DTPIP-REQ-F-036 (historical artifact)

**Business need (DTPIP-C06-N-06):** The system shall charge no fee during the interest run.

**As built today:** When interest is computed for a category balance with a non-zero rate, the system shall charge and write no fee.

#### Acceptance criteria

1. When interest is computed for a category balance with a non-zero rate, the system shall charge and write no fee. (rules DTPIP-BR-041)
2. GIVEN Category balance: $1,000.00; Interest rate: 18.00 WHEN the Interest Posting Batch processes these inputs THEN An interest transaction is written; no fee transaction is written and no fee is added to the account. (DTPIP-C06-AC-14; DTPIP-BR-041)

### Requirement 11: DTPIP-REQ-F-037 (side effect)

**Business need (DTPIP-C06-N-07):** The system shall keep each run's interest transactions as a set for that run, kept when the run completes and discarded when it fails.

**As built today:** The system shall write the interest transactions to a new generation of the system transaction file as fixed-length 350-character records, keeping it on normal completion and deleting it if the step fails.

#### Acceptance criteria

1. The system shall write the interest transactions to a new generation of the system transaction file as fixed-length 350-character records, keeping it on normal completion and deleting it if the step fails. (rules DTPIP-BR-042)
2. GIVEN Step outcome: completes normally WHEN the Interest Calculation job processes these inputs THEN A new SYSTRAN generation is cataloged holding the interest transactions (DTPIP-C06-AC-15; DTPIP-BR-042)
3. GIVEN Step outcome: abends WHEN the Interest Calculation job processes these inputs THEN The new SYSTRAN generation is deleted (DTPIP-C06-AC-16; DTPIP-BR-042)
