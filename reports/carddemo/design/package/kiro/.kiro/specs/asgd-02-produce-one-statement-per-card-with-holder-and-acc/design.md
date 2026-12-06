# Design: Produce one statement per card with holder and account details (ASGD-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Produces a statement for every card, in both a plain-text and an HTML form, showing the cardholder's name and address and the account's ID, current balance and FICO score, with the bank's identity on the HTML statement. It serves cardholders, including those with several cards on one account, each of which gets its own statement. It must never miss a card or show another customer's or account's details on a statement.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

- COSTM01 (working storage of CBSTM03A): see data-contracts.md.
- CUSTREC (working storage of CBSTM03A): see data-contracts.md.
- CVACT01Y (working storage of CBSTM03A): see data-contracts.md.
- CVACT03Y (working storage of CBSTM03A): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ASGD-BR-009 | Generate one statement per cross-reference | business rule | THE statement batch SHALL produce one statement for every card cross-reference record, read in card number order, until the cross-reference file is exhausted, so two cards on the same account each get their own statement. | high | app/cbl/CBSTM03A.CBL:316-329, app/cbl/CBSTM03A.CBL:416-437, app/cbl/CBSTM03A.CBL:458-503, app/cbl/CBSTM03A.CBL:345-366 |
| ASGD-BR-010 | Generate one statement per cross-reference | formatting | FOR each card statement, THE statement batch SHALL look up the card's customer and account and show the customer's name, address, the account ID, the account's current balance and the customer's FICO credit score, in both the text and the HTML statement. | high | app/cbl/CBSTM03A.CBL:316-329, app/cbl/CBSTM03A.CBL:416-437, app/cbl/CBSTM03A.CBL:458-503, app/cbl/CBSTM03A.CBL:345-366 |
| ASGD-BR-011 | Write statement header and account details | formatting | WHEN a statement is produced for a card cross-reference record, THE text statement SHALL contain, in order, the 'START OF STATEMENT' banner, the holder's name, three address lines, a 'Basic Details' section with 'Account ID', 'Current Balance' and 'FICO Score', and the 'TRANSACTION SUMMARY' headings 'Tran ID', 'Tran Details' and 'Tran Amount'. | high | app/cbl/CBSTM03A.CBL:458-504, app/cbl/CBSTM03A.CBL:506-552, app/cbl/CBSTM03A.CBL:558-669, app/cbl/CBSTM03A.CBL:85-131 |
| ASGD-BR-012 | Write statement header with bank identity | formatting | WHEN a statement is started for a card, THE HTML statement file SHALL receive a new HTML page header, the heading 'Statement for Account Number: ' with the account ID, and the bank identity 'Bank of XYZ', '410 Terry Ave N', 'Seattle WA 99999'. | high | app/cbl/CBSTM03A.CBL:458-504, app/cbl/CBSTM03A.CBL:506-552, app/cbl/CBSTM03A.CBL:558-669, app/cbl/CBSTM03A.CBL:85-131 |
| ASGD-BR-013 | Write holder name, address and basic details | formatting | THE HTML statement SHALL then show the holder's name, the three address lines, a 'Basic Details' section with 'Account ID', 'Current Balance' and 'FICO Score', and a 'Transaction Summary' section with column headings 'Tran ID', 'Tran Details' and 'Amount'. | high | app/cbl/CBSTM03A.CBL:458-504, app/cbl/CBSTM03A.CBL:506-552, app/cbl/CBSTM03A.CBL:558-669, app/cbl/CBSTM03A.CBL:85-131 |
| ASGD-BR-014 | Assemble statement holder and account details | formatting | THE statement SHALL show the holder's name as the first word of the first name, the first word of the middle name and the first word of the last name, each followed by one space (CUST-FIRST-NAME, CUST-MIDDLE-NAME, CUST-LAST-NAME). | high | app/cbl/CBSTM03A.CBL:458-504, app/cbl/CBSTM03A.CBL:506-552, app/cbl/CBSTM03A.CBL:558-669, app/cbl/CBSTM03A.CBL:85-131 |
| ASGD-BR-015 | Assemble statement holder and account details | formatting | THE statement SHALL show address lines 1 and 2 as stored, and address line 3 as the first word of the city line, the state code, the country code and the ZIP code, each followed by one space. | high | app/cbl/CBSTM03A.CBL:458-504, app/cbl/CBSTM03A.CBL:506-552, app/cbl/CBSTM03A.CBL:558-669, app/cbl/CBSTM03A.CBL:85-131 |
| ASGD-BR-016 | Write holder name, address and basic details | formatting | WHEN the holder's name or an address line contains two consecutive spaces, THE HTML statement SHALL show only the text before them (the text statement shows the full line). | high | app/cbl/CBSTM03A.CBL:458-504, app/cbl/CBSTM03A.CBL:506-552, app/cbl/CBSTM03A.CBL:558-669, app/cbl/CBSTM03A.CBL:85-131 |
| ASGD-BR-017 | Write statement header and account details | formatting | THE statement SHALL show the account's current balance with nine whole-number digits including leading zeros, two decimals and a trailing minus sign when negative (ST-CURR-BAL). | high | app/cbl/CBSTM03A.CBL:458-504, app/cbl/CBSTM03A.CBL:506-552, app/cbl/CBSTM03A.CBL:558-669, app/cbl/CBSTM03A.CBL:85-131 |

### Worked examples

- ASGD-BR-009: cross-reference card 4111111111111111 = account 00000000011, customer 000000001; cross-reference card 4222222222222222 = account 00000000011, customer 000000001 → Two statements are written, one for card 4111111111111111 and one for card 4222222222222222.
- ASGD-BR-010: card = 4111111111111111; account current balance = 1,250.00; FICO score = 720 → The statement for card 4111111111111111 shows account 00000000011, current balance 1,250.00 and FICO score 720.

## Decision tables

None.

## Design notes

None.

## Open questions

- SME-038: How should customer names and addresses appear on card statements? Today the text statement cuts each name and address part at the first space, and the HTML statement cuts at the first double space, so multi-word names and cities are shortened. Is that acceptable, should the two formats match, and should the bank's name and address be configurable rather than fixed in the program? (Card statements business owner) On ASGD-BR-010, ASGD-BR-015, ASGD-BR-017, ASGD-BR-012, ASGD-BR-016.
- SME-039: What must the HTML statement show after the list of transactions, such as a total line or a footer? (Card statements business owner) On ASGD-BR-010, ASGD-BR-015, ASGD-BR-017, ASGD-BR-012, ASGD-BR-016.
- SME-040: What is the most cards, and the most transactions per card, that a statement run must handle, and what should happen when a run goes over those limits? (Batch operations / architecture) On ASGD-BR-010, ASGD-BR-015, ASGD-BR-017, ASGD-BR-012, ASGD-BR-016.
- SME-041: What should a statement contain for a card that has no transactions, and what should happen when the customer or account for a card cannot be found? (Card statements business owner) On ASGD-BR-010, ASGD-BR-015, ASGD-BR-017, ASGD-BR-012, ASGD-BR-016.
- SME-042: Should statements be issued per card or per account? And should transactions for a card with no cross-reference record be reported as exceptions instead of being dropped silently? (Card statements business owner) On ASGD-BR-010.
- DEF-100: Is this intended? The HTML name and address lines are built with STRING ... DELIMITED BY ' ' (two spaces), so a customer with a blank middle name (which leaves a double space in the built name) appears in HTML with only the first name. The balance field also drops the leading digit of balances of 1,000,000,000 or more (S9(10)V99 moved into 9(9).99-). (Subject-matter expert) On ASGD-BR-015, ASGD-BR-017, ASGD-BR-012, ASGD-BR-016.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (10 in all).