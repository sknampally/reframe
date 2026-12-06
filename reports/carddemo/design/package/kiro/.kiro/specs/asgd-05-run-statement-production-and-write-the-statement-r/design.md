# Design: Run statement production and write the statement reports (ASGD-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Runs statement production as a scheduled job once the transactions have been prepared, and writes the run's statements as a plain-text report and an HTML report. It serves the statement operations team. It must never produce statements from incompletely prepared data, nor leave partial reports behind when production fails.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ASGD-BR-033 | Produce text and HTML card statements | design note | WHEN every earlier step of the statement job ended with return code 0, THE Card Statement Production SHALL run the statement program (CBSTM03A). It reads the transaction-by-card store, the card cross-reference, the account master and the customer master. | medium | app/jcl/CREASTMT.JCL:79-96, app/jcl/CREASTMT.JCL:66-75 |
| ASGD-BR-034 | Produce text and HTML card statements | design note | THE Card Statement Production SHALL write the statements to a new plain-text report (AWS.M2.CARDDEMO.STATEMNT.PS) of 80-byte records and a new HTML report (AWS.M2.CARDDEMO.STATEMNT.HTML) of 100-byte records. Both reports are cataloged when the step succeeds and deleted when it fails. | medium | app/jcl/CREASTMT.JCL:79-96, app/jcl/CREASTMT.JCL:66-75 |

### Worked examples

- ASGD-BR-033: load and report-cleanup steps return code = 0 → The statement program runs against the four input files.
- ASGD-BR-033: load step return code = 12 → No statements are produced.
- ASGD-BR-034: statement step outcome = ends normally → Both the text and the HTML statement reports are kept.
- ASGD-BR-034: statement step outcome = abends → Both new reports are deleted.

## Decision tables

None.

## Design notes

- ASGD-BR-033: A scheduled job step that starts statement generation only after the preparation steps report success, reading transactions by card, card cross-references, accounts and customers.
- ASGD-BR-034: Write the text and HTML statement outputs to new files or objects per run, published atomically on success and removed on failure; the 80- and 100-byte record lengths need not be kept.

## Open questions

- SME-038: How should customer names and addresses appear on card statements? Today the text statement cuts each name and address part at the first space, and the HTML statement cuts at the first double space, so multi-word names and cities are shortened. Is that acceptable, should the two formats match, and should the bank's name and address be configurable rather than fixed in the program? (Card statements business owner) On ASGD-BR-034.
- SME-039: What must the HTML statement show after the list of transactions, such as a total line or a footer? (Card statements business owner) On ASGD-BR-034.
- SME-040: What is the most cards, and the most transactions per card, that a statement run must handle, and what should happen when a run goes over those limits? (Batch operations / architecture) On ASGD-BR-034.
- SME-041: What should a statement contain for a card that has no transactions, and what should happen when the customer or account for a card cannot be found? (Card statements business owner) On ASGD-BR-034.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (4 in all).