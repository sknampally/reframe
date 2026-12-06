# Feature specification: Reload the customer master from the customer flat file

**Feature:** MDLBM-C03 · Master Data Loading and Branch Migration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (MDLBM-C03)

As a data administrator, I want the keyed customer master rebuilt from the customer flat file while the online customer file is closed, so that the online region uses a complete, freshly loaded customer store.

Rebuilds the customer store from a supplied customer file while online access to customer data is paused, then resumes access. Data administrators use it to refresh or seed customer data. It must never let users work against a partly loaded customer store, and must hold exactly the customers in the file.

**Acceptance scenarios:**

1. **Given** Customer flat file: 1,000 customer records; Existing customer master: present with older data, **when** the job processes these inputs, **then** The old master is deleted, a new empty one is defined, and it ends holding the 1,000 records from the flat file. (MDLBM-C03-AC-01)
2. **Given** Existing customer master: not present, **when** the job processes these inputs, **then** The failed delete is ignored (return code reset to 0), and the master is defined and loaded. (MDLBM-C03-AC-02)
3. **Given** CICS region: CICSAWSA with CUSTDAT open, **when** the job processes these inputs, **then** 'CEMT SET FIL(CUSTDAT ) CLO' is issued first and 'CEMT SET FIL(CUSTDAT ) OPE' after the copy step. (MDLBM-C03-AC-03)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **MDLBM-C03-N-01**: The system shall be able to replace the whole customer store with exactly the customers in a supplied customer file, starting from an empty store whether or not one existed before, with each customer found by its 9-character customer key. (restates MDLBM-REQ-F-005)
- **MDLBM-C03-N-02**: The system shall pause online access to customer data while the customer store is being reloaded and resume it once the load completes. (restates MDLBM-REQ-F-006)

## Requirements

### Functional requirements

- **MDLBM-REQ-F-005** (design note): The system shall be able to replace the whole customer store with exactly the customers in a supplied customer file, starting from an empty store whether or not one existed before, with each customer found by its 9-character customer key. *As built today:* When the customer file rebuild job (CUSTFILE) runs, the system shall delete the keyed customer master (AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS) if it exists, define it again empty with a 9-byte key and 500-byte records, and copy every record from the customer flat file (AWS.M2.CARDDEMO.CUSTDATA.PS) into it. Rules: MDLBM-BR-005.
- **MDLBM-REQ-F-006** (design note): The system shall pause online access to customer data while the customer store is being reloaded and resume it once the load completes. *As built today:* When the customer file rebuild job (CUSTFILE) runs, the system shall close the online customer file (CUSTDAT) in the CICS region before the rebuild and open it again after the load. Rules: MDLBM-BR-006.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| MDLBM-BR-005 | Load customer master from flat file | design note | WHEN the customer file rebuild job (CUSTFILE) runs, THE job SHALL delete the keyed customer master (AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS) if it exists, define it again empty with a 9-byte key and 500-byte records, and copy every record from the customer flat file (AWS.M2.CARDDEMO.CUSTDATA.PS) into it. | medium | app/jcl/CUSTFILE.jcl:1-2, app/jcl/CUSTFILE.jcl:22-27, app/jcl/CUSTFILE.jcl:32-37, app/jcl/CUSTFILE.jcl:43-59 |
| MDLBM-BR-006 | Load customer master from flat file | design note | WHEN the customer file rebuild job (CUSTFILE) runs, THE job SHALL close the online customer file (CUSTDAT) in the CICS region before the rebuild and open it again after the load. | medium | app/jcl/CUSTFILE.jcl:1-2, app/jcl/CUSTFILE.jcl:22-27, app/jcl/CUSTFILE.jcl:32-37, app/jcl/CUSTFILE.jcl:43-59 |

### Key entities

None found in the source.

### Needs clarification

- SME-230: When loading customers from a file, what should happen if a customer already exists (replace it, reject it, or stop the load)? Should the customer store be empty before loading? (Data migration team) On MDLBM-BR-006.
- SME-231: When loading customers from a file, what should happen if a single record cannot be saved, and must the load be able to restart after an interruption? (Batch operations team) On MDLBM-BR-006.

### Decision table gaps

None.
