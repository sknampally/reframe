# Feature specification: Run statement production and write the statement reports

**Feature:** ASGD-C05 · Account Statement Generation and Delivery · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (ASGD-C05)

As a statement operations team, I want the statement job to produce text and HTML statement reports only when its earlier steps succeed, so that statements are generated from complete, correctly prepared data.

Runs statement production as a scheduled job once the transactions have been prepared, and writes the run's statements as a plain-text report and an HTML report. It serves the statement operations team. It must never produce statements from incompletely prepared data, nor leave partial reports behind when production fails.

**Acceptance scenarios:**

1. **Given** load and report-cleanup steps return code: 0, **when** the Card Statement Production processes these inputs, **then** The statement program runs against the four input files. (ASGD-C05-AC-01)
2. **Given** load step return code: 12, **when** the Card Statement Production processes these inputs, **then** No statements are produced. (ASGD-C05-AC-02)
3. **Given** statement step outcome: ends normally, **when** the Card Statement Production processes these inputs, **then** Both the text and the HTML statement reports are kept. (ASGD-C05-AC-03)
4. **Given** statement step outcome: abends, **when** the Card Statement Production processes these inputs, **then** Both new reports are deleted. (ASGD-C05-AC-04)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ASGD-C05-N-01**: The system shall produce statements only when every earlier step of the statement job has succeeded, from the card-grouped transactions, card cross-references, accounts and customers. (restates ASGD-REQ-F-029)
- **ASGD-C05-N-02**: The system shall deliver each run's statements as a plain-text report and an HTML report, kept only when production succeeds and discarded when it fails. (restates ASGD-REQ-F-030)

## Requirements

### Functional requirements

- **ASGD-REQ-F-029** (design note): The system shall produce statements only when every earlier step of the statement job has succeeded, from the card-grouped transactions, card cross-references, accounts and customers. *As built today:* When every earlier step of the statement job ended with return code 0, the system shall run the statement program, reading the transaction-by-card store, the card cross-reference, the account master and the customer master. Rules: ASGD-BR-033.
- **ASGD-REQ-F-030** (design note): The system shall deliver each run's statements as a plain-text report and an HTML report, kept only when production succeeds and discarded when it fails. *As built today:* The system shall write the statements to a new plain-text report of 80-byte records and a new HTML report of 100-byte records, both cataloged when the step succeeds and deleted when it fails. Rules: ASGD-BR-034.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ASGD-BR-033 | Produce text and HTML card statements | design note | WHEN every earlier step of the statement job ended with return code 0, THE Card Statement Production SHALL run the statement program (CBSTM03A). It reads the transaction-by-card store, the card cross-reference, the account master and the customer master. | medium | app/jcl/CREASTMT.JCL:79-96, app/jcl/CREASTMT.JCL:66-75 |
| ASGD-BR-034 | Produce text and HTML card statements | design note | THE Card Statement Production SHALL write the statements to a new plain-text report (AWS.M2.CARDDEMO.STATEMNT.PS) of 80-byte records and a new HTML report (AWS.M2.CARDDEMO.STATEMNT.HTML) of 100-byte records. Both reports are cataloged when the step succeeds and deleted when it fails. | medium | app/jcl/CREASTMT.JCL:79-96, app/jcl/CREASTMT.JCL:66-75 |

### Key entities

None found in the source.

### Needs clarification

- SME-038: How should customer names and addresses appear on card statements? Today the text statement cuts each name and address part at the first space, and the HTML statement cuts at the first double space, so multi-word names and cities are shortened. Is that acceptable, should the two formats match, and should the bank's name and address be configurable rather than fixed in the program? (Card statements business owner) On ASGD-BR-034.
- SME-039: What must the HTML statement show after the list of transactions, such as a total line or a footer? (Card statements business owner) On ASGD-BR-034.
- SME-040: What is the most cards, and the most transactions per card, that a statement run must handle, and what should happen when a run goes over those limits? (Batch operations / architecture) On ASGD-BR-034.
- SME-041: What should a statement contain for a card that has no transactions, and what should happen when the customer or account for a card cannot be found? (Card statements business owner) On ASGD-BR-034.

### Decision table gaps

None.
