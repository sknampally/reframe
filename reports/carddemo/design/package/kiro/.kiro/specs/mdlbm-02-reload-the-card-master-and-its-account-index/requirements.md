# Requirements: Reload the card master and its account index (MDLBM-C02)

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
