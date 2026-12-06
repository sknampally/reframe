# Requirements: Record pending authorizations and account totals (CAPAM-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Card Authorization and Pending Authorization Management · runs as online · risk high

## Introduction

Keeps a running summary for each account of the authorizations decided for its known cards: approved and declined counts and amounts, the credit balance, and the limits taken from the account. Later authorization decisions use this summary to see credit already used. It must never miss adding an approved amount to the credit balance, and a failure to save the summary must stop processing.

**User story:** As a card issuer, I want every decided authorization for a known card recorded with running approved and declined totals for its account, so that later authorizations see the credit already used.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C02-N-01**: The system shall keep, for each account with a known card, running counts and amounts of approved and declined authorizations, starting from zero, with credit limits refreshed from the account. Each approved amount shall be added to the account's credit balance. (restates CAPAM-REQ-F-012)
- **CAPAM-C02-N-02**: The system shall keep one pending-authorization summary per account, updating it when it exists and creating it when it does not. (restates CAPAM-REQ-F-013)
- **CAPAM-C02-N-03**: The system shall stop processing and log critical error 'I003' 'IMS UPDATE SUMRY FAILED' when an account's pending-authorization summary cannot be saved. (restates CAPAM-REQ-F-014)
- **CAPAM-C02-N-04**: The system shall keep each account's authorization details newest first. (restates CAPAM-REQ-F-015)

## Requirements

### Requirement 1: CAPAM-REQ-F-012 (business rule)

**Business need (CAPAM-C02-N-01):** The system shall keep, for each account with a known card, running counts and amounts of approved and declined authorizations, starting from zero, with credit limits refreshed from the account. Each approved amount shall be added to the account's credit balance.

**As built today:** When a found card's authorization outcome is recorded, the system shall create a zeroed summary when none exists, refresh limits from the account, and add the approved count and amount to the totals and credit balance for an approval, or the declined count and amount to the declined totals for a decline.

#### Acceptance criteria

1. When a found card's authorization outcome is recorded, the system shall create a zeroed summary when none exists, refresh limits from the account, and add the approved count and amount to the totals and credit balance for an approval, or the declined count and amount to the declined totals for a decline. (rules CAPAM-BR-013)
2. GIVEN Pending authorization summary for the account: none; Account credit limit: 5000.00; Response code: '00' (approved); Approved amount: 120.00 WHEN the Pending Authorization Summary Maintenance processes these inputs THEN A new summary is inserted with credit limit 5000.00, approved count 1, approved amount 120.00, credit balance 120.00 and cash balance 0 (CAPAM-C02-AC-01; CAPAM-BR-013)
3. GIVEN Existing summary declined count: 2; Response code: '05' (declined) WHEN the Pending Authorization Summary Maintenance processes these inputs THEN Declined count becomes 3 and the declined amount adds the value held in PA-TRANSACTION-AMT (which this program fills only later, in 8500-INSERT-AUTH, so it holds the previous request's amount) (CAPAM-C02-AC-02; CAPAM-BR-013)
4. GIVEN Card number: not in the card cross-reference WHEN the Pending Authorization Summary Maintenance processes these inputs THEN No summary is created or updated (CAPAM-C02-AC-03; CAPAM-BR-013)

### Requirement 2: CAPAM-REQ-F-013 (design note)

**Business need (CAPAM-C02-N-02):** The system shall keep one pending-authorization summary per account, updating it when it exists and creating it when it does not.

**As built today:** When the pending-authorization summary totals have been updated, the system shall replace the existing summary if one was found, or insert a new summary for the account if none was found.

#### Acceptance criteria

1. When the pending-authorization summary totals have been updated, the system shall replace the existing summary if one was found, or insert a new summary for the account if none was found. (rules CAPAM-BR-014)
2. GIVEN summary existed: yes WHEN the authorization processor processes these inputs THEN The existing summary is replaced with the updated totals (CAPAM-C02-AC-04; CAPAM-BR-014)
3. GIVEN summary existed: no WHEN the authorization processor processes these inputs THEN A new summary is inserted for the account (CAPAM-C02-AC-05; CAPAM-BR-014)

### Requirement 3: CAPAM-REQ-F-014 (error handling)

**Business need (CAPAM-C02-N-03):** The system shall stop processing and log critical error 'I003' 'IMS UPDATE SUMRY FAILED' when an account's pending-authorization summary cannot be saved.

**As built today:** If saving the pending-authorization summary does not return an OK status, then the system shall log a critical error at location 'I003' with message 'IMS UPDATE SUMRY FAILED' and end the run.

#### Acceptance criteria

1. If saving the pending-authorization summary does not return an OK status, then the system shall log a critical error at location 'I003' with message 'IMS UPDATE SUMRY FAILED' and end the run. (rules CAPAM-BR-015)
2. GIVEN summary save status: 'II' WHEN the authorization processor processes these inputs THEN Error 'I003' 'IMS UPDATE SUMRY FAILED' is logged and the run ends; no detail is inserted (CAPAM-C02-AC-06; CAPAM-BR-015)

### Requirement 4: CAPAM-REQ-F-015 (design note)

**Business need (CAPAM-C02-N-04):** The system shall keep each account's authorization details newest first.

**As built today:** When an authorization detail is about to be recorded, the system shall compute the inverted key date as 99999 minus the year-day date and the inverted key time as 999999999 minus (time × 1000 + milliseconds), so that details are kept newest first.

#### Acceptance criteria

1. When an authorization detail is about to be recorded, the system shall compute the inverted key date as 99999 minus the year-day date and the inverted key time as 999999999 minus (time × 1000 + milliseconds), so that details are kept newest first. (rules CAPAM-BR-016)
2. GIVEN Year-day date (YYDDD): 26339; Time: 14:30:15; Milliseconds: 250 WHEN the Authorization Detail Recording processes these inputs THEN Inverted key date 73660 (99999 - 26339) and inverted key time 856984749 (999999999 - 143015250) (CAPAM-C02-AC-07; CAPAM-BR-016)
3. GIVEN Two authorizations for the same card: one at 09:00:00.000, one at 10:00:00.000 the same day WHEN the Authorization Detail Recording processes these inputs THEN The 10:00 one gets the smaller key time (963999999 vs 908999999 ... i.e. 999999999-100000000=899999999 < 909999999), so the newest sorts first (CAPAM-C02-AC-08; CAPAM-BR-016)
