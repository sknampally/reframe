# Requirements: Run statement production and write the statement reports (ASGD-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Account Statement Generation and Delivery · runs as scheduled job · risk low

## Introduction

Runs statement production as a scheduled job once the transactions have been prepared, and writes the run's statements as a plain-text report and an HTML report. It serves the statement operations team. It must never produce statements from incompletely prepared data, nor leave partial reports behind when production fails.

**User story:** As a statement operations team, I want the statement job to produce text and HTML statement reports only when its earlier steps succeed, so that statements are generated from complete, correctly prepared data.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ASGD-C05-N-01**: The system shall produce statements only when every earlier step of the statement job has succeeded, from the card-grouped transactions, card cross-references, accounts and customers. (restates ASGD-REQ-F-029)
- **ASGD-C05-N-02**: The system shall deliver each run's statements as a plain-text report and an HTML report, kept only when production succeeds and discarded when it fails. (restates ASGD-REQ-F-030)

## Requirements

### Requirement 1: ASGD-REQ-F-029 (design note)

**Business need (ASGD-C05-N-01):** The system shall produce statements only when every earlier step of the statement job has succeeded, from the card-grouped transactions, card cross-references, accounts and customers.

**As built today:** When every earlier step of the statement job ended with return code 0, the system shall run the statement program, reading the transaction-by-card store, the card cross-reference, the account master and the customer master.

#### Acceptance criteria

1. When every earlier step of the statement job ended with return code 0, the system shall run the statement program, reading the transaction-by-card store, the card cross-reference, the account master and the customer master. (rules ASGD-BR-033)
2. GIVEN load and report-cleanup steps return code: 0 WHEN the Card Statement Production processes these inputs THEN The statement program runs against the four input files. (ASGD-C05-AC-01; ASGD-BR-033)
3. GIVEN load step return code: 12 WHEN the Card Statement Production processes these inputs THEN No statements are produced. (ASGD-C05-AC-02; ASGD-BR-033)

### Requirement 2: ASGD-REQ-F-030 (design note)

**Business need (ASGD-C05-N-02):** The system shall deliver each run's statements as a plain-text report and an HTML report, kept only when production succeeds and discarded when it fails.

**As built today:** The system shall write the statements to a new plain-text report of 80-byte records and a new HTML report of 100-byte records, both cataloged when the step succeeds and deleted when it fails.

#### Acceptance criteria

1. The system shall write the statements to a new plain-text report of 80-byte records and a new HTML report of 100-byte records, both cataloged when the step succeeds and deleted when it fails. (rules ASGD-BR-034)
2. GIVEN statement step outcome: ends normally WHEN the Card Statement Production processes these inputs THEN Both the text and the HTML statement reports are kept. (ASGD-C05-AC-03; ASGD-BR-034)
3. GIVEN statement step outcome: abends WHEN the Card Statement Production processes these inputs THEN Both new reports are deleted. (ASGD-C05-AC-04; ASGD-BR-034)
