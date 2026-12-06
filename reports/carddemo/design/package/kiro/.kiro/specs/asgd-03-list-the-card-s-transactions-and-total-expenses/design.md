# Design: List the card's transactions and total expenses (ASGD-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds ASGD-C01 Prepare card-ordered transactions for statements**, which only move or prepare data for this capability: their business needs are built here.

## Overview

Lists on each card's statement every transaction made on that card, in transaction order, with its ID, description and amount, and ends the statement with the total of those amounts. It serves cardholders checking what was charged to each card. It must never show another card's transactions on a statement or get the signed total wrong, and a card with no transactions still gets a statement with a total of 0.00.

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
| ASGD-BR-018 | List card transactions and accumulate total | formatting | WHEN a statement is produced for a card, THE statement SHALL list one line per transaction loaded for that card number, in transaction ID order, showing the transaction ID, the first 49 characters of the description and the amount after '$' with a trailing minus when negative, in both the text and HTML statements. | high | app/cbl/CBSTM03A.CBL:416-456, app/cbl/CBSTM03A.CBL:675-723, app/cbl/CBSTM03A.CBL:132-146, app/cbl/CBSTM03A.CBL:324-326 |
| ASGD-BR-019 | List the card's transactions on the statement | business rule | FOR each card statement, THE statement batch SHALL list only the transactions loaded for that card number and end the statement with a total equal to the sum of those transaction amounts, starting from zero for each card. | high | app/cbl/CBSTM03A.CBL:316-329, app/cbl/CBSTM03A.CBL:416-437, app/cbl/CBSTM03A.CBL:458-503, app/cbl/CBSTM03A.CBL:345-366 |
| ASGD-BR-020 | Write one transaction row | formatting | FOR each transaction listed on a card's statement, THE statement batch SHALL write one row showing the transaction ID, the transaction description and the amount, to both the text statement and the HTML statement. | medium | app/cbl/CBSTM03A.CBL:675-723, app/cbl/CBSTM03A.CBL:428 |
| ASGD-BR-021 | List card transactions and accumulate total | business rule | THE statement total SHALL be the signed sum of the amounts of all transactions listed for the card, starting from zero for each card statement. | high | app/cbl/CBSTM03A.CBL:416-456, app/cbl/CBSTM03A.CBL:675-723, app/cbl/CBSTM03A.CBL:132-146, app/cbl/CBSTM03A.CBL:324-326 |
| ASGD-BR-022 | Write total expenses and statement end | formatting | WHEN all transactions for the card have been listed, THE text statement SHALL write a separator line, the 'Total EXP:' line with the total after '$', and the 'END OF STATEMENT' banner, and THE HTML statement SHALL write 'End of Statement' and close the page. | high | app/cbl/CBSTM03A.CBL:416-456, app/cbl/CBSTM03A.CBL:675-723, app/cbl/CBSTM03A.CBL:132-146, app/cbl/CBSTM03A.CBL:324-326 |

### Worked examples

- ASGD-BR-019: card = 4111111111111111; its transactions = 25.00 and 75.50; other card's transaction on same account = 10.00 → The statement lists the 25.00 and 75.50 transactions and shows a total of 100.50.
- ASGD-BR-019: card = 4333333333333333; its transactions = none → The statement is still produced, with no transaction rows and a total of 0.00.
- ASGD-BR-020: transaction ID = 0000000000000123; description = Grocery purchase; amount = 45.20 → The text statement and the HTML statement each get a row with 0000000000000123, Grocery purchase and 45.20.
- ASGD-BR-021: Transactions for card 4111111111111111 = 120.50, 35.25, -20.00 → Total is 135.75.
- ASGD-BR-021: Transactions for card = none → Statement is still produced, with a total of .00.

## Decision tables

None.

## Design notes

None.

## Open questions

- SME-038: How should customer names and addresses appear on card statements? Today the text statement cuts each name and address part at the first space, and the HTML statement cuts at the first double space, so multi-word names and cities are shortened. Is that acceptable, should the two formats match, and should the bank's name and address be configurable rather than fixed in the program? (Card statements business owner) On ASGD-BR-020, ASGD-BR-018, ASGD-BR-021, ASGD-BR-022, ASGD-BR-019.
- SME-039: What must the HTML statement show after the list of transactions, such as a total line or a footer? (Card statements business owner) On ASGD-BR-020, ASGD-BR-018, ASGD-BR-021, ASGD-BR-022, ASGD-BR-019.
- SME-040: What is the most cards, and the most transactions per card, that a statement run must handle, and what should happen when a run goes over those limits? (Batch operations / architecture) On ASGD-BR-020, ASGD-BR-018, ASGD-BR-021, ASGD-BR-022, ASGD-BR-019.
- SME-041: What should a statement contain for a card that has no transactions, and what should happen when the customer or account for a card cannot be found? (Card statements business owner) On ASGD-BR-020, ASGD-BR-018, ASGD-BR-021, ASGD-BR-022, ASGD-BR-019.
- SME-042: Should statements be issued per card or per account? And should transactions for a card with no cross-reference record be reported as exceptions instead of being dropped silently? (Card statements business owner) On ASGD-BR-019.
- DEF-002: Is this intended? Transactions are held in a fixed table of 51 cards by 10 transactions with no bounds check, so an 11th transaction for a card or a 52nd card overwrites other storage and the statement lines and total for affected cards are wrong. (Subject-matter expert) On ASGD-BR-018, ASGD-BR-021, ASGD-BR-022.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (7 in all).