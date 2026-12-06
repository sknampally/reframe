# Implementation plan: Build account balance array record (ADER-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of ADER-C01 Extract account master into account extract file.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

**Order of replacement:** 73 of 152, money, security and audit. Money, security or audit, so last: it touches money, reporting only; high risk. Follows Extract account master into account extract file: they share CODATECN, CVACT01Y.

- [ ] 1. ADER-C02-T1 [data] Within ADER-C01 Extract account master into account extract file: model the data the capability reads and writes
  - Build this inside ADER-C01 Extract account master into account extract file, not as a step of its own: this capability only moves or prepares data for it.
  - Stored records (file records, tables or entities): CVACT01Y (see data-contracts.md).
  - Working records it passes or builds: CODATECN.
  - _Requirements: ADER-REQ-F-011_
- [ ] 2. ADER-C02-T2 [api] Within ADER-C01 Extract account master into account extract file: build the scheduled job
  - Build this inside ADER-C01 Extract account master into account extract file, not as a step of its own: this capability only moves or prepares data for it.
  - ADER-BR-011: Write one array-form record per account in the extract run: slots 1 and 2 hold the account ID and current balance with debits 1005.00 and 1525.00, and slot 3 holds balance -1025.00 and debit -2500.00. These fixed values are agreed behaviour; keep them as named constants.
  - _Requirements: ADER-REQ-F-011_
  - _Rules: ADER-BR-011_
  - _After: ADER-C02-T1_
- [ ] 3. ADER-C02-T3 [test-generation] Within ADER-C01 Extract account master into account extract file: write a test for every acceptance criterion
  - Build this inside ADER-C01 Extract account master into account extract file, not as a step of its own: this capability only moves or prepares data for it.
  - 2 acceptance criteria, each a test named by its ID.
  - _Requirements: ADER-REQ-F-011_
  - _Criteria: ADER-C02-AC-01, ADER-C02-AC-02_
  - _After: ADER-C02-T1, ADER-C02-T2_
- [ ] 4. ADER-C02-T4 [compliance] Within ADER-C01 Extract account master into account extract file: review the handling of money
  - Build this inside ADER-C01 Extract account master into account extract file, not as a step of its own: this capability only moves or prepares data for it.
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ADER-REQ-F-011_
  - _After: ADER-C02-T1, ADER-C02-T2_
