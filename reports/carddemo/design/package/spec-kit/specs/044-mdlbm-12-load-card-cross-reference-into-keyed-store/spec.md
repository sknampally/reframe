# Feature specification: Load card cross-reference into keyed store

**Feature:** MDLBM-C12 · Master Data Loading and Branch Migration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds MDLBM-C04 Index the card cross-reference by account**, which only move or prepare data for this capability: their business needs are built here.

## User scenarios and testing

### User story (MDLBM-C12)

As a data administrator, I want the card cross-reference records loaded from the flat file into a freshly defined keyed card cross-reference file, so that card numbers can be looked up by key in the core data store.

Rebuilds the card cross-reference store, which links each card number to its customer and account, from a supplied file, along with its by-account lookup. Data administrators use it so cards can be looked up by number. It must hold exactly the links in the file, with no stale ones left over.

**Acceptance scenarios:**

1. **Given** existing keyed cross-reference file: not present, **when** the Card Cross-Reference Load job processes these inputs, **then** The delete step ends with return code 0 and the new empty file is defined (MDLBM-C12-AC-01)
2. **Given** flat file records: 50 card cross-reference records, **when** the Card Cross-Reference Load job processes these inputs, **then** The keyed file holds the same 50 records, found by card number (MDLBM-C12-AC-02)
3. **Given** a keyed cross-reference store and its account index already exist and hold a link for card 4111111111111111 that is not in the new flat file, **when** the Card Cross-Reference Load job runs, **then** the old store and its account index are deleted before the new store is defined, and card 4111111111111111 is no longer found in the store (MDLBM-C12-AC-03)
4. **Given** another process is reading the flat cross-reference file, **when** the Card Cross-Reference Load job runs, **then** the load completes without waiting for exclusive access, and the other reader is not blocked (MDLBM-C12-AC-04)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **MDLBM-C12-N-01**: The system shall be able to replace the whole card cross-reference store and its by-account lookup with exactly the links in a supplied cross-reference file, starting empty whether or not a previous store existed, with each link found by its 16-character card number. (restates MDLBM-REQ-F-042, MDLBM-REQ-F-043, MDLBM-REQ-F-044, MDLBM-REQ-F-045)
- **MDLBM-C12-N-02**: Loading the cross-reference store shall not lock other users out of the source file or the store while it runs. (restates MDLBM-REQ-N-004)

## Requirements

### Functional requirements

- **MDLBM-REQ-F-042** (design note): The system shall be able to replace the whole card cross-reference store and its by-account lookup with exactly the links in a supplied cross-reference file, starting empty whether or not a previous store existed, with each link found by its 16-character card number. *As built today:* When the Card Cross-Reference Load job runs, the system shall delete any existing keyed card cross-reference file and its alternate index. Rules: MDLBM-BR-061.
- **MDLBM-REQ-F-043** (design note): The system shall be able to replace the whole card cross-reference store and its by-account lookup with exactly the links in a supplied cross-reference file, starting empty whether or not a previous store existed, with each link found by its 16-character card number. *As built today:* If the existing keyed card cross-reference file or its alternate index does not exist, then the system shall ignore the delete failure and continue the Card Cross-Reference Load job. Rules: MDLBM-BR-061.
- **MDLBM-REQ-F-044** (design note): The system shall be able to replace the whole card cross-reference store and its by-account lookup with exactly the links in a supplied cross-reference file, starting empty whether or not a previous store existed, with each link found by its 16-character card number. *As built today:* When the Card Cross-Reference Load job runs, the system shall define a new empty keyed card cross-reference file (AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS) with a 16-character card number key and 50-byte records. Rules: MDLBM-BR-061.
- **MDLBM-REQ-F-045** (design note): The system shall be able to replace the whole card cross-reference store and its by-account lookup with exactly the links in a supplied cross-reference file, starting empty whether or not a previous store existed, with each link found by its 16-character card number. *As built today:* When the new keyed card cross-reference file has been defined, the system shall copy every card cross-reference record from the flat file (AWS.M2.CARDDEMO.CARDXREF.PS) into the keyed card cross-reference file (AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS). Rules: MDLBM-BR-062.
- **MDLBM-REQ-N-004** (design note): Loading the cross-reference store shall not lock other users out of the source file or the store while it runs. *As built today:* The system shall open both the flat card cross-reference file and the keyed card cross-reference file in shared mode during the Card Cross-Reference Load job. Rules: MDLBM-BR-062.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| MDLBM-BR-061 | Load card cross-reference into keyed store | design note | THE Card Cross-Reference Load job SHALL delete any existing keyed card cross-reference file and its alternate index, ignoring a failure because they do not exist, and define a new empty keyed file (AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS) with a 16-character card number key and 50-byte records. | medium | app/jcl/XREFFILE.jcl:22-30, app/jcl/XREFFILE.jcl:36-52, app/jcl/XREFFILE.jcl:57-64 |
| MDLBM-BR-062 | Load card cross-reference into keyed store | design note | THE Card Cross-Reference Load job SHALL copy every card cross-reference record from the flat file (AWS.M2.CARDDEMO.CARDXREF.PS) into the newly defined keyed card cross-reference file (AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS), opening both datasets in shared mode. | medium | app/jcl/XREFFILE.jcl:22-30, app/jcl/XREFFILE.jcl:36-52, app/jcl/XREFFILE.jcl:57-64 |

### Key entities

None found in the source.

### Needs clarification

- SME-299: While the card cross-reference store is being loaded and its alternate index is being built, should other processes be allowed to read or update it? (Batch operations) On MDLBM-BR-062.
- SME-300: When the card cross-reference store is loaded, what should happen to records already in it? Should they be replaced or rejected as duplicates, or must the store be empty first? (Data migration) On MDLBM-BR-062.
- SME-301: If the card cross-reference load fails or is interrupted, should the alternate index build be skipped? Must the job be restartable? (Batch operations) On MDLBM-BR-062.

### Decision table gaps

None.
