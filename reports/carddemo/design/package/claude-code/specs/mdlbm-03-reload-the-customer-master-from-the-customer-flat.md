# Reload the customer master from the customer flat file (MDLBM-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Master Data Loading and Branch Migration · runs as scheduled job · risk medium

## Introduction

Rebuilds the customer store from a supplied customer file while online access to customer data is paused, then resumes access. Data administrators use it to refresh or seed customer data. It must never let users work against a partly loaded customer store, and must hold exactly the customers in the file.

**User story:** As a data administrator, I want the keyed customer master rebuilt from the customer flat file while the online customer file is closed, so that the online region uses a complete, freshly loaded customer store.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **MDLBM-C03-N-01**: The system shall be able to replace the whole customer store with exactly the customers in a supplied customer file, starting from an empty store whether or not one existed before, with each customer found by its 9-character customer key. (restates MDLBM-REQ-F-005)
- **MDLBM-C03-N-02**: The system shall pause online access to customer data while the customer store is being reloaded and resume it once the load completes. (restates MDLBM-REQ-F-006)

## Requirements

### Requirement 1: MDLBM-REQ-F-005 (design note)

**Business need (MDLBM-C03-N-01):** The system shall be able to replace the whole customer store with exactly the customers in a supplied customer file, starting from an empty store whether or not one existed before, with each customer found by its 9-character customer key.

**As built today:** When the customer file rebuild job (CUSTFILE) runs, the system shall delete the keyed customer master (AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS) if it exists, define it again empty with a 9-byte key and 500-byte records, and copy every record from the customer flat file (AWS.M2.CARDDEMO.CUSTDATA.PS) into it.

#### Acceptance criteria

1. When the customer file rebuild job (CUSTFILE) runs, the system shall delete the keyed customer master (AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS) if it exists, define it again empty with a 9-byte key and 500-byte records, and copy every record from the customer flat file (AWS.M2.CARDDEMO.CUSTDATA.PS) into it. (rules MDLBM-BR-005)
2. GIVEN Customer flat file: 1,000 customer records; Existing customer master: present with older data WHEN the job processes these inputs THEN The old master is deleted, a new empty one is defined, and it ends holding the 1,000 records from the flat file. (MDLBM-C03-AC-01; MDLBM-BR-005)
3. GIVEN Existing customer master: not present WHEN the job processes these inputs THEN The failed delete is ignored (return code reset to 0), and the master is defined and loaded. (MDLBM-C03-AC-02; MDLBM-BR-005)

### Requirement 2: MDLBM-REQ-F-006 (design note)

**Business need (MDLBM-C03-N-02):** The system shall pause online access to customer data while the customer store is being reloaded and resume it once the load completes.

**As built today:** When the customer file rebuild job (CUSTFILE) runs, the system shall close the online customer file (CUSTDAT) in the CICS region before the rebuild and open it again after the load.

#### Acceptance criteria

1. When the customer file rebuild job (CUSTFILE) runs, the system shall close the online customer file (CUSTDAT) in the CICS region before the rebuild and open it again after the load. (rules MDLBM-BR-006)
2. GIVEN CICS region: CICSAWSA with CUSTDAT open WHEN the job processes these inputs THEN 'CEMT SET FIL(CUSTDAT ) CLO' is issued first and 'CEMT SET FIL(CUSTDAT ) OPE' after the copy step. (MDLBM-C03-AC-03; MDLBM-BR-006)

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| MDLBM-BR-005 | Load customer master from flat file | design note | WHEN the customer file rebuild job (CUSTFILE) runs, THE job SHALL delete the keyed customer master (AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS) if it exists, define it again empty with a 9-byte key and 500-byte records, and copy every record from the customer flat file (AWS.M2.CARDDEMO.CUSTDATA.PS) into it. | medium | app/jcl/CUSTFILE.jcl:1-2, app/jcl/CUSTFILE.jcl:22-27, app/jcl/CUSTFILE.jcl:32-37, app/jcl/CUSTFILE.jcl:43-59 |
| MDLBM-BR-006 | Load customer master from flat file | design note | WHEN the customer file rebuild job (CUSTFILE) runs, THE job SHALL close the online customer file (CUSTDAT) in the CICS region before the rebuild and open it again after the load. | medium | app/jcl/CUSTFILE.jcl:1-2, app/jcl/CUSTFILE.jcl:22-27, app/jcl/CUSTFILE.jcl:32-37, app/jcl/CUSTFILE.jcl:43-59 |

### Worked examples

- MDLBM-BR-005: Customer flat file = 1,000 customer records; Existing customer master = present with older data → The old master is deleted, a new empty one is defined, and it ends holding the 1,000 records from the flat file.
- MDLBM-BR-005: Existing customer master = not present → The failed delete is ignored (return code reset to 0), and the master is defined and loaded.
- MDLBM-BR-006: CICS region = CICSAWSA with CUSTDAT open → 'CEMT SET FIL(CUSTDAT ) CLO' is issued first and 'CEMT SET FIL(CUSTDAT ) OPE' after the copy step.

## Decision tables

None.

## Design notes

- MDLBM-BR-005: A scheduled reload job empties or recreates the customer table, keyed on the 9-character customer ID, and bulk-inserts every record from the customer source file.
- MDLBM-BR-006: Before the load, the job switches online customer access to maintenance (or takes an exclusive lock). It switches access back on after the load, and the online application must handle the unavailable state.

## Open questions

- SME-230: When loading customers from a file, what should happen if a customer already exists (replace it, reject it, or stop the load)? Should the customer store be empty before loading? (Data migration team) On MDLBM-BR-006.
- SME-231: When loading customers from a file, what should happen if a single record cannot be saved, and must the load be able to restart after an interruption? (Batch operations team) On MDLBM-BR-006.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (3 in all).
