# Design: Calculate monthly interest per category balance (DTPIP-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds DTPIP-C09 Reload disclosure group and category balance masters**, which only move or prepare data for this capability: their business needs are built here.

## Overview

Once a month, interest is calculated on every category balance at the rate disclosed for the account's group, transaction type and category. When the group has no rate, the 'DEFAULT' group's rate is used, and each charge is recorded as a system interest transaction against the account's card. Customers must never be charged at a rate other than the disclosed one: interest is balance times rate divided by 1200, a zero rate means no charge, and the run stops if no rate can be found at all.

Runs as scheduled job.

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

### Worked examples

- DTPIP-BR-033: Processing date = '2022071800'; Interest transaction = first one of the run → The transaction ID is 2022071800 followed by 000001
- DTPIP-BR-034: Account master = AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS → The program opens it for update and rewrites account records
- DTPIP-BR-035: Account group = GOLD; Transaction type / category = 01 / 0001 → The rate is taken from the disclosure group record for GOLD, 01, 0001.
- DTPIP-BR-036: Account group = PLATINUM (no record for type 01, category 0001) → The rate of group 'DEFAULT', type 01, category 0001 is used.
- DTPIP-BR-036: Account group = PLATINUM (no record); 'DEFAULT' record for that type and category = missing → 'ERROR READING DEFAULT DISCLOSURE GROUP' is displayed and the job abends with code 999.
- DTPIP-BR-037: Account group = GOLD01; Transaction type / category = 01 / 0001; Disclosure record GOLD01/01/0001 = not on file; Disclosure record DEFAULT/01/0001 = rate 15.00 → The rate 15.00 from the 'DEFAULT' group is used
- DTPIP-BR-037: Disclosure record GOLD01/01/0001 = not on file; Disclosure record DEFAULT/01/0001 = not on file → 'ERROR READING DEFAULT DISCLOSURE GROUP' is displayed and the job abends
- DTPIP-BR-038: Category balance (TRAN-CAT-BAL) = 1200.00; Interest rate (DIS-INT-RATE) = 18.00 → Monthly interest is 18.00 (1200.00 × 18.00 / 1200), added to the account's total interest and written as an interest transaction
- DTPIP-BR-038: Category balance (TRAN-CAT-BAL) = 500.00; Interest rate (DIS-INT-RATE) = 0 → No interest is computed and no interest transaction is written
- DTPIP-BR-038: Account = 00000000011; Category 1 balance / rate = 1200.00 / 12.00; Category 2 balance / rate = 600.00 / 24.00 → Interest is 12.00 and 12.00, and the account's total interest is 24.00
- DTPIP-BR-039: Category balance = $500.00; Interest rate = 0.00 → No interest transaction is written and the account's interest total does not change.
- DTPIP-BR-039: Category balance = $500.00; Interest rate = 18.00 → Interest is computed and an interest transaction is written.
- DTPIP-BR-040: Monthly interest = 5.25; Transaction file write status = not '00' → 'ERROR WRITING TRANSACTION RECORD' is displayed and the job abends
- DTPIP-BR-041: Category balance = $1,000.00; Interest rate = 18.00 → An interest transaction is written; no fee transaction is written and no fee is added to the account.
- DTPIP-BR-042: Step outcome = completes normally → A new SYSTRAN generation is cataloged holding the interest transactions
- DTPIP-BR-042: Step outcome = abends → The new SYSTRAN generation is deleted

## Decision tables

#### Interest rate selection and interest outcome

| Disclosure group record exists for account group, type and category | 'DEFAULT' group record exists for type and category | Rate found | Interest result | Rule |
|---|---|---|---|---|
| Yes | - | Non-zero | Compute balance × rate / 1200, add to account interest, write interest transaction | DTPIP-BR-038 |
| No | Yes | Non-zero | Display missing-record messages, use 'DEFAULT' group rate, compute and write interest | DTPIP-BR-036 |
| - | - | 0 | No interest computed, no transaction written, accumulated interest unchanged | DTPIP-BR-039 |
| No | No | - | Abend with code 999 | DTPIP-BR-036 |


## Design notes

- DTPIP-BR-034: A monthly scheduled job. It reads the category balances in account order, looks up the card by account id and the rate by group, type and category, and updates accounts while other readers may still read these data.

## Open questions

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

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (16 in all).