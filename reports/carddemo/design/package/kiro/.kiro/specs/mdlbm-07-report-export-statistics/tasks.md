# Implementation plan: Report export statistics (MDLBM-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 94 of 152, money, security and audit. Money, security or audit, so last: it touches audit, reporting only; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. MDLBM-C07-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT02Y, CVACT03Y, CVCUS01Y, CVEXPORT, CVTRA05Y (see data-contracts.md).
  - _Requirements: MDLBM-REQ-F-024, MDLBM-REQ-F-025_
- [ ] 2. MDLBM-C07-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: MDLBM-REQ-F-025_
  - _Rules: MDLBM-BR-025_
  - _After: MDLBM-C07-T1_
- [ ] 3. MDLBM-C07-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: MDLBM-REQ-F-024_
  - _Rules: MDLBM-BR-024_
  - _After: MDLBM-C07-T1_
- [ ] 4. MDLBM-C07-T4 [api] Build the scheduled job
  - Build the scheduled job: CBEXPORT in the legacy source.
  - _Requirements: MDLBM-REQ-F-024, MDLBM-REQ-F-025_
  - _Rules: MDLBM-BR-024, MDLBM-BR-025_
  - _After: MDLBM-C07-T1, MDLBM-C07-T2, MDLBM-C07-T3_
- [ ] 5. MDLBM-C07-T5 [test-generation] Write a test for every acceptance criterion
  - 2 acceptance criteria, each a test named by its ID.
  - _Requirements: MDLBM-REQ-F-024, MDLBM-REQ-F-025_
  - _Criteria: MDLBM-C07-AC-01, MDLBM-C07-AC-02_
  - _After: MDLBM-C07-T1, MDLBM-C07-T2, MDLBM-C07-T3, MDLBM-C07-T4_
- [ ] 6. MDLBM-C07-T6 [compliance] Review the handling of audit
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: MDLBM-REQ-F-024, MDLBM-REQ-F-025_
  - _After: MDLBM-C07-T1, MDLBM-C07-T2, MDLBM-C07-T3, MDLBM-C07-T4_
