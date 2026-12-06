# Reload the card master and its account index (MDLBM-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Master Data Loading and Branch Migration · runs as scheduled job · risk medium

## Introduction

Rebuilds the card store from a supplied card file and makes every card of an account findable by account number. Online card use is paused during the reload and resumed after it. It must never leave the online application using a half-loaded card store, or lose the link from an account to any of its cards.

**User story:** As a data administrator, I want the card master rebuilt from the card flat file with an index by account, so that the online region can find every card of an account after the refresh.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **MDLBM-C02-N-01**: The system shall be able to replace the whole card store with exactly the cards in a supplied card file, with each card found by its 16-character card number, and with online use of cards paused while the reload runs and resumed once it completes. (restates MDLBM-REQ-F-003)
- **MDLBM-C02-N-02**: After a card reload, the system shall let every card of an account be found by its 11-character account ID, allowing more than one card per account. (restates MDLBM-REQ-F-004)

## Requirements

### Requirement 1: MDLBM-REQ-F-003 (design note)

**Business need (MDLBM-C02-N-01):** The system shall be able to replace the whole card store with exactly the cards in a supplied card file, with each card found by its 16-character card number, and with online use of cards paused while the reload runs and resumed once it completes.

**As built today:** The system shall close the card files in the online region, delete and redefine the card master file with a 16-character card number key and 150-byte records, copy every record from the card flat file into it, and reopen the card files in the online region.

#### Acceptance criteria

1. The system shall close the card files in the online region, delete and redefine the card master file with a 16-character card number key and 150-byte records, copy every record from the card flat file into it, and reopen the card files in the online region. (rules MDLBM-BR-003)
2. GIVEN card flat file: 50 card records WHEN the card master refresh job processes these inputs THEN The card master holds exactly those 50 cards, keyed by card number; earlier contents are gone (MDLBM-C02-AC-01; MDLBM-BR-003)

### Requirement 2: MDLBM-REQ-F-004 (design note)

**Business need (MDLBM-C02-N-02):** After a card reload, the system shall let every card of an account be found by its 11-character account ID, allowing more than one card per account.

**As built today:** When the card master has been reloaded, the system shall define an alternate index on the account ID (11 characters from position 17, more than one card per account allowed), relate it to the card master, and build it from the card master records so cards can be found by account.

#### Acceptance criteria

1. When the card master has been reloaded, the system shall define an alternate index on the account ID (11 characters from position 17, more than one card per account allowed), relate it to the card master, and build it from the card master records so cards can be found by account. (rules MDLBM-BR-004)
2. GIVEN cards loaded: 2 cards for account 00000000001 WHEN the card master refresh job processes these inputs THEN Both cards can be read through the account alternate index for account 00000000001 (MDLBM-C02-AC-02; MDLBM-BR-004)

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| MDLBM-BR-003 | Load card master from flat file | design note | THE card master refresh job SHALL close the card files in the online region, delete and redefine the card master file (16-character card number key, 150-byte records), copy every record from the card flat file into it, and reopen the card files in the online region. | medium | app/jcl/CARDFILE.jcl:22-27, app/jcl/CARDFILE.jcl:33-63, app/jcl/CARDFILE.jcl:68-75, app/jcl/CARDFILE.jcl:118-123 |
| MDLBM-BR-004 | Build card alternate index | design note | WHEN the card master has been reloaded, THE card master refresh job SHALL define an alternate index on the account ID (11 characters from position 17, more than one card per account allowed), relate it to the card master, and build it from the card master records so cards can be found by account. | medium | app/jcl/CARDFILE.jcl:80-92, app/jcl/CARDFILE.jcl:97-102, app/jcl/CARDFILE.jcl:107-112 |

### Worked examples

- MDLBM-BR-003: card flat file = 50 card records → The card master holds exactly those 50 cards, keyed by card number; earlier contents are gone
- MDLBM-BR-004: cards loaded = 2 cards for account 00000000001 → Both cards can be read through the account alternate index for account 00000000001

## Decision tables

None.

## Design notes

- MDLBM-BR-003: A scheduled job puts card access in the online application into maintenance (or takes a lock) and empties or recreates the card table, keyed on the 16-character card number. It then bulk-loads every record from the card source file and re-enables online card access.
- MDLBM-BR-004: Give the card table a non-unique secondary index on account ID, built or refreshed after the load, so that cards can be listed by account.

## Open questions

- SME-004: Which card record field is the alternate key used to look up cards, and can two cards have the same value in that field? (Data architecture team) On MDLBM-BR-004, MDLBM-BR-003.
- SME-005: When cards are loaded into a card store that already has records, should the load replace what is there or add to it? And what should happen when the incoming file has two cards with the same card key? (Data migration team) On MDLBM-BR-004, MDLBM-BR-003.
- SME-006: If the card load fails or loads only part of the data, should the alternate index build be skipped, and should the partly loaded card store be rolled back? (Batch operations team) On MDLBM-BR-004, MDLBM-BR-003.
- SME-007: Other processes can use the card input file and the card store while the card load and index build run. Should the new load allow that, or have exclusive use until both steps finish? (Batch operations team) On MDLBM-BR-004, MDLBM-BR-003.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (2 in all).
