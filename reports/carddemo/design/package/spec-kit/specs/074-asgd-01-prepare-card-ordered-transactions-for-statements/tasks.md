# Tasks: Prepare card-ordered transactions for statements (ASGD-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of ASGD-C03 List the card's transactions and total expenses.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

**Order of replacement:** 99 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] ASGD-C01-T1 [data] Within ASGD-C03 List the card's transactions and total expenses: model the data the capability reads and writes. Requirements: ASGD-REQ-F-001, ASGD-REQ-F-002, ASGD-REQ-F-003, ASGD-REQ-F-004, ASGD-REQ-F-005, ASGD-REQ-F-006, ASGD-REQ-N-001, ASGD-REQ-F-007.
  - Build this inside ASGD-C03 List the card's transactions and total expenses, not as a step of its own: this capability only moves or prepares data for it.
  - Working records it passes or builds: COSTM01, CUSTREC, CVACT01Y, CVACT03Y.
- [ ] ASGD-C01-T2 [api] Within ASGD-C03 List the card's transactions and total expenses: build the scheduled job. Requirements: ASGD-REQ-F-001, ASGD-REQ-F-002, ASGD-REQ-F-003, ASGD-REQ-F-004, ASGD-REQ-F-005, ASGD-REQ-F-006, ASGD-REQ-N-001, ASGD-REQ-F-007. Rules: ASGD-BR-001, ASGD-BR-002, ASGD-BR-003, ASGD-BR-004, ASGD-BR-005, ASGD-BR-006, ASGD-BR-007, ASGD-BR-008. After: ASGD-C01-T1.
  - Build this inside ASGD-C03 List the card's transactions and total expenses, not as a step of its own: this capability only moves or prepares data for it.
  - ASGD-BR-001: Read the run's transactions ordered by card number then transaction ID, both ascending — an ordered query or index on (card number, transaction ID) rather than a separate sort step.
  - ASGD-BR-002: Any intermediate card-ordered extract must be written atomically: kept only when the preparation step succeeds, discarded on failure; no fixed-length record layout is needed.
  - ASGD-BR-003: Transactions must be retrievable by card number plus transaction ID (a composite key or index); populate any such store only when every earlier step of the statement job succeeded, otherwise skip it.
  - ASGD-BR-004: The scheduled statement job runs its stages in sequence: gather the transactions by card, then open card, customer and account data, then generate statements; a stage starts only after the previous one completes.
  - ASGD-BR-005: Group transactions by card number (e.g. a group-by on the ordered query or a map keyed by card) with a per-card count, rather than control-break slot handling.
  - ASGD-BR-006: Ensure the last card's group and count are finalised when the transaction stream ends before moving on to the cross-reference stage.
  - ASGD-BR-007: Do not reproduce the fixed 51-card by 10-transaction table; use unbounded collections or stream per card so no card or transaction is lost or overwritten.
  - ASGD-BR-008: Fetch a card's transactions by a keyed lookup on card number (ordered by transaction ID) instead of scanning a sorted in-memory table and stopping at the first greater card number.
- [ ] ASGD-C01-T3 [test-generation] Within ASGD-C03 List the card's transactions and total expenses: write a test for every acceptance criterion. Requirements: ASGD-REQ-F-001, ASGD-REQ-F-002, ASGD-REQ-F-003, ASGD-REQ-F-004, ASGD-REQ-F-005, ASGD-REQ-F-006, ASGD-REQ-N-001, ASGD-REQ-F-007. Criteria: ASGD-C01-AC-01, ASGD-C01-AC-02, ASGD-C01-AC-03, ASGD-C01-AC-04, ASGD-C01-AC-05, ASGD-C01-AC-06, ASGD-C01-AC-07, ASGD-C01-AC-08, ASGD-C01-AC-09, ASGD-C01-AC-10, ASGD-C01-AC-11. After: ASGD-C01-T1, ASGD-C01-T2.
  - Build this inside ASGD-C03 List the card's transactions and total expenses, not as a step of its own: this capability only moves or prepares data for it.
  - 11 acceptance criteria, each a test named by its ID.
- [ ] ASGD-C01-T4 [compliance] Within ASGD-C03 List the card's transactions and total expenses: review the handling of card data, money. Requirements: ASGD-REQ-F-001, ASGD-REQ-F-002, ASGD-REQ-F-003, ASGD-REQ-F-004, ASGD-REQ-F-005, ASGD-REQ-F-006, ASGD-REQ-N-001, ASGD-REQ-F-007. After: ASGD-C01-T1, ASGD-C01-T2.
  - Build this inside ASGD-C03 List the card's transactions and total expenses, not as a step of its own: this capability only moves or prepares data for it.
  - Check storage, logs, screens and audit against the rules.
