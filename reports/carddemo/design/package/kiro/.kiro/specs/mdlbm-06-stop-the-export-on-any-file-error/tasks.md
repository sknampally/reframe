# Implementation plan: Stop the export on any file error (MDLBM-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 93 of 152, money, security and audit. Money, security or audit, so last: it touches audit; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. MDLBM-C06-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT02Y, CVACT03Y, CVCUS01Y, CVEXPORT, CVTRA05Y (see data-contracts.md).
  - _Requirements: MDLBM-REQ-F-021, MDLBM-REQ-F-022, MDLBM-REQ-F-023_
- [ ] 2. MDLBM-C06-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: MDLBM-REQ-F-021, MDLBM-REQ-F-022, MDLBM-REQ-F-023_
  - _Rules: MDLBM-BR-021, MDLBM-BR-022, MDLBM-BR-023_
  - _After: MDLBM-C06-T1_
- [ ] 3. MDLBM-C06-T3 [api] Build the scheduled job
  - Build the scheduled job: CBEXPORT in the legacy source.
  - _Requirements: MDLBM-REQ-F-021, MDLBM-REQ-F-022, MDLBM-REQ-F-023_
  - _Rules: MDLBM-BR-021, MDLBM-BR-022, MDLBM-BR-023_
  - _After: MDLBM-C06-T1, MDLBM-C06-T2_
- [ ] 4. MDLBM-C06-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/MDLBM-C06.json: 5 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: MDLBM-REQ-F-021, MDLBM-REQ-F-022, MDLBM-REQ-F-023_
  - _Criteria: MDLBM-C06-AC-01, MDLBM-C06-AC-02, MDLBM-C06-AC-03, MDLBM-C06-AC-04_
  - _Golden cases: MDLBM-C06-GD-01, MDLBM-C06-GD-02, MDLBM-C06-GD-03, MDLBM-C06-GD-04, MDLBM-C06-GD-05_
  - _After: MDLBM-C06-T1, MDLBM-C06-T2, MDLBM-C06-T3_
- [ ] 5. MDLBM-C06-T5 [compliance] Review the handling of audit
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: MDLBM-REQ-F-021, MDLBM-REQ-F-022, MDLBM-REQ-F-023_
  - _After: MDLBM-C06-T1, MDLBM-C06-T2, MDLBM-C06-T3_
