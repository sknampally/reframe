# Feature specification: Calculate monthly interest per category balance

**Feature:** DTPIP-C06 · Daily Transaction Processing and Interest Posting · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds DTPIP-C09 Reload disclosure group and category balance masters**, which only move or prepare data for this capability: their business needs are built here.

## User scenarios and testing

### User story (DTPIP-C06)

As a finance controller, I want monthly interest calculated for each category balance using the disclosure group rate and written as a system interest transaction, so that customers are charged interest at the disclosed rates.

Once a month, interest is calculated on every category balance at the rate disclosed for the account's group, transaction type and category. When the group has no rate, the 'DEFAULT' group's rate is used, and each charge is recorded as a system interest transaction against the account's card. Customers must never be charged at a rate other than the disclosed one: interest is balance times rate divided by 1200, a zero rate means no charge, and the run stops if no rate can be found at all.

**Acceptance scenarios:**

1. **Given** Processing date: '2022071800'; Interest transaction: first one of the run, **when** the Interest Calculation job processes these inputs, **then** The transaction ID is 2022071800 followed by 000001 (DTPIP-C06-AC-01)
2. **Given** Account master: AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS, **when** the Interest Calculation job processes these inputs, **then** The program opens it for update and rewrites account records (DTPIP-C06-AC-02)
3. **Given** Account group: GOLD; Transaction type / category: 01 / 0001, **when** the Interest Posting Batch processes these inputs, **then** The rate is taken from the disclosure group record for GOLD, 01, 0001. (DTPIP-C06-AC-03)
4. **Given** Account group: PLATINUM (no record for type 01, category 0001), **when** the Interest Posting Batch processes these inputs, **then** The rate of group 'DEFAULT', type 01, category 0001 is used. (DTPIP-C06-AC-04)
5. **Given** Account group: PLATINUM (no record); 'DEFAULT' record for that type and category: missing, **when** the Interest Posting Batch processes these inputs, **then** 'ERROR READING DEFAULT DISCLOSURE GROUP' is displayed and the job abends with code 999. (DTPIP-C06-AC-05)
6. **Given** Account group: GOLD01; Transaction type / category: 01 / 0001; Disclosure record GOLD01/01/0001: not on file; Disclosure record DEFAULT/01/0001: rate 15.00, **when** the Interest Rate Lookup processes these inputs, **then** The rate 15.00 from the 'DEFAULT' group is used (DTPIP-C06-AC-06)
7. **Given** Disclosure record GOLD01/01/0001: not on file; Disclosure record DEFAULT/01/0001: not on file, **when** the Interest Rate Lookup processes these inputs, **then** 'ERROR READING DEFAULT DISCLOSURE GROUP' is displayed and the job abends (DTPIP-C06-AC-07)
8. **Given** Category balance (TRAN-CAT-BAL): 1200.00; Interest rate (DIS-INT-RATE): 18.00, **when** the Interest Calculation processes these inputs, **then** Monthly interest is 18.00 (1200.00 × 18.00 / 1200), added to the account's total interest and written as an interest transaction (DTPIP-C06-AC-08)
9. **Given** Category balance (TRAN-CAT-BAL): 500.00; Interest rate (DIS-INT-RATE): 0, **when** the Interest Calculation processes these inputs, **then** No interest is computed and no interest transaction is written (DTPIP-C06-AC-09)
10. **Given** Account: 00000000011; Category 1 balance / rate: 1200.00 / 12.00; Category 2 balance / rate: 600.00 / 24.00, **when** the Interest Calculation processes these inputs, **then** Interest is 12.00 and 12.00, and the account's total interest is 24.00 (DTPIP-C06-AC-10)
11. **Given** Category balance: $500.00; Interest rate: 0.00, **when** the Interest Posting Batch processes these inputs, **then** No interest transaction is written and the account's interest total does not change. (DTPIP-C06-AC-11)
12. **Given** Category balance: $500.00; Interest rate: 18.00, **when** the Interest Posting Batch processes these inputs, **then** Interest is computed and an interest transaction is written. (DTPIP-C06-AC-12)
13. **Given** Monthly interest: 5.25; Transaction file write status: not '00', **when** the Interest Transaction Generation processes these inputs, **then** 'ERROR WRITING TRANSACTION RECORD' is displayed and the job abends (DTPIP-C06-AC-13)
14. **Given** Category balance: $1,000.00; Interest rate: 18.00, **when** the Interest Posting Batch processes these inputs, **then** An interest transaction is written; no fee transaction is written and no fee is added to the account. (DTPIP-C06-AC-14)
15. **Given** Step outcome: completes normally, **when** the Interest Calculation job processes these inputs, **then** A new SYSTRAN generation is cataloged holding the interest transactions (DTPIP-C06-AC-15)
16. **Given** Step outcome: abends, **when** the Interest Calculation job processes these inputs, **then** The new SYSTRAN generation is deleted (DTPIP-C06-AC-16)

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

### Functional requirements

- **DTPIP-REQ-F-027** (business rule): The system shall give each interest transaction an ID that begins with the run's processing date ('2022071800'). *As built today:* The system shall run the interest calculation with the processing date '2022071800', which becomes the leading part of every interest transaction ID it creates. Rules: DTPIP-BR-033.
- **DTPIP-REQ-F-028** (design note): The system shall take the interest rate for each category balance from the disclosure group for the account's group, transaction type and category, using the current category balances, and add the interest to the account. *As built today:* The system shall read the transaction category balances, the card cross-reference (with its account-number access path) and the disclosure groups, and update the account master, all under shared access. Rules: DTPIP-BR-034.
- **DTPIP-REQ-F-029** (business rule): The system shall take the interest rate for each category balance from the disclosure group for the account's group, transaction type and category, using the current category balances, and add the interest to the account. *As built today:* The system shall look up each category balance's interest rate in the disclosure group file by the account's group, the transaction type and the transaction category. Rules: DTPIP-BR-035.
- **DTPIP-REQ-F-030** (business rule): The system shall use the 'DEFAULT' group's rate for the same type and category when the account's group has none, reporting 'DISCLOSURE GROUP RECORD MISSING' and 'TRY WITH DEFAULT GROUP CODE', and stop the run (abend code 999) when the default rate is missing too. *As built today:* When no disclosure group record exists for the account's group, type and category, the system shall display 'DISCLOSURE GROUP RECORD MISSING' and 'TRY WITH DEFAULT GROUP CODE' and use the rate of the 'DEFAULT' group for the same type and category. Rules: DTPIP-BR-036, DTPIP-BR-037.
- **DTPIP-REQ-F-031** (business rule): The system shall use the 'DEFAULT' group's rate for the same type and category when the account's group has none, reporting 'DISCLOSURE GROUP RECORD MISSING' and 'TRY WITH DEFAULT GROUP CODE', and stop the run (abend code 999) when the default rate is missing too. *As built today:* If the 'DEFAULT' group record for the same type and category is also missing, then the system shall abend the job with code 999. Rules: DTPIP-BR-036, DTPIP-BR-037.
- **DTPIP-REQ-F-032** (business rule): The system shall charge monthly interest on each category balance with a non-zero rate as balance times rate divided by 1200, add it to the account's total interest, and charge nothing when the rate is 0. *As built today:* When a category balance has a non-zero interest rate, the system shall compute monthly interest as balance times rate divided by 1200 and add it to the account's total interest. Rules: DTPIP-BR-038.
- **DTPIP-REQ-F-033** (business rule): The system shall charge monthly interest on each category balance with a non-zero rate as balance times rate divided by 1200, add it to the account's total interest, and charge nothing when the rate is 0. *As built today:* When the interest rate found for a category balance is 0, the system shall compute no interest for it, write no interest transaction, and leave the account's accumulated interest unchanged. Rules: DTPIP-BR-039.
- **DTPIP-REQ-F-034** (business rule): The system shall record each interest charge as a transaction of type '01', category '05', source 'System', description 'Int. for a/c ' plus the account id, for the interest amount, against the account's card, and stop the run if it cannot be recorded. *As built today:* When monthly interest is computed for a category balance, the system shall write a transaction with type '01', category '05', source 'System', description 'Int. for a/c ' plus the account id, amount equal to the monthly interest, and the cross-referenced card number. Rules: DTPIP-BR-040, DTPIP-BR-038.
- **DTPIP-REQ-F-035** (side effect): The system shall record each interest charge as a transaction of type '01', category '05', source 'System', description 'Int. for a/c ' plus the account id, for the interest amount, against the account's card, and stop the run if it cannot be recorded. *As built today:* If writing the interest transaction fails, then the system shall abend the job. Rules: DTPIP-BR-040.
- **DTPIP-REQ-F-036** (historical artifact): The system shall charge no fee during the interest run. *As built today:* When interest is computed for a category balance with a non-zero rate, the system shall charge and write no fee. Rules: DTPIP-BR-041.
- **DTPIP-REQ-F-037** (side effect): The system shall keep each run's interest transactions as a set for that run, kept when the run completes and discarded when it fails. *As built today:* The system shall write the interest transactions to a new generation of the system transaction file as fixed-length 350-character records, keeping it on normal completion and deleting it if the step fails. Rules: DTPIP-BR-042.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| DTPIP-BR-033 | Generate system transactions for processing date | business rule | THE Interest Calculation job SHALL run the interest program (CBACT04C) with the processing date '2022071800', which becomes the leading part of every interest transaction ID it creates. | medium | app/jcl/INTCALC.jcl:22-41, app/cbl/CBACT04C.cbl:28-57, app/cbl/CBACT04C.cbl:176-186, app/cbl/CBACT04C.cbl:236-309 |
| DTPIP-BR-034 | Generate system transactions for processing date | design note | THE Interest Calculation job SHALL read the transaction category balances, the card cross-reference (with its account-number access path), and the disclosure groups, and SHALL update the account master, all under shared access. | medium | app/jcl/INTCALC.jcl:22-41, app/cbl/CBACT04C.cbl:28-57, app/cbl/CBACT04C.cbl:176-186, app/cbl/CBACT04C.cbl:236-309 |
| DTPIP-BR-035 | Look up rate and gate interest | business rule | THE Interest Posting Batch SHALL look up each category balance's interest rate in the disclosure group file by the account's group, the transaction type and the transaction category. | high | app/cbl/CBACT04C.cbl:210-217, app/cbl/CBACT04C.cbl:415-457 |
| DTPIP-BR-036 | Look up rate and gate interest | business rule | WHEN no disclosure group record exists for the account's group, type and category, THE Interest Posting Batch SHALL display 'DISCLOSURE GROUP RECORD MISSING' and 'TRY WITH DEFAULT GROUP CODE' and use the rate of the 'DEFAULT' group for the same type and category, abending with code 999 if that record is also missing. | high | app/cbl/CBACT04C.cbl:210-217, app/cbl/CBACT04C.cbl:415-457 |
| DTPIP-BR-037 | Fall back to default group rate | business rule | WHEN no specific interest rate exists for the account group, type and category, THE Interest Rate Lookup SHALL retrieve the rate for the 'DEFAULT' group with the same type and category, abending if that read fails (physical store: `DISCGRP-FILE`) | medium | app/cbl/CBACT04C.cbl:436-439,443-444,452-454,458-459, app/cbl/CBACT04C.cbl:415-460 |
| DTPIP-BR-038 | Compute monthly interest for category | business rule | WHEN a category balance has a non-zero interest rate, THE Interest Calculation SHALL compute monthly interest as balance times rate divided by 1200, add it to the account's total interest, and write the interest transaction | medium | app/cbl/CBACT04C.cbl:462,464-465,467-468, app/cbl/CBACT04C.cbl:462-470 |
| DTPIP-BR-039 | Look up rate and gate interest | business rule | WHEN the interest rate found for a category balance is 0, THE Interest Posting Batch SHALL compute no interest for it, write no interest transaction, and leave the account's accumulated interest unchanged. | high | app/cbl/CBACT04C.cbl:210-217, app/cbl/CBACT04C.cbl:415-457 |
| DTPIP-BR-040 | Write system interest transaction | side effect | WHEN monthly interest is computed for a category balance, THE Interest Transaction Generation SHALL create and write a transaction with type '01', category '05', source 'System', description 'Int. for a/c ' plus the account id, amount equal to the monthly interest, and the cross-referenced card number, abending if the write fails (physical store: `TRANSACT-FILE`) | medium | app/cbl/CBACT04C.cbl:473-474,476-480,482-498,500,507-509,513-514, app/cbl/CBACT04C.cbl:473-515 |
| DTPIP-BR-041 | Fee computation not implemented | historical artifact | WHEN interest is computed for a category balance with a non-zero rate, THE Interest Posting Batch SHALL run its fee step (1400-COMPUTE-FEES), which does nothing, so no fee is charged or written. | medium | app/cbl/CBACT04C.cbl:214-217, app/cbl/CBACT04C.cbl:518-520 |
| DTPIP-BR-042 | Generate system transactions for processing date | side effect | THE Interest Calculation job SHALL write the interest transactions to a new generation of the system transaction file (AWS.M2.CARDDEMO.SYSTRAN) as fixed-length 350-character records, keeping it on normal completion and deleting it if the step fails. | medium | app/jcl/INTCALC.jcl:22-41, app/cbl/CBACT04C.cbl:28-57, app/cbl/CBACT04C.cbl:176-186, app/cbl/CBACT04C.cbl:236-309 |

### Key entities

- CVACT01Y (file record)
- CVACT03Y (file record)
- CVTRA01Y (file record)
- CVTRA02Y (file record)
- CVTRA05Y (file record)

### Needs clarification

- SME-014: The interest run uses a fixed processing date of '2022071800'. Should the new run take the processing date from the business calendar or the scheduler instead? (Batch operations team) On DTPIP-BR-040, DTPIP-BR-037, DTPIP-BR-038, DTPIP-BR-042, DTPIP-BR-039.
- SME-015: The interest calculation divides the annual rate by 1,200, which gives monthly interest, but the job sits in the daily batch. How often should interest be posted? (Business finance team) On DTPIP-BR-040, DTPIP-BR-037, DTPIP-BR-038, DTPIP-BR-042, DTPIP-BR-039.
- SME-016: Interest transaction IDs are the run date followed by an increasing number. What are the required type and length of the transaction ID, how many digits is the number, and what value does it start from? (Data architecture team) On DTPIP-BR-040, DTPIP-BR-037, DTPIP-BR-038, DTPIP-BR-042, DTPIP-BR-039.
- SME-017: The interest run assumes category balances arrive grouped by account. Must the input always be sorted by account ID? (Data architecture team) On DTPIP-BR-040, DTPIP-BR-037, DTPIP-BR-038, DTPIP-BR-042, DTPIP-BR-039.
- SME-018: If the interest run stops abnormally partway, account updates already made are not undone. Should the new run post interest to accounts and write interest transactions as one all-or-nothing step, or be restartable without posting interest twice? (Batch operations team) On DTPIP-BR-040, DTPIP-BR-037, DTPIP-BR-038, DTPIP-BR-042, DTPIP-BR-039.
- SME-019: The interest run reads the card cross-reference both by its main key and by its alternate key. Which business lookup needs the alternate key? (Application development team) On DTPIP-BR-040, DTPIP-BR-037, DTPIP-BR-038, DTPIP-BR-042, DTPIP-BR-039.
- SME-020: What should the interest run do if it cannot read an account or its card cross-reference, or if looking up the account group's interest rate fails for a reason other than 'not found'? (Application development team) On DTPIP-BR-040, DTPIP-BR-037, DTPIP-BR-038, DTPIP-BR-042, DTPIP-BR-039.
- SME-021: The interest batch charges no fees. Are late, over-limit or annual fees charged anywhere else, or does the new system need fee rules the old batch never had? (Card product owner) On DTPIP-BR-041.
- DEF-133: Is this intended? The processing date is a fixed literal in the job, and the ID suffix restarts at 000001 each run, so every run (and any rerun) creates interest transactions with the same IDs unless someone edits the date first. (Subject-matter expert) On DTPIP-BR-042.
- DEF-178: Confirm this is deliberate: Fee computation is never implemented, so the batch charges no fees even though the job describes itself as computing interest and fees. (Subject-matter expert) On DTPIP-BR-041.

### Decision table gaps

None.
