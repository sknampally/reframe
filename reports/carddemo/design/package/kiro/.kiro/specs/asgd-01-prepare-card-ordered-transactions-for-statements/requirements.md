# Requirements: Prepare card-ordered transactions for statements (ASGD-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of ASGD-C03 List the card's transactions and total expenses.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

Transaction Processing · Account Statement Generation and Delivery · runs as scheduled job · risk high

## Introduction

Before statements are produced, gathers every transaction and groups it by card, in card number then transaction ID order, so each card's statement can be built from its own transactions. It serves the statement run, not a person directly. It must never drop a transaction, put one under the wrong card, or let statements start before the grouping is complete.

**User story:** As a statement operations team, I want all transactions sorted, stored and grouped by card before statements are produced, so that each card's statement can list that card's transactions in order.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ASGD-C01-N-01**: The system shall make each card's statement list only that card's transactions, in transaction order, so that no transaction is missed or shown under another card. (restates ASGD-REQ-F-001, ASGD-REQ-F-002, ASGD-REQ-F-003, ASGD-REQ-F-005, ASGD-REQ-F-006, ASGD-REQ-F-007)
- **ASGD-C01-N-02**: The system shall produce statements only after all of the run's transactions have been gathered by card and the card, customer and account details are available. (restates ASGD-REQ-F-004)
- **ASGD-C01-N-03**: The system shall include every transaction of every card in the statement run, without the legacy unchecked ceiling of 51 cards and 10 transactions per card silently losing or corrupting transactions. (restates ASGD-REQ-N-001)

## Requirements

### Requirement 1: ASGD-REQ-F-001 (design note)

**Business need (ASGD-C01-N-01):** The system shall make each card's statement list only that card's transactions, in transaction order, so that no transaction is missed or shown under another card.

**As built today:** The system shall sort every transaction in the transaction master by card number and then by transaction ID, both ascending.

#### Acceptance criteria

1. The system shall sort every transaction in the transaction master by card number and then by transaction ID, both ascending. (rules ASGD-BR-001)
2. GIVEN transaction 1: card 4111000000000002, ID 0000000000000005; transaction 2: card 4111000000000001, ID 0000000000000009; transaction 3: card 4111000000000001, ID 0000000000000003 WHEN the Card Statement Production processes these inputs THEN The work file holds them in the order 3, 2, 1. (ASGD-C01-AC-01; ASGD-BR-001)

### Requirement 2: ASGD-REQ-F-002 (design note)

**Business need (ASGD-C01-N-01):** The system shall make each card's statement list only that card's transactions, in transaction order, so that no transaction is missed or shown under another card.

**As built today:** The system shall write each sorted transaction to a new card-ordered work file of fixed 350-byte records, each starting with the card number followed by the transaction ID and the other transaction details, cataloged when the step succeeds and deleted when it fails.

#### Acceptance criteria

1. The system shall write each sorted transaction to a new card-ordered work file of fixed 350-byte records, each starting with the card number followed by the transaction ID and the other transaction details, cataloged when the step succeeds and deleted when it fails. (rules ASGD-BR-002)
2. GIVEN Transactions 0000000000000002 and 0000000000000001 for card 4111111111111111 and transaction 0000000000000003 for card 4000000000000002, sorted by card number then transaction ID WHEN The preparation step writes the card-ordered transactions and succeeds THEN The card-ordered set is kept and holds three entries in the order 4000000000000002/0000000000000003, 4111111111111111/0000000000000001, 4111111111111111/0000000000000002, each carrying the card number, then the transaction ID, then the other transaction details (ASGD-C01-AC-09; ASGD-BR-002)
3. GIVEN The preparation step has started writing the card-ordered transactions WHEN The step fails THEN No card-ordered set from that step is kept (ASGD-C01-AC-10; ASGD-BR-002)

### Requirement 3: ASGD-REQ-F-003 (design note)

**Business need (ASGD-C01-N-01):** The system shall make each card's statement list only that card's transactions, in transaction order, so that no transaction is missed or shown under another card.

**As built today:** When every earlier step of the statement job ended with return code 0, the system shall copy all records of the card-ordered work file into the transaction-by-card store keyed by card number plus transaction ID, and otherwise shall skip the load.

#### Acceptance criteria

1. When every earlier step of the statement job ended with return code 0, the system shall copy all records of the card-ordered work file into the transaction-by-card store keyed by card number plus transaction ID, and otherwise shall skip the load. (rules ASGD-BR-003)
2. GIVEN store setup step return code: 0; sort step return code: 0 WHEN the Card Statement Production processes these inputs THEN All work-file records are loaded into the keyed store. (ASGD-C01-AC-02; ASGD-BR-003)
3. GIVEN sort step return code: 16 WHEN the Card Statement Production processes these inputs THEN The load step is skipped. (ASGD-C01-AC-03; ASGD-BR-003)

### Requirement 4: ASGD-REQ-F-004 (design note)

**Business need (ASGD-C01-N-02):** The system shall produce statements only after all of the run's transactions have been gathered by card and the card, customer and account details are available.

**As built today:** The system shall run the statement stages in this order: open and load the whole transaction file into memory, then open the cross-reference, customer and account files, and only then produce the statements.

#### Acceptance criteria

1. The system shall run the statement stages in this order: open and load the whole transaction file into memory, then open the cross-reference, customer and account files, and only then produce the statements. (rules ASGD-BR-004)
2. GIVEN starting stage: 'TRNXFILE' WHEN the statement batch processes these inputs THEN Stages run 'TRNXFILE', 'READTRNX', 'XREFFILE', 'CUSTFILE', 'ACCTFILE', then statement production. (ASGD-C01-AC-04; ASGD-BR-004)

### Requirement 5: ASGD-REQ-F-005 (design note)

**Business need (ASGD-C01-N-01):** The system shall make each card's statement list only that card's transactions, in transaction order, so that no transaction is missed or shown under another card.

**As built today:** While loading the card-and-transaction-sorted transaction file, the system shall add a transaction for the same card as the previous one to that card's group and count, and start a new group with a count of 1 for a different card after saving the previous card's count.

#### Acceptance criteria

1. While loading the card-and-transaction-sorted transaction file, the system shall add a transaction for the same card as the previous one to that card's group and count, and start a new group with a count of 1 for a different card after saving the previous card's count. (rules ASGD-BR-005)
2. GIVEN transaction file in order: 3 transactions for card A, then 2 for card B WHEN the statement batch processes these inputs THEN Card slot 1 holds card A with count 3 and card slot 2 holds card B with count 2. (ASGD-C01-AC-05; ASGD-BR-005)

### Requirement 6: ASGD-REQ-F-006 (design note)

**Business need (ASGD-C01-N-01):** The system shall make each card's statement list only that card's transactions, in transaction order, so that no transaction is missed or shown under another card.

**As built today:** When the transaction file reaches end of file, the system shall save the last card's transaction count and move on to opening the cross-reference file.

#### Acceptance criteria

1. When the transaction file reaches end of file, the system shall save the last card's transaction count and move on to opening the cross-reference file. (rules ASGD-BR-006)
2. GIVEN The card-ordered transactions end with two transactions for card 4111111111111111 WHEN The end of the transactions is reached THEN Card 4111111111111111 is recorded with a transaction count of 2 and the run moves on to reading the card cross-reference (ASGD-C01-AC-11; ASGD-BR-006)

### Requirement 7: ASGD-REQ-N-001 (design note)

**Business need (ASGD-C01-N-03):** The system shall include every transaction of every card in the statement run, without the legacy unchecked ceiling of 51 cards and 10 transactions per card silently losing or corrupting transactions.

**As built today:** The system shall hold the loaded transactions in a fixed in-memory table of at most 51 cards with at most 10 transactions per card, without checking either limit.

#### Acceptance criteria

1. The system shall hold the loaded transactions in a fixed in-memory table of at most 51 cards with at most 10 transactions per card, without checking either limit. (rules ASGD-BR-007)
2. GIVEN cards with transactions: 40; most transactions on one card: 8 WHEN the statement batch processes these inputs THEN All transactions fit in the table and appear on statements. (ASGD-C01-AC-06; ASGD-BR-007)
3. GIVEN transactions on one card: 12 WHEN the statement batch processes these inputs THEN The program does not stop or warn; the 11th and 12th go beyond the card's 10 slots, with unpredictable results. (ASGD-C01-AC-07; ASGD-BR-007)

### Requirement 8: ASGD-REQ-F-007 (design note)

**Business need (ASGD-C01-N-01):** The system shall make each card's statement list only that card's transactions, in transaction order, so that no transaction is missed or shown under another card.

**As built today:** When searching the loaded transactions for a statement's card, the system shall stop at the first loaded card number greater than the statement's card number, relying on transactions being sorted by card number and transaction ID first.

#### Acceptance criteria

1. When searching the loaded transactions for a statement's card, the system shall stop at the first loaded card number greater than the statement's card number, relying on transactions being sorted by card number and transaction ID first. (rules ASGD-BR-008)
2. GIVEN loaded cards in order: 4111111111111111, 4222222222222222, 4333333333333333; statement card: 4222222222222222 WHEN the statement batch processes these inputs THEN The search lists the 4222222222222222 transactions and stops on reaching 4333333333333333. (ASGD-C01-AC-08; ASGD-BR-008)
