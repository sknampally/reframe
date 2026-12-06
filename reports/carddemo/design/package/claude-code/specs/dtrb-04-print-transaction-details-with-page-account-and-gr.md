# Print transaction details with page, account and grand totals (DTRB-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds DTRB-C02 Select the period's transactions sorted by card**, which only move or prepare data for this capability: their business needs are built here.

Transaction Processing · Daily Transaction Reporting and Backup · runs as scheduled job · risk high

## Introduction

Finance and audit users get the daily transaction report 'DALYREPT' (Daily Transaction Report). It lists each transaction with its account, its type and category descriptions, its source and its amount, in pages of 20 lines with page, account and grand totals. The totals must add up, and the run must stop rather than print a line with an unknown card, type or category.

**User story:** As a finance or audit user, I want a daily transaction report listing each transaction with its account, type and category, with page, account and grand totals, so that I can review the day's transaction activity and amounts.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **DTRB-C04-N-01**: The system shall print one line per reported transaction showing the transaction ID, the account the card belongs to, the type code and description, the category code and description, the transaction source and the amount. (restates DTRB-REQ-F-015, DTRB-REQ-F-018)
- **DTRB-C04-N-02**: If a reported transaction's card, type or category is unknown, the system shall stop the run with abend code 999 instead of printing an incomplete report. For an unknown card it shall show 'INVALID CARD NUMBER : ' with the card number. (restates DTRB-REQ-F-016, DTRB-REQ-F-017)
- **DTRB-C04-N-03**: The system shall total amounts for each card and, whenever the card changes, print an 'Account Total' line for the previous card followed by a dashed separator. (restates DTRB-REQ-F-019, DTRB-REQ-F-023)
- **DTRB-C04-N-04**: The system shall lay the report out in pages of 20 lines. Each page starts with the header block: report name 'DALYREPT' 'Daily Transaction Report' with the date range, a blank line, the column headings and a dashed line. The header block is printed once before the first transaction. (restates DTRB-REQ-F-020, DTRB-REQ-F-021)
- **DTRB-C04-N-05**: The system shall end each page with a 'Page Total' line and a dashed separator. It shall end the report with a 'Grand Total' line equal to the sum of all page totals; as in the legacy report, the last transaction's amount is added to the final page and account totals a second time. (restates DTRB-REQ-F-019, DTRB-REQ-F-022, DTRB-REQ-F-024)

## Requirements

### Requirement 1: DTRB-REQ-F-015 (design note)

**Business need (DTRB-C04-N-01):** The system shall print one line per reported transaction showing the transaction ID, the account the card belongs to, the type code and description, the category code and description, the transaction source and the amount.

**As built today:** When a transaction within the date range is to be reported, the system shall retrieve the account for a newly encountered card number, the transaction type description by type code, and the category description by type and category code.

#### Acceptance criteria

1. When a transaction within the date range is to be reported, the system shall retrieve the account for a newly encountered card number, the transaction type description by type code, and the category description by type and category code. (rules DTRB-BR-014)
2. GIVEN Transaction card number: 4111111111111111 (first transaction for this card); Transaction type code: '01'; Transaction category code: 0001; Card, type and category records: all present in CARDXREF, TRANTYPE and TRANCATG WHEN the Transaction Enrichment processes these inputs THEN The account for the card, the type description and the category description are looked up, and the transaction is written to the report (DTRB-C04-AC-01; DTRB-BR-014)
3. GIVEN Transaction card number: 4111111111111111, same card as the previous transaction; Transaction type code: '02' WHEN the Transaction Enrichment processes these inputs THEN The cross-reference is not read again for the card. Only the type and category descriptions are looked up before the report line is written (DTRB-C04-AC-02; DTRB-BR-014)

### Requirement 2: DTRB-REQ-F-016 (design note)

**Business need (DTRB-C04-N-02):** If a reported transaction's card, type or category is unknown, the system shall stop the run with abend code 999 instead of printing an incomplete report. For an unknown card it shall show 'INVALID CARD NUMBER : ' with the card number.

**As built today:** If a transaction type or transaction category reference record is not found, then the system shall abend the run.

#### Acceptance criteria

1. If a transaction type or transaction category reference record is not found, then the system shall abend the run. (rules DTRB-BR-014)
2. GIVEN Transaction type code: '99' (no record in TRANTYPE) WHEN the Transaction Enrichment processes these inputs THEN The job log shows 'INVALID TRANSACTION TYPE : ' with the code, then 'ABENDING PROGRAM', and the run abends with code 999. A missing card shows 'INVALID CARD NUMBER : ' and a missing category shows 'INVALID TRAN CATG KEY : ' with the same abend (DTRB-C04-AC-03; DTRB-BR-014)

### Requirement 3: DTRB-REQ-F-017 (error handling)

**Business need (DTRB-C04-N-02):** If a reported transaction's card, type or category is unknown, the system shall stop the run with abend code 999 instead of printing an incomplete report. For an unknown card it shall show 'INVALID CARD NUMBER : ' with the card number.

**As built today:** If a reported transaction's new card number (including the first) is not found in the card cross-reference, then the system shall display 'INVALID CARD NUMBER : ' with the card number and abend with code 999.

#### Acceptance criteria

1. If a reported transaction's new card number (including the first) is not found in the card cross-reference, then the system shall display 'INVALID CARD NUMBER : ' with the card number and abend with code 999. (rules DTRB-BR-015, DTRB-BR-014)
2. GIVEN Transaction type code: '99' (no record in TRANTYPE) WHEN the Transaction Enrichment processes these inputs THEN The job log shows 'INVALID TRANSACTION TYPE : ' with the code, then 'ABENDING PROGRAM', and the run abends with code 999. A missing card shows 'INVALID CARD NUMBER : ' and a missing category shows 'INVALID TRAN CATG KEY : ' with the same abend (DTRB-C04-AC-03; DTRB-BR-014)

### Requirement 4: DTRB-REQ-F-018 (error handling)

**Business need (DTRB-C04-N-01):** The system shall print one line per reported transaction showing the transaction ID, the account the card belongs to, the type code and description, the category code and description, the transaction source and the amount.

**As built today:** The system shall print one detail line per reported transaction showing transaction ID, account ID from the card cross-reference, type code '-' type description, category code '-' category description, transaction source and amount.

#### Acceptance criteria

1. The system shall print one detail line per reported transaction showing transaction ID, account ID from the card cross-reference, type code '-' type description, category code '-' category description, transaction source and amount. (rules DTRB-BR-016, DTRB-BR-015)
2. GIVEN card number: 4111000000000002; cross-reference: card present, account 00000000011 WHEN the Daily Transaction Report processes these inputs THEN Account ID 00000000011 is shown on that card's detail lines (DTRB-C04-AC-04; DTRB-BR-015)

### Requirement 5: DTRB-REQ-F-019 (business rule)

**Business need (DTRB-C04-N-03, DTRB-C04-N-05):** The system shall total amounts for each card and, whenever the card changes, print an 'Account Total' line for the previous card followed by a dashed separator. The system shall end each page with a 'Page Total' line and a dashed separator. It shall end the report with a 'Grand Total' line equal to the sum of all page totals; as in the legacy report, the last transaction's amount is added to the final page and account totals a second time.

**As built today:** When a transaction is written to the report, the system shall add its amount to both the running page total and the running account (card) total.

#### Acceptance criteria

1. When a transaction is written to the report, the system shall add its amount to both the running page total and the running account (card) total. (rules DTRB-BR-017)
2. GIVEN page total before: 30.00; transaction amount: 70.25 WHEN the report processes these inputs THEN Page total becomes 100.25 and the account total also rises by 70.25 (DTRB-C04-AC-05; DTRB-BR-017)

### Requirement 6: DTRB-REQ-F-020 (formatting)

**Business need (DTRB-C04-N-04):** The system shall lay the report out in pages of 20 lines. Each page starts with the header block: report name 'DALYREPT' 'Daily Transaction Report' with the date range, a blank line, the column headings and a dashed line. The header block is printed once before the first transaction.

**As built today:** When the first transaction is reported, the system shall print the header block once before any page-break check.

#### Acceptance criteria

1. When the first transaction is reported, the system shall print the header block once before any page-break check. (rules DTRB-BR-018)
2. GIVEN transaction: first in the report WHEN the Daily Transaction Report processes these inputs THEN Header block (4 lines) is printed, then the detail line (DTRB-C04-AC-06; DTRB-BR-018)

### Requirement 7: DTRB-REQ-F-021 (formatting)

**Business need (DTRB-C04-N-04):** The system shall lay the report out in pages of 20 lines. Each page starts with the header block: report name 'DALYREPT' 'Daily Transaction Report' with the date range, a blank line, the column headings and a dashed line. The header block is printed once before the first transaction.

**As built today:** When the report's line count is a multiple of 20 just before a detail line is written, the system shall print the 'Page Total' line and a separator, then reprint the header block (report name 'DALYREPT' 'Daily Transaction Report' with the date range, a blank line, the column headings and a dashed line) before the detail line.

#### Acceptance criteria

1. When the report's line count is a multiple of 20 just before a detail line is written, the system shall print the 'Page Total' line and a separator, then reprint the header block (report name 'DALYREPT' 'Daily Transaction Report' with the date range, a blank line, the column headings and a dashed line) before the detail line. (rules DTRB-BR-019)
2. GIVEN lines written so far: 20; next transaction: in range WHEN the Daily Transaction Report processes these inputs THEN Page total line, separator, the four header lines, then the detail line are written (DTRB-C04-AC-07; DTRB-BR-019)
3. GIVEN lines written so far: 21; next transaction: in range WHEN the Daily Transaction Report processes these inputs THEN The detail line is written with no page break (DTRB-C04-AC-08; DTRB-BR-019)

### Requirement 8: DTRB-REQ-F-022 (business rule)

**Business need (DTRB-C04-N-05):** The system shall end each page with a 'Page Total' line and a dashed separator. It shall end the report with a 'Grand Total' line equal to the sum of all page totals; as in the legacy report, the last transaction's amount is added to the final page and account totals a second time.

**As built today:** When a page break occurs or the end of transaction input is reached, the system shall print a 'Page Total' line with the page total, add the page total to the grand total, reset the page total to zero and print a dashed separator line.

#### Acceptance criteria

1. When a page break occurs or the end of transaction input is reached, the system shall print a 'Page Total' line with the page total, add the page total to the grand total, reset the page total to zero and print a dashed separator line. (rules DTRB-BR-020)
2. GIVEN page transactions: 50.00, -20.00, 70.25; event: page break WHEN the Daily Transaction Report processes these inputs THEN 'Page Total' line shows +100.25, grand total rises by 100.25, page total restarts at 0 (DTRB-C04-AC-09; DTRB-BR-020)

### Requirement 9: DTRB-REQ-F-023 (business rule)

**Business need (DTRB-C04-N-03):** The system shall total amounts for each card and, whenever the card changes, print an 'Account Total' line for the previous card followed by a dashed separator.

**As built today:** When a reported transaction's card number differs from the previous transaction's card number and it is not the first transaction reported, the system shall print an 'Account Total' line with the previous card's total, reset that total to zero and print a dashed separator line.

#### Acceptance criteria

1. When a reported transaction's card number differs from the previous transaction's card number and it is not the first transaction reported, the system shall print an 'Account Total' line with the previous card's total, reset that total to zero and print a dashed separator line. (rules DTRB-BR-021)
2. GIVEN card 4111000000000001 amounts: 100.00, 25.50; next transaction card: 4111000000000002 WHEN the Daily Transaction Report processes these inputs THEN 'Account Total' line shows +125.50, then a separator line, and the total restarts at 0 (DTRB-C04-AC-10; DTRB-BR-021)
3. GIVEN transaction: first transaction of the report WHEN the Daily Transaction Report processes these inputs THEN No 'Account Total' line is printed before it (DTRB-C04-AC-11; DTRB-BR-021)

### Requirement 10: DTRB-REQ-F-024 (business rule)

**Business need (DTRB-C04-N-05):** The system shall end each page with a 'Page Total' line and a dashed separator. It shall end the report with a 'Grand Total' line equal to the sum of all page totals; as in the legacy report, the last transaction's amount is added to the final page and account totals a second time.

**As built today:** When the end of transaction input is reached, the system shall add the last transaction's amount to the page and account totals a second time, print the final 'Page Total' line, and then print a 'Grand Total' line equal to the sum of all page totals.

#### Acceptance criteria

1. When the end of transaction input is reached, the system shall add the last transaction's amount to the page and account totals a second time, print the final 'Page Total' line, and then print a 'Grand Total' line equal to the sum of all page totals. (rules DTRB-BR-022)
2. GIVEN transactions on last page: 50.00, 70.25 (last read); earlier page totals: 200.00 WHEN the Daily Transaction Report processes these inputs THEN Final 'Page Total' shows +190.50 (70.25 counted twice) and 'Grand Total' shows +390.50 (DTRB-C04-AC-12; DTRB-BR-022)

## Screens and components

No screens: it runs as scheduled job.

## Data models

#### CVACT03Y

File record of CBTRN03C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVTRA03Y

File record of CBTRN03C. Source: `app/cpy/CVTRA03Y.cpy`.

Record `TRAN-TYPE-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-TYPE |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| TRAN-TYPE-DESC |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| FILLER |  | X(08) | text, 8 characters | string | VARCHAR(8) |  |

#### CVTRA04Y

File record of CBTRN03C. Source: `app/cpy/CVTRA04Y.cpy`.

Record `TRAN-CAT-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-CAT-KEY |  |  | group |  |  |  |
| TRAN-TYPE-CD | TRAN-CAT-KEY | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| TRAN-CAT-CD | TRAN-CAT-KEY | 9(04) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER |  |
| TRAN-CAT-TYPE-DESC |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| FILLER |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |

#### CVTRA05Y

File record of CBTRN03C. Source: `app/cpy/CVTRA05Y.cpy`.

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

- CVTRA07Y (working storage of CBTRN03C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| DTRB-BR-014 | Look up account, type and category details | design note | WHEN a transaction within the date range is to be reported, THE Transaction Enrichment SHALL retrieve the account for a newly encountered card number, the transaction type description by type code, and the category description by type and category code, abending the run if any reference record is not found (physical stores: `TRANCATG-FILE`, `TRANTYPE-FILE`, `XREF-FILE`) | medium | app/cbl/CBTRN03C.cbl:186-195,484-486,490-491,494-496,500-501,504-506,510-511, app/cbl/CBTRN03C.cbl:484-512 |
| DTRB-BR-015 | Close account on card number change | error handling | WHEN a reported transaction carries a new card number (including the first), THE Daily Transaction Report SHALL look the card up in the card cross-reference to get its account ID, and if the card is not found SHALL display 'INVALID CARD NUMBER : ' with the card number and abend with code 999. | high | app/cbl/CBTRN03C.cbl:179-188, app/cbl/CBTRN03C.cbl:274-276, app/cbl/CBTRN03C.cbl:306-314, app/cbl/CBTRN03C.cbl:484-490 |
| DTRB-BR-016 | Accumulate amount and print transaction detail | formatting | THE Daily Transaction Report SHALL print one detail line per reported transaction showing transaction ID, account ID from the card cross-reference, type code '-' type description, category code '-' category description, transaction source and amount. | high | app/cbl/CBTRN03C.cbl:196-204, app/cbl/CBTRN03C.cbl:248-264, app/cbl/CBTRN03C.cbl:282-302, app/cbl/CBTRN03C.cbl:318-321 |
| DTRB-BR-017 | Accumulate amount and print transaction detail | business rule | WHEN a transaction is written to the Daily Transaction Report, THE report SHALL add its amount to both the running page total and the running account (card) total. | high | app/cbl/CBTRN03C.cbl:196-204, app/cbl/CBTRN03C.cbl:248-264, app/cbl/CBTRN03C.cbl:282-302, app/cbl/CBTRN03C.cbl:318-321 |
| DTRB-BR-018 | Report pagination every 20 lines | formatting | WHEN the first transaction is reported, THE Daily Transaction Report SHALL print the header block once before any page-break check. | medium | app/cbl/CBTRN03C.cbl:72-73, app/cbl/CBTRN03C.cbl:274-290, app/cbl/CBTRN03C.cbl:293-302, app/cbl/CBTRN03C.cbl:306-314 |
| DTRB-BR-019 | Report pagination every 20 lines | formatting | WHEN the report's line count is a multiple of 20 just before a detail line is written, THE Daily Transaction Report SHALL print the 'Page Total' line and a separator, then reprint the header block (report name 'DALYREPT' 'Daily Transaction Report' with the date range, a blank line, the column headings and a dashed line) before the detail line. | medium | app/cbl/CBTRN03C.cbl:72-73, app/cbl/CBTRN03C.cbl:274-290, app/cbl/CBTRN03C.cbl:293-302, app/cbl/CBTRN03C.cbl:306-314 |
| DTRB-BR-020 | Write page totals and roll into grand total | business rule | WHEN a page break occurs or the end of transaction input is reached, THE Daily Transaction Report SHALL print a 'Page Total' line with the page total, add the page total to the grand total, reset the page total to zero and print a dashed separator line. | high | app/cbl/CBTRN03C.cbl:196-204, app/cbl/CBTRN03C.cbl:248-264, app/cbl/CBTRN03C.cbl:282-302, app/cbl/CBTRN03C.cbl:318-321 |
| DTRB-BR-021 | Close account on card number change | business rule | WHEN a reported transaction's card number differs from the previous transaction's card number and it is not the first transaction reported, THE Daily Transaction Report SHALL print an 'Account Total' line with the previous card's total, reset that total to zero and print a dashed separator line. | high | app/cbl/CBTRN03C.cbl:179-188, app/cbl/CBTRN03C.cbl:274-276, app/cbl/CBTRN03C.cbl:306-314, app/cbl/CBTRN03C.cbl:484-490 |
| DTRB-BR-022 | Finish report at end of input | business rule | WHEN the end of transaction input is reached, THE Daily Transaction Report SHALL add the last transaction's amount to the page and account totals a second time, print the final 'Page Total' line, and then print a 'Grand Total' line equal to the sum of all page totals. | high | app/cbl/CBTRN03C.cbl:196-204, app/cbl/CBTRN03C.cbl:248-264, app/cbl/CBTRN03C.cbl:282-302, app/cbl/CBTRN03C.cbl:318-321 |

### Worked examples

- DTRB-BR-014: Transaction card number = 4111111111111111 (first transaction for this card); Transaction type code = '01'; Transaction category code = 0001; Card, type and category records = all present in CARDXREF, TRANTYPE and TRANCATG → The account for the card, the type description and the category description are looked up, and the transaction is written to the report
- DTRB-BR-014: Transaction card number = 4111111111111111, same card as the previous transaction; Transaction type code = '02' → The cross-reference is not read again for the card. Only the type and category descriptions are looked up before the report line is written
- DTRB-BR-014: Transaction type code = '99' (no record in TRANTYPE) → The job log shows 'INVALID TRANSACTION TYPE : ' with the code, then 'ABENDING PROGRAM', and the run abends with code 999. A missing card shows 'INVALID CARD NUMBER : ' and a missing category shows 'INVALID TRAN CATG KEY : ' with the same abend
- DTRB-BR-015: card number = 4111000000000002; cross-reference = card present, account 00000000011 → Account ID 00000000011 is shown on that card's detail lines
- DTRB-BR-017: page total before = 30.00; transaction amount = 70.25 → Page total becomes 100.25 and the account total also rises by 70.25
- DTRB-BR-018: transaction = first in the report → Header block (4 lines) is printed, then the detail line
- DTRB-BR-019: lines written so far = 20; next transaction = in range → Page total line, separator, the four header lines, then the detail line are written
- DTRB-BR-019: lines written so far = 21; next transaction = in range → The detail line is written with no page break
- DTRB-BR-020: page transactions = 50.00, -20.00, 70.25; event = page break → 'Page Total' line shows +100.25, grand total rises by 100.25, page total restarts at 0
- DTRB-BR-021: card 4111000000000001 amounts = 100.00, 25.50; next transaction card = 4111000000000002 → 'Account Total' line shows +125.50, then a separator line, and the total restarts at 0
- DTRB-BR-021: transaction = first transaction of the report → No 'Account Total' line is printed before it
- DTRB-BR-022: transactions on last page = 50.00, 70.25 (last read); earlier page totals = 200.00 → Final 'Page Total' shows +190.50 (70.25 counted twice) and 'Grand Total' shows +390.50

## Decision tables

#### Report events and the totals printed

| First transaction reported | Card number differs from previous | Line count a multiple of 20 before detail line | End of transaction input | Headers and totals printed | Rule |
|---|---|---|---|---|---|
| Yes | n/a | n/a | No | Print header block once before any page-break check; look up the card's account | DTRB-BR-018 |
| No | Yes | any | No | Print 'Account Total' for the previous card, reset it to zero, print dashed separator; look up the new card's account | DTRB-BR-021 |
| any | any | Yes | No | Print 'Page Total' and separator, add page total to grand total, reset page total, reprint header block before the detail line | DTRB-BR-019 |
| n/a | n/a | n/a | Yes | Add last transaction's amount to page and account totals a second time, print final 'Page Total', add it to grand total, print 'Grand Total' | DTRB-BR-022 |
| n/a | n/a | n/a | Yes | **Gap:** No rule prints an 'Account Total' for the last card at end of input; confirm whether it should be printed. | |
| n/a | n/a | n/a | Yes | **Gap:** At end of input the last transaction's amount is added to the page and account totals a second time; confirm whether this double count is intended. | |


## Design notes

- DTRB-BR-014: Enriching each transaction needs three keyed lookups: card number to account, type code to type description, and type code plus category code to category description. The account lookup is needed only when the card number changes, so the current card's account can be held in memory. A missing reference record fails the whole run, which is reported as abend 999 with 'INVALID CARD NUMBER : ', 'INVALID TRANSACTION TYPE : ' or 'INVALID TRAN CATG KEY : ' and the key.

## Open questions

- SME-051: What defines the transaction report's period, and what happens to transactions outside it? Today the selection step uses fixed dates (2022-01-01 to 2022-07-06) while the report step reads dates from a parameter file, and the first out-of-range transaction ends the report even though input is sorted by card. Should both come from one run-date parameter, and should out-of-range transactions be skipped rather than ending the report? (Finance reporting owner) On DTRB-BR-014, DTRB-BR-021, DTRB-BR-017, DTRB-BR-020, DTRB-BR-022.
- SME-052: At the end of the transaction report, the last transaction's amount is added to the page and account totals a second time. Is this double-counting, and should it be corrected? (Finance reporting owner) On DTRB-BR-014, DTRB-BR-021, DTRB-BR-017, DTRB-BR-020, DTRB-BR-022.
- SME-053: Should the transaction report print an account total line for the last card at the end of the report? (Finance reporting owner) On DTRB-BR-014, DTRB-BR-021, DTRB-BR-017, DTRB-BR-020, DTRB-BR-022.
- SME-054: What page length and header lines does the transaction report need? (Finance reporting owner) On DTRB-BR-014, DTRB-BR-021, DTRB-BR-017, DTRB-BR-020, DTRB-BR-022.
- SME-055: Should the page and grand totals on the transaction report be treated as a top-priority (P0) rule? (Finance reporting owner) On DTRB-BR-022.
- DEF-010: Is this intended? The 'Account Total' line is written only when the card number changes, so at end of input the last card's account total is never printed; the total is also per card, not per account, despite its label. (Subject-matter expert) On DTRB-BR-021.
- DEF-011: Is this intended? At end of input the last transaction's amount, still held from the previous read, is added again to the page and account totals, so the final page total and the grand total overstate by that amount. (Subject-matter expert) On DTRB-BR-017, DTRB-BR-020, DTRB-BR-022.
- DEF-180: Is this intended? Account total lines add two to the line count between detail lines, so the count can step over a multiple of 20 (for example 19 to 21) and that page break is skipped, giving pages longer than 20 lines. (Subject-matter expert) On DTRB-BR-019.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (12 in all).
