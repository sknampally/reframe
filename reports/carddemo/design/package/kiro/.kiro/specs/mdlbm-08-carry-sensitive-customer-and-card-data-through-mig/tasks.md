# Implementation plan: Carry sensitive customer and card data through migration in clear (MDLBM-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 95 of 152, money, security and audit. Money, security or audit, so last: it touches card data, personal data, security; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. MDLBM-C08-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT02Y, CVACT03Y, CVCUS01Y, CVEXPORT, CVTRA05Y (see data-contracts.md).
  - _Requirements: MDLBM-REQ-N-001, MDLBM-REQ-N-002, MDLBM-REQ-N-003_
- [ ] 2. MDLBM-C08-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: MDLBM-REQ-N-001, MDLBM-REQ-N-002, MDLBM-REQ-N-003_
  - _Rules: MDLBM-BR-026, MDLBM-BR-027, MDLBM-BR-028_
  - _After: MDLBM-C08-T1_
- [ ] 3. MDLBM-C08-T3 [api] Build the scheduled job
  - Build the scheduled job: CBEXPORT, CBIMPORT in the legacy source.
  - _Requirements: MDLBM-REQ-N-001, MDLBM-REQ-N-002, MDLBM-REQ-N-003_
  - _Rules: MDLBM-BR-026, MDLBM-BR-027, MDLBM-BR-028_
  - _After: MDLBM-C08-T1, MDLBM-C08-T2_
- [ ] 4. MDLBM-C08-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 3 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/MDLBM-C08.json: 3 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: MDLBM-REQ-N-001, MDLBM-REQ-N-002, MDLBM-REQ-N-003_
  - _Criteria: MDLBM-C08-AC-01, MDLBM-C08-AC-02, MDLBM-C08-AC-03_
  - _Golden cases: MDLBM-C08-GD-01, MDLBM-C08-GD-02, MDLBM-C08-GD-03_
  - _After: MDLBM-C08-T1, MDLBM-C08-T2, MDLBM-C08-T3_
- [ ] 5. MDLBM-C08-T5 [compliance] Review the handling of card data, personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: MDLBM-REQ-N-001, MDLBM-REQ-N-002, MDLBM-REQ-N-003_
  - _After: MDLBM-C08-T1, MDLBM-C08-T2, MDLBM-C08-T3_
