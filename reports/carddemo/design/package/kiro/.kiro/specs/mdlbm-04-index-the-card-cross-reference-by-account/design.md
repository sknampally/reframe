# Design: Index the card cross-reference by account (MDLBM-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of MDLBM-C12 Load card cross-reference into keyed store.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

## Overview

Makes every card linked to an account findable by account number once the card cross-reference data is loaded, and keeps that lookup current. It must never miss a card that shares an account with others.

Runs as scheduled job.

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