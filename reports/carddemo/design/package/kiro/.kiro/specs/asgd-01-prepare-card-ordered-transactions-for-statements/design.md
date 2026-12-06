# Design: Prepare card-ordered transactions for statements (ASGD-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of ASGD-C03 List the card's transactions and total expenses.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

## Overview

Before statements are produced, gathers every transaction and groups it by card, in card number then transaction ID order, so each card's statement can be built from its own transactions. It serves the statement run, not a person directly. It must never drop a transaction, put one under the wrong card, or let statements start before the grouping is complete.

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