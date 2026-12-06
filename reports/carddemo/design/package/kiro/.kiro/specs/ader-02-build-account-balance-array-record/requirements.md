# Requirements: Build account balance array record (ADER-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of ADER-C01 Extract account master into account extract file.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

Account Administration · Account Data Extraction and Reporting · runs as scheduled job · risk high

## Introduction

Builds, for each extracted account, a balance record in array form for downstream processes that consume balances that way. It is part of the account extract run. It must carry the account's identifier and current balance exactly, and the fixed debit and balance values exactly as specified.

**User story:** As an operations analyst, I want an array-structured balance record for each account, so that downstream processes can consume account balances in array form.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ADER-C02-N-01**: The system shall give downstream processes, for each account, an array-form balance record that carries the account identifier and current balance, with fixed debits of 1005.00 and 1525.00 and a fixed balance of -1025.00 with a fixed debit of -2500.00. (restates ADER-REQ-F-011)

## Requirements

### Requirement 1: ADER-REQ-F-011 (design note)

**Business need (ADER-C02-N-01):** The system shall give downstream processes, for each account, an array-form balance record that carries the account identifier and current balance, with fixed debits of 1005.00 and 1525.00 and a fixed balance of -1025.00 with a fixed debit of -2500.00.

**As built today:** When an account has been successfully read, the system shall copy the account identifier and current balance into slots 1 and 2, and set fixed debits 1005.00 (slot 1) and 1525.00 (slot 2), plus a fixed balance of -1025.00 and a fixed debit of -2500.00 in slot 3.

#### Acceptance criteria

1. When an account has been successfully read, the system shall copy the account identifier and current balance into slots 1 and 2, and set fixed debits 1005.00 (slot 1) and 1525.00 (slot 2), plus a fixed balance of -1025.00 and a fixed debit of -2500.00 in slot 3. (rules ADER-BR-011)
2. GIVEN ACCT-ID: 00000000001; ACCT-CURR-BAL: 2500.00 WHEN the Account Balance Array Builder processes these inputs THEN Array record: account 00000000001; slot 1 balance 2500.00, debit 1005.00; slot 2 balance 2500.00, debit 1525.00; slot 3 balance -1025.00, debit -2500.00 (ADER-C02-AC-01; ADER-BR-011)
3. GIVEN ACCT-ID: 00000000002; ACCT-CURR-BAL: 0.00 WHEN the Account Balance Array Builder processes these inputs THEN Slots 1 and 2 balance 0.00 with debits 1005.00 and 1525.00; slot 3 still -1025.00 and -2500.00, whatever the account holds (ADER-C02-AC-02; ADER-BR-011)
