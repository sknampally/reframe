# Implementation plan: Report import reconciliation counts (MDLBM-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 98 of 152, money, security and audit. Money, security or audit, so last: it touches audit, reporting only; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. MDLBM-C11-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT02Y, CVACT03Y, CVCUS01Y, CVEXPORT, CVTRA05Y (see data-contracts.md).
  - _Requirements: MDLBM-REQ-F-040, MDLBM-REQ-F-041_
- [ ] 2. MDLBM-C11-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: MDLBM-BR-060.
  - _Requirements: MDLBM-REQ-F-040, MDLBM-REQ-F-041_
  - _Rules: MDLBM-BR-058, MDLBM-BR-059, MDLBM-BR-060_
  - _After: MDLBM-C11-T1_
- [ ] 3. MDLBM-C11-T3 [api] Build the scheduled job
  - Build the scheduled job: CBIMPORT in the legacy source.
  - _Requirements: MDLBM-REQ-F-040, MDLBM-REQ-F-041_
  - _Rules: MDLBM-BR-058, MDLBM-BR-059, MDLBM-BR-060_
  - _After: MDLBM-C11-T1, MDLBM-C11-T2_
- [ ] 4. MDLBM-C11-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 2 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/MDLBM-C11.json: 2 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: MDLBM-REQ-F-040, MDLBM-REQ-F-041_
  - _Criteria: MDLBM-C11-AC-01, MDLBM-C11-AC-02_
  - _Golden cases: MDLBM-C11-GD-01, MDLBM-C11-GD-02_
  - _After: MDLBM-C11-T1, MDLBM-C11-T2, MDLBM-C11-T3_
- [ ] 5. MDLBM-C11-T5 [compliance] Review the handling of audit
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: MDLBM-REQ-F-040, MDLBM-REQ-F-041_
  - _After: MDLBM-C11-T1, MDLBM-C11-T2, MDLBM-C11-T3_
