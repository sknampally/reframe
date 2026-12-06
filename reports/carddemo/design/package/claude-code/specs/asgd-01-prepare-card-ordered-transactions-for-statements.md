# Prepare card-ordered transactions for statements (ASGD-C01)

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
| ASGD-BR-001 | Sort transactions by card and transaction | design note | THE Card Statement Production SHALL sort every transaction in the transaction master (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS) by card number and then by transaction ID, both ascending. | medium | app/jcl/CREASTMT.JCL:44-55, app/cpy/CVTRA05Y.cpy:5-18, app/cpy/COSTM01.CPY:20-36 |
| ASGD-BR-002 | Sort transactions by card and transaction | design note | THE Card Statement Production SHALL write each sorted transaction to a new card-ordered work file (AWS.M2.CARDDEMO.TRXFL.SEQ) of fixed 350-byte records. Each record starts with the card number, followed by the transaction ID and the other transaction details. The file is cataloged when the step succeeds and deleted when it fails. | medium | app/jcl/CREASTMT.JCL:44-55, app/cpy/CVTRA05Y.cpy:5-18, app/cpy/COSTM01.CPY:20-36 |
| ASGD-BR-003 | Load card-keyed transaction store | design note | WHEN every earlier step of the statement job ended with return code 0, THE Card Statement Production SHALL copy all records of the card-ordered work file (AWS.M2.CARDDEMO.TRXFL.SEQ) into the transaction-by-card store (AWS.M2.CARDDEMO.TRXFL.VSAM.KSDS), keyed by card number plus transaction ID. Otherwise it SHALL skip the load. | medium | app/jcl/CREASTMT.JCL:56-61, app/jcl/CREASTMT.JCL:22-39 |
| ASGD-BR-004 | Batch processing sequence: load transactions, then open reference files, then produce statements | design note | THE statement batch SHALL run its stages in this order: open and load the whole transaction file into memory, then open the cross-reference, customer and account files, and only then produce the statements. | medium | app/cbl/CBSTM03A.CBL:67, app/cbl/CBSTM03A.CBL:296-314, app/cbl/CBSTM03A.CBL:760, app/cbl/CBSTM03A.CBL:779 |
| ASGD-BR-005 | Group transactions by card number | design note | WHILE loading the card-and-transaction-sorted transaction file, THE statement batch SHALL group transactions by card number: a transaction for the same card as the previous one is added to that card's slot and count, and a different card starts a new slot with a count of 1 after saving the previous card's count. | high | app/cbl/CBSTM03A.CBL:818-853, app/cbl/CBSTM03A.CBL:730-761, app/cbl/CBSTM03A.CBL:224-233 |
| ASGD-BR-006 | Finalize last card count after loading | design note | WHEN the transaction file reaches end of file, THE statement batch SHALL save the last card's transaction count and move on to opening the cross-reference file. | high | app/cbl/CBSTM03A.CBL:818-853, app/cbl/CBSTM03A.CBL:730-761, app/cbl/CBSTM03A.CBL:224-233 |
| ASGD-BR-007 | Transactions are grouped by card in a fixed-size in-memory table (51 cards x 10 transactions) | design note | THE statement batch SHALL hold the loaded transactions in a fixed in-memory table of at most 51 cards with at most 10 transactions per card (WS-CARD-TBL OCCURS 51, WS-TRAN-TBL OCCURS 10), without checking either limit. | high | app/cbl/CBSTM03A.CBL:818-853, app/cbl/CBSTM03A.CBL:730-761, app/cbl/CBSTM03A.CBL:224-233 |
| ASGD-BR-008 | List the card's transactions on the statement | design note | WHEN searching the loaded transactions for a statement's card, THE statement batch SHALL stop at the first loaded card number greater than the statement's card number, relying on transactions being sorted by card number (the job sorts them by card and transaction ID first). | high | app/cbl/CBSTM03A.CBL:316-329, app/cbl/CBSTM03A.CBL:416-437, app/cbl/CBSTM03A.CBL:458-503, app/cbl/CBSTM03A.CBL:345-366 |

### Worked examples

- ASGD-BR-001: transaction 1 = card 4111000000000002, ID 0000000000000005; transaction 2 = card 4111000000000001, ID 0000000000000009; transaction 3 = card 4111000000000001, ID 0000000000000003 → The work file holds them in the order 3, 2, 1.
- ASGD-BR-003: store setup step return code = 0; sort step return code = 0 → All work-file records are loaded into the keyed store.
- ASGD-BR-003: sort step return code = 16 → The load step is skipped.
- ASGD-BR-004: starting stage = 'TRNXFILE' → Stages run 'TRNXFILE', 'READTRNX', 'XREFFILE', 'CUSTFILE', 'ACCTFILE', then statement production.
- ASGD-BR-005: transaction file in order = 3 transactions for card A, then 2 for card B → Card slot 1 holds card A with count 3 and card slot 2 holds card B with count 2.
- ASGD-BR-007: cards with transactions = 40; most transactions on one card = 8 → All transactions fit in the table and appear on statements.
- ASGD-BR-007: transactions on one card = 12 → The program does not stop or warn; the 11th and 12th go beyond the card's 10 slots, with unpredictable results.
- ASGD-BR-008: loaded cards in order = 4111111111111111, 4222222222222222, 4333333333333333; statement card = 4222222222222222 → The search lists the 4222222222222222 transactions and stops on reaching 4333333333333333.

## Decision tables

None.

## Design notes

- ASGD-BR-001: Read the run's transactions ordered by card number then transaction ID, both ascending — an ordered query or index on (card number, transaction ID) rather than a separate sort step.
- ASGD-BR-002: Any intermediate card-ordered extract must be written atomically: kept only when the preparation step succeeds, discarded on failure; no fixed-length record layout is needed.
- ASGD-BR-003: Transactions must be retrievable by card number plus transaction ID (a composite key or index); populate any such store only when every earlier step of the statement job succeeded, otherwise skip it.
- ASGD-BR-004: The scheduled statement job runs its stages in sequence: gather the transactions by card, then open card, customer and account data, then generate statements; a stage starts only after the previous one completes.
- ASGD-BR-005: Group transactions by card number (e.g. a group-by on the ordered query or a map keyed by card) with a per-card count, rather than control-break slot handling.
- ASGD-BR-006: Ensure the last card's group and count are finalised when the transaction stream ends before moving on to the cross-reference stage.
- ASGD-BR-007: Do not reproduce the fixed 51-card by 10-transaction table; use unbounded collections or stream per card so no card or transaction is lost or overwritten.
- ASGD-BR-008: Fetch a card's transactions by a keyed lookup on card number (ordered by transaction ID) instead of scanning a sorted in-memory table and stopping at the first greater card number.

## Open questions

- SME-038: How should customer names and addresses appear on card statements? Today the text statement cuts each name and address part at the first space, and the HTML statement cuts at the first double space, so multi-word names and cities are shortened. Is that acceptable, should the two formats match, and should the bank's name and address be configurable rather than fixed in the program? (Card statements business owner) On ASGD-BR-003, ASGD-BR-002, ASGD-BR-008, ASGD-BR-005, ASGD-BR-006.
- SME-039: What must the HTML statement show after the list of transactions, such as a total line or a footer? (Card statements business owner) On ASGD-BR-003, ASGD-BR-002, ASGD-BR-008, ASGD-BR-005, ASGD-BR-006.
- SME-040: What is the most cards, and the most transactions per card, that a statement run must handle, and what should happen when a run goes over those limits? (Batch operations / architecture) On ASGD-BR-003, ASGD-BR-002, ASGD-BR-008, ASGD-BR-005, ASGD-BR-006.
- SME-041: What should a statement contain for a card that has no transactions, and what should happen when the customer or account for a card cannot be found? (Card statements business owner) On ASGD-BR-003, ASGD-BR-002, ASGD-BR-008, ASGD-BR-005, ASGD-BR-006.
- DEF-092: Is this intended? The card table holds only 51 cards of 10 transactions each and nothing checks the slot or transaction count before storing, so a larger transaction file overruns the table instead of being reported. (Subject-matter expert) On ASGD-BR-005, ASGD-BR-006, ASGD-BR-007.
- DEF-115: Is this intended? The output step copies only 50 bytes from position 279. That covers the original timestamp (26 bytes) but only the first 24 bytes of the processed timestamp, so its last 2 digits and the trailing filler are lost and replaced by padding to 350 bytes. (Subject-matter expert) On ASGD-BR-002.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (11 in all).
