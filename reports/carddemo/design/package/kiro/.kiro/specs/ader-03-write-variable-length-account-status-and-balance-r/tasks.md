# Implementation plan: Write variable-length account status and balance records (ADER-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of ADER-C01 Extract account master into account extract file.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

**Order of replacement:** 74 of 152, money, security and audit. Money, security or audit, so last: it touches money, reporting only; high risk. Follows Extract account master into account extract file: they share CODATECN, CVACT01Y.

- [ ] 1. ADER-C03-T1 [data] Within ADER-C01 Extract account master into account extract file: model the data the capability reads and writes
  - Build this inside ADER-C01 Extract account master into account extract file, not as a step of its own: this capability only moves or prepares data for it.
  - Stored records (file records, tables or entities): CVACT01Y (see data-contracts.md).
  - Working records it passes or builds: CODATECN.
  - _Requirements: ADER-REQ-F-012, ADER-REQ-F-013, ADER-REQ-F-014, ADER-REQ-F-015_
- [ ] 2. ADER-C03-T2 [business-rules] Within ADER-C01 Extract account master into account extract file: implement error handling and messages
  - Build this inside ADER-C01 Extract account master into account extract file, not as a step of its own: this capability only moves or prepares data for it.
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ADER-REQ-F-015_
  - _Rules: ADER-BR-015_
  - _After: ADER-C03-T1_
- [ ] 3. ADER-C03-T3 [api] Within ADER-C01 Extract account master into account extract file: build the scheduled job
  - Build this inside ADER-C01 Extract account master into account extract file, not as a step of its own: this capability only moves or prepares data for it.
  - ADER-BR-012: Keep the account's original reissue date available during extraction so the balance record can take its 4-digit year from it, separately from the reformatted date in the main extract.
  - ADER-BR-013: Write a 12-character status record per account (account ID and active status) to the variable-length output, which allows records of different lengths.
  - ADER-BR-014: After the status record, write a 39-character balance record per account (account ID, current balance, credit limit, reissue year) to the same output, so each account's two records stay adjacent and in order.
  - _Requirements: ADER-REQ-F-012, ADER-REQ-F-013, ADER-REQ-F-014_
  - _Rules: ADER-BR-012, ADER-BR-013, ADER-BR-014_
  - _After: ADER-C03-T1, ADER-C03-T2_
- [ ] 4. ADER-C03-T4 [test-generation] Within ADER-C01 Extract account master into account extract file: write a test for every acceptance criterion
  - Build this inside ADER-C01 Extract account master into account extract file, not as a step of its own: this capability only moves or prepares data for it.
  - 4 acceptance criteria, each a test named by its ID.
  - _Requirements: ADER-REQ-F-012, ADER-REQ-F-013, ADER-REQ-F-014, ADER-REQ-F-015_
  - _Criteria: ADER-C03-AC-01, ADER-C03-AC-02, ADER-C03-AC-03, ADER-C03-AC-04_
  - _After: ADER-C03-T1, ADER-C03-T2, ADER-C03-T3_
- [ ] 5. ADER-C03-T5 [compliance] Within ADER-C01 Extract account master into account extract file: review the handling of money
  - Build this inside ADER-C01 Extract account master into account extract file, not as a step of its own: this capability only moves or prepares data for it.
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ADER-REQ-F-012, ADER-REQ-F-013, ADER-REQ-F-014, ADER-REQ-F-015_
  - _After: ADER-C03-T1, ADER-C03-T2, ADER-C03-T3_
