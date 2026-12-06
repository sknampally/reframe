# Requirements: List the card's transactions and total expenses (ASGD-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds ASGD-C01 Prepare card-ordered transactions for statements**, which only move or prepare data for this capability: their business needs are built here.

Transaction Processing · Account Statement Generation and Delivery · runs as scheduled job · risk high

## Introduction

Lists on each card's statement every transaction made on that card, in transaction order, with its ID, description and amount, and ends the statement with the total of those amounts. It serves cardholders checking what was charged to each card. It must never show another card's transactions on a statement or get the signed total wrong, and a card with no transactions still gets a statement with a total of 0.00.

**User story:** As a cardholder, I want my statement to list each transaction on the card and the total of those amounts, so that I can check what was charged to the card.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ASGD-C03-N-01**: The system shall list on each card's statement, in both its text and HTML forms, only that card's transactions, one line each in transaction ID order. (restates ASGD-REQ-F-017)
- **ASGD-C03-N-02**: The system shall show on each transaction line the transaction ID, the first 49 characters of the description and the amount after '$' with a trailing minus when negative. (restates ASGD-REQ-F-018)
- **ASGD-C03-N-03**: The system shall total each statement as the signed sum of the amounts of the card's listed transactions, starting from zero for each card. (restates ASGD-REQ-F-019)
- **ASGD-C03-N-04**: The system shall close every text statement with a separator line, the 'Total EXP:' line with the total after '$' and the 'END OF STATEMENT' banner, and every HTML statement with 'End of Statement'. (restates ASGD-REQ-F-020, ASGD-REQ-F-021)

## Requirements

### Requirement 1: ASGD-REQ-F-017 (business rule)

**Business need (ASGD-C03-N-01):** The system shall list on each card's statement, in both its text and HTML forms, only that card's transactions, one line each in transaction ID order.

**As built today:** When a statement is produced for a card, the system shall list only the transactions loaded for that card number, one line per transaction in transaction ID order, in both the text and HTML statements.

#### Acceptance criteria

1. When a statement is produced for a card, the system shall list only the transactions loaded for that card number, one line per transaction in transaction ID order, in both the text and HTML statements. (rules ASGD-BR-018, ASGD-BR-019, ASGD-BR-020)
2. GIVEN card: 4111111111111111; its transactions: 25.00 and 75.50; other card's transaction on same account: 10.00 WHEN the statement batch processes these inputs THEN The statement lists the 25.00 and 75.50 transactions and shows a total of 100.50. (ASGD-C03-AC-01; ASGD-BR-019)
3. GIVEN card: 4333333333333333; its transactions: none WHEN the statement batch processes these inputs THEN The statement is still produced, with no transaction rows and a total of 0.00. (ASGD-C03-AC-02; ASGD-BR-019)
4. GIVEN transaction ID: 0000000000000123; description: Grocery purchase; amount: 45.20 WHEN the statement batch processes these inputs THEN The text statement and the HTML statement each get a row with 0000000000000123, Grocery purchase and 45.20. (ASGD-C03-AC-03; ASGD-BR-020)

### Requirement 2: ASGD-REQ-F-018 (formatting)

**Business need (ASGD-C03-N-02):** The system shall show on each transaction line the transaction ID, the first 49 characters of the description and the amount after '$' with a trailing minus when negative.

**As built today:** The system shall show on each transaction line the transaction ID, the first 49 characters of the transaction description and the amount after '$' with a trailing minus when negative.

#### Acceptance criteria

1. The system shall show on each transaction line the transaction ID, the first 49 characters of the transaction description and the amount after '$' with a trailing minus when negative. (rules ASGD-BR-020, ASGD-BR-018)
2. GIVEN transaction ID: 0000000000000123; description: Grocery purchase; amount: 45.20 WHEN the statement batch processes these inputs THEN The text statement and the HTML statement each get a row with 0000000000000123, Grocery purchase and 45.20. (ASGD-C03-AC-03; ASGD-BR-020)

### Requirement 3: ASGD-REQ-F-019 (business rule)

**Business need (ASGD-C03-N-03):** The system shall total each statement as the signed sum of the amounts of the card's listed transactions, starting from zero for each card.

**As built today:** The system shall calculate the statement total as the signed sum of the amounts of all transactions listed for the card, starting from zero for each card statement.

#### Acceptance criteria

1. The system shall calculate the statement total as the signed sum of the amounts of all transactions listed for the card, starting from zero for each card statement. (rules ASGD-BR-021, ASGD-BR-019)
2. GIVEN card: 4111111111111111; its transactions: 25.00 and 75.50; other card's transaction on same account: 10.00 WHEN the statement batch processes these inputs THEN The statement lists the 25.00 and 75.50 transactions and shows a total of 100.50. (ASGD-C03-AC-01; ASGD-BR-019)
3. GIVEN card: 4333333333333333; its transactions: none WHEN the statement batch processes these inputs THEN The statement is still produced, with no transaction rows and a total of 0.00. (ASGD-C03-AC-02; ASGD-BR-019)
4. GIVEN Transactions for card 4111111111111111: 120.50, 35.25, -20.00 WHEN the statement total processes these inputs THEN Total is 135.75. (ASGD-C03-AC-04; ASGD-BR-021)
5. GIVEN Transactions for card: none WHEN the statement total processes these inputs THEN Statement is still produced, with a total of .00. (ASGD-C03-AC-05; ASGD-BR-021)

### Requirement 4: ASGD-REQ-F-020 (formatting)

**Business need (ASGD-C03-N-04):** The system shall close every text statement with a separator line, the 'Total EXP:' line with the total after '$' and the 'END OF STATEMENT' banner, and every HTML statement with 'End of Statement'.

**As built today:** When all transactions for the card have been listed, the system shall write to the text statement a separator line, the 'Total EXP:' line with the total after '$', and the 'END OF STATEMENT' banner.

#### Acceptance criteria

1. When all transactions for the card have been listed, the system shall write to the text statement a separator line, the 'Total EXP:' line with the total after '$', and the 'END OF STATEMENT' banner. (rules ASGD-BR-022)
2. GIVEN Card 4111111111111111 with transactions of 25.00 and 75.50 listed WHEN All transactions for the card have been listed THEN The text statement ends with a separator line, the line 'Total EXP:' with '$' and the total 100.50, and the 'END OF STATEMENT' banner (ASGD-C03-AC-06; ASGD-BR-022)

### Requirement 5: ASGD-REQ-F-021 (formatting)

**Business need (ASGD-C03-N-04):** The system shall close every text statement with a separator line, the 'Total EXP:' line with the total after '$' and the 'END OF STATEMENT' banner, and every HTML statement with 'End of Statement'.

**As built today:** When all transactions for the card have been listed, the system shall write 'End of Statement' to the HTML statement and close the page.

#### Acceptance criteria

1. When all transactions for the card have been listed, the system shall write 'End of Statement' to the HTML statement and close the page. (rules ASGD-BR-022)
2. GIVEN Card 4111111111111111 with its transactions listed on the HTML statement WHEN All transactions for the card have been listed THEN The HTML statement shows 'End of Statement' and the page is closed (ASGD-C03-AC-07; ASGD-BR-022)
