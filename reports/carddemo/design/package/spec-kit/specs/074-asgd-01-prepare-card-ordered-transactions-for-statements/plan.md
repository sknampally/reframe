# Implementation plan: Prepare card-ordered transactions for statements (ASGD-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of ASGD-C03 List the card's transactions and total expenses.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as scheduled job.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

No screens: it runs as scheduled job.

## Data model

- COSTM01 (working storage of CBSTM03A): see data-contracts.md.
- CUSTREC (working storage of CBSTM03A): see data-contracts.md.
- CVACT01Y (working storage of CBSTM03A): see data-contracts.md.
- CVACT03Y (working storage of CBSTM03A): see data-contracts.md.

## Design notes

- ASGD-BR-001: Read the run's transactions ordered by card number then transaction ID, both ascending — an ordered query or index on (card number, transaction ID) rather than a separate sort step.
- ASGD-BR-002: Any intermediate card-ordered extract must be written atomically: kept only when the preparation step succeeds, discarded on failure; no fixed-length record layout is needed.
- ASGD-BR-003: Transactions must be retrievable by card number plus transaction ID (a composite key or index); populate any such store only when every earlier step of the statement job succeeded, otherwise skip it.
- ASGD-BR-004: The scheduled statement job runs its stages in sequence: gather the transactions by card, then open card, customer and account data, then generate statements; a stage starts only after the previous one completes.
- ASGD-BR-005: Group transactions by card number (e.g. a group-by on the ordered query or a map keyed by card) with a per-card count, rather than control-break slot handling.
- ASGD-BR-006: Ensure the last card's group and count are finalised when the transaction stream ends before moving on to the cross-reference stage.
- ASGD-BR-007: Do not reproduce the fixed 51-card by 10-transaction table; use unbounded collections or stream per card so no card or transaction is lost or overwritten.
- ASGD-BR-008: Fetch a card's transactions by a keyed lookup on card number (ordered by transaction ID) instead of scanning a sorted in-memory table and stopping at the first greater card number.

## Decision tables

None.
