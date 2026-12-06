# Requirements: Report export statistics (MDLBM-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Master Data Loading and Branch Migration · runs as scheduled job · risk high

## Introduction

Reports how many customers, accounts, cross-references, transactions and cards the export actually wrote, and their total. Migration operators use it to reconcile the export against the source data. Counts must never include a record that was not written successfully.

**User story:** As a branch migration operator, I want per-entity and total counts of records actually exported, so that I can reconcile the export against the source data.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **MDLBM-C07-N-01**: When an export completes without error, the system shall report the number of customers, accounts, cross-references, transactions and cards exported, and 'CBEXPORT: Total Records Exported: ' with their sum, each as a nine-digit zero-padded count. (restates MDLBM-REQ-F-024)
- **MDLBM-C07-N-02**: Export counts shall include only records actually written, and each entity's count shall be reported as soon as that entity's export ends. (restates MDLBM-REQ-F-025)

## Requirements

### Requirement 1: MDLBM-REQ-F-024 (formatting)

**Business need (MDLBM-C07-N-01):** When an export completes without error, the system shall report the number of customers, accounts, cross-references, transactions and cards exported, and 'CBEXPORT: Total Records Exported: ' with their sum, each as a nine-digit zero-padded count.

**As built today:** When the export finishes without error, the system shall report in the job output the number of customers, accounts, cross-references, transactions and cards exported and 'CBEXPORT: Total Records Exported: ' with their sum, each as a nine-digit zero-padded count.

#### Acceptance criteria

1. When the export finishes without error, the system shall report in the job output the number of customers, accounts, cross-references, transactions and cards exported and 'CBEXPORT: Total Records Exported: ' with their sum, each as a nine-digit zero-padded count. (rules MDLBM-BR-024)
2. GIVEN the data holds 3 customers, 4 accounts, 5 cross-references, 10 transactions and 5 cards, and all can be read and written WHEN the export finishes without error THEN the log reports customers 000000003, accounts 000000004, cross-references 000000005, transactions 000000010, cards 000000005 and 'CBEXPORT: Total Records Exported: 000000027' (MDLBM-C07-AC-01; MDLBM-BR-024)

### Requirement 2: MDLBM-REQ-F-025 (side effect)

**Business need (MDLBM-C07-N-02):** Export counts shall include only records actually written, and each entity's count shall be reported as soon as that entity's export ends.

**As built today:** The system shall count an export record only after it has been written successfully, and shall show each entity's count as soon as that entity's export ends.

#### Acceptance criteria

1. The system shall count an export record only after it has been written successfully, and shall show each entity's count as soon as that entity's export ends. (rules MDLBM-BR-025)
2. GIVEN all 3 customers have been exported and the write of the 2nd account fails WHEN the export stops THEN the log already shows the customer count 000000003, which was reported when the customer export ended, and no count includes the account whose write failed (MDLBM-C07-AC-02; MDLBM-BR-025)
