# Implementation plan: Index the card cross-reference by account (MDLBM-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of MDLBM-C12 Load card cross-reference into keyed store.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

**Order of replacement:** 62 of 152, updates. It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk.

- [ ] 1. MDLBM-C04-T1 [api] Within MDLBM-C12 Load card cross-reference into keyed store: build the scheduled job
  - Build this inside MDLBM-C12 Load card cross-reference into keyed store, not as a step of its own: this capability only moves or prepares data for it.
  - MDLBM-BR-007: Give the card cross-reference table a non-unique secondary index on account number, maintained automatically by the database as rows change.
  - _Requirements: MDLBM-REQ-F-007_
  - _Rules: MDLBM-BR-007_
- [ ] 2. MDLBM-C04-T2 [test-generation] Within MDLBM-C12 Load card cross-reference into keyed store: write a test for every acceptance criterion
  - Build this inside MDLBM-C12 Load card cross-reference into keyed store, not as a step of its own: this capability only moves or prepares data for it.
  - 1 acceptance criteria, each a test named by its ID.
  - _Requirements: MDLBM-REQ-F-007_
  - _Criteria: MDLBM-C04-AC-01_
  - _After: MDLBM-C04-T1_
- [ ] 3. MDLBM-C04-T3 [compliance] Within MDLBM-C12 Load card cross-reference into keyed store: review the handling of card data
  - Build this inside MDLBM-C12 Load card cross-reference into keyed store, not as a step of its own: this capability only moves or prepares data for it.
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: MDLBM-REQ-F-007_
  - _After: MDLBM-C04-T1_
