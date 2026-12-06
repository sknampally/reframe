# Requirements: Index the card cross-reference by account (MDLBM-C04)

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
