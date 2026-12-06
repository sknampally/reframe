# Index the card cross-reference by account (MDLBM-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of MDLBM-C12 Load card cross-reference into keyed store.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

Account Administration · Master Data Loading and Branch Migration · runs as scheduled job · risk medium

## Introduction

Makes every card linked to an account findable by account number once the card cross-reference data is loaded, and keeps that lookup current. It must never miss a card that shares an account with others.

**User story:** As a data administrator, I want an account-number index built over the loaded card cross-reference file, so that all cards sharing one account can be found and the index stays current.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **MDLBM-C04-N-01**: The system shall let every card linked to an account be found by its 11-character account number, with several cards allowed per account and the lookup kept current whenever card links change. (restates MDLBM-REQ-F-007)

## Requirements

### Requirement 1: MDLBM-REQ-F-007 (design note)

**Business need (MDLBM-C04-N-01):** The system shall let every card linked to an account be found by its 11-character account number, with several cards allowed per account and the lookup kept current whenever card links change.

**As built today:** When the keyed card cross-reference file has been loaded from the flat file, the system shall build the alternate index (AWS.M2.CARDDEMO.CARDXREF.VSAM.AIX) from it, keyed on the 11-character account number, allowing several cards to share one account and keeping the index up to date when the base file changes.

#### Acceptance criteria

1. When the keyed card cross-reference file has been loaded from the flat file, the system shall build the alternate index (AWS.M2.CARDDEMO.CARDXREF.VSAM.AIX) from it, keyed on the 11-character account number, allowing several cards to share one account and keeping the index up to date when the base file changes. (rules MDLBM-BR-007)
2. GIVEN cross-reference records loaded: card 4111111111111111 for account 00000000001, card 4222222222222222 for account 00000000001 WHEN the Card Cross-Reference Load job processes these inputs THEN The alternate index holds one account key 00000000001 that leads to both cards (MDLBM-C04-AC-01; MDLBM-BR-007)

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| MDLBM-BR-007 | Build alternate index for cross-reference | design note | WHEN the keyed card cross-reference file has been loaded from the flat file, THE Card Cross-Reference Load job SHALL build the alternate index (AWS.M2.CARDDEMO.CARDXREF.VSAM.AIX) from it, keyed on the 11-character account number, which allows several cards to share one account and is kept up to date when the base file changes. | medium | app/jcl/XREFFILE.jcl:69-83, app/jcl/XREFFILE.jcl:87-92, app/jcl/XREFFILE.jcl:97-102 |

### Worked examples

- MDLBM-BR-007: cross-reference records loaded = card 4111111111111111 for account 00000000001, card 4222222222222222 for account 00000000001 → The alternate index holds one account key 00000000001 that leads to both cards

## Decision tables

None.

## Design notes

- MDLBM-BR-007: Give the card cross-reference table a non-unique secondary index on account number, maintained automatically by the database as rows change.

## Open questions

- SME-299: While the card cross-reference store is being loaded and its alternate index is being built, should other processes be allowed to read or update it? (Batch operations) On MDLBM-BR-007.
- SME-300: When the card cross-reference store is loaded, what should happen to records already in it? Should they be replaced or rejected as duplicates, or must the store be empty first? (Data migration) On MDLBM-BR-007.
- SME-301: If the card cross-reference load fails or is interrupted, should the alternate index build be skipped? Must the job be restartable? (Batch operations) On MDLBM-BR-007.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (1 in all).
