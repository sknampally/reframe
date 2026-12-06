# Feature specification: Index the card cross-reference by account

**Feature:** MDLBM-C04 · Master Data Loading and Branch Migration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of MDLBM-C12 Load card cross-reference into keyed store.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

## User scenarios and testing

### User story (MDLBM-C04)

As a data administrator, I want an account-number index built over the loaded card cross-reference file, so that all cards sharing one account can be found and the index stays current.

Makes every card linked to an account findable by account number once the card cross-reference data is loaded, and keeps that lookup current. It must never miss a card that shares an account with others.

**Acceptance scenarios:**

1. **Given** cross-reference records loaded: card 4111111111111111 for account 00000000001, card 4222222222222222 for account 00000000001, **when** the Card Cross-Reference Load job processes these inputs, **then** The alternate index holds one account key 00000000001 that leads to both cards (MDLBM-C04-AC-01)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **MDLBM-C04-N-01**: The system shall let every card linked to an account be found by its 11-character account number, with several cards allowed per account and the lookup kept current whenever card links change. (restates MDLBM-REQ-F-007)

## Requirements

### Functional requirements

- **MDLBM-REQ-F-007** (design note): The system shall let every card linked to an account be found by its 11-character account number, with several cards allowed per account and the lookup kept current whenever card links change. *As built today:* When the keyed card cross-reference file has been loaded from the flat file, the system shall build the alternate index (AWS.M2.CARDDEMO.CARDXREF.VSAM.AIX) from it, keyed on the 11-character account number, allowing several cards to share one account and keeping the index up to date when the base file changes. Rules: MDLBM-BR-007.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| MDLBM-BR-007 | Build alternate index for cross-reference | design note | WHEN the keyed card cross-reference file has been loaded from the flat file, THE Card Cross-Reference Load job SHALL build the alternate index (AWS.M2.CARDDEMO.CARDXREF.VSAM.AIX) from it, keyed on the 11-character account number, which allows several cards to share one account and is kept up to date when the base file changes. | medium | app/jcl/XREFFILE.jcl:69-83, app/jcl/XREFFILE.jcl:87-92, app/jcl/XREFFILE.jcl:97-102 |

### Key entities

None found in the source.

### Needs clarification

- SME-299: While the card cross-reference store is being loaded and its alternate index is being built, should other processes be allowed to read or update it? (Batch operations) On MDLBM-BR-007.
- SME-300: When the card cross-reference store is loaded, what should happen to records already in it? Should they be replaced or rejected as duplicates, or must the store be empty first? (Data migration) On MDLBM-BR-007.
- SME-301: If the card cross-reference load fails or is interrupted, should the alternate index build be skipped? Must the job be restartable? (Batch operations) On MDLBM-BR-007.

### Decision table gaps

None.
