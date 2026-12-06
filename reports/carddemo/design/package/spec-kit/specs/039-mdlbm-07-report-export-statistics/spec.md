# Feature specification: Report export statistics

**Feature:** MDLBM-C07 · Master Data Loading and Branch Migration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (MDLBM-C07)

As a branch migration operator, I want per-entity and total counts of records actually exported, so that I can reconcile the export against the source data.

Reports how many customers, accounts, cross-references, transactions and cards the export actually wrote, and their total. Migration operators use it to reconcile the export against the source data. Counts must never include a record that was not written successfully.

**Acceptance scenarios:**

1. **Given** the data holds 3 customers, 4 accounts, 5 cross-references, 10 transactions and 5 cards, and all can be read and written, **when** the export finishes without error, **then** the log reports customers 000000003, accounts 000000004, cross-references 000000005, transactions 000000010, cards 000000005 and 'CBEXPORT: Total Records Exported: 000000027' (MDLBM-C07-AC-01)
2. **Given** all 3 customers have been exported and the write of the 2nd account fails, **when** the export stops, **then** the log already shows the customer count 000000003, which was reported when the customer export ended, and no count includes the account whose write failed (MDLBM-C07-AC-02)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **MDLBM-C07-N-01**: When an export completes without error, the system shall report the number of customers, accounts, cross-references, transactions and cards exported, and 'CBEXPORT: Total Records Exported: ' with their sum, each as a nine-digit zero-padded count. (restates MDLBM-REQ-F-024)
- **MDLBM-C07-N-02**: Export counts shall include only records actually written, and each entity's count shall be reported as soon as that entity's export ends. (restates MDLBM-REQ-F-025)

## Requirements

### Functional requirements

- **MDLBM-REQ-F-024** (formatting): When an export completes without error, the system shall report the number of customers, accounts, cross-references, transactions and cards exported, and 'CBEXPORT: Total Records Exported: ' with their sum, each as a nine-digit zero-padded count. *As built today:* When the export finishes without error, the system shall report in the job output the number of customers, accounts, cross-references, transactions and cards exported and 'CBEXPORT: Total Records Exported: ' with their sum, each as a nine-digit zero-padded count. Rules: MDLBM-BR-024.
- **MDLBM-REQ-F-025** (side effect): Export counts shall include only records actually written, and each entity's count shall be reported as soon as that entity's export ends. *As built today:* The system shall count an export record only after it has been written successfully, and shall show each entity's count as soon as that entity's export ends. Rules: MDLBM-BR-025.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| MDLBM-BR-024 | Export statistics: per-entity counts and grand total | formatting | WHEN the export finishes without error, THE Branch Migration Export SHALL report in the job output the number of customers, accounts, cross-references, transactions and cards exported and 'CBEXPORT: Total Records Exported: ' with their sum, each as a nine-digit zero-padded count. | medium | app/cbl/CBEXPORT.cbl:138-144, app/cbl/CBEXPORT.cbl:254-255, app/cbl/CBEXPORT.cbl:301-310, app/cbl/CBEXPORT.cbl:554-573 |
| MDLBM-BR-025 | Export statistics: per-entity counts and grand total | side effect | THE Branch Migration Export SHALL count a record only after it has been written successfully, and SHALL show each entity's count as soon as that entity's export ends. | medium | app/cbl/CBEXPORT.cbl:138-144, app/cbl/CBEXPORT.cbl:254-255, app/cbl/CBEXPORT.cbl:301-310, app/cbl/CBEXPORT.cbl:554-573 |

### Key entities

- CVACT01Y (file record)
- CVACT02Y (file record)
- CVACT03Y (file record)
- CVCUS01Y (file record)
- CVEXPORT (file record)
- CVTRA05Y (file record)

### Needs clarification

None.

### Decision table gaps

None.
