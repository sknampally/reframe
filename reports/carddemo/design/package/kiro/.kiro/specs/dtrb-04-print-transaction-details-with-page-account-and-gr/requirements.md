# Requirements: Print transaction details with page, account and grand totals (DTRB-C04)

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
