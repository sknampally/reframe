# Tasks: Report import reconciliation counts (MDLBM-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 98 of 152, money, security and audit. Money, security or audit, so last: it touches audit, reporting only; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] MDLBM-C11-T1 [data] Model the data the capability reads and writes. Requirements: MDLBM-REQ-F-040, MDLBM-REQ-F-041.
  - Stored records (file records, tables or entities): CVACT01Y, CVACT02Y, CVACT03Y, CVCUS01Y, CVEXPORT, CVTRA05Y (see data-contracts.md).
- [ ] MDLBM-C11-T2 [business-rules] Implement the business rules. Requirements: MDLBM-REQ-F-040, MDLBM-REQ-F-041. Rules: MDLBM-BR-058, MDLBM-BR-059, MDLBM-BR-060. After: MDLBM-C11-T1.
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: MDLBM-BR-060.
- [ ] MDLBM-C11-T3 [api] Build the scheduled job. Requirements: MDLBM-REQ-F-040, MDLBM-REQ-F-041. Rules: MDLBM-BR-058, MDLBM-BR-059, MDLBM-BR-060. After: MDLBM-C11-T1, MDLBM-C11-T2.
  - Build the scheduled job: CBIMPORT in the legacy source.
- [ ] MDLBM-C11-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: MDLBM-REQ-F-040, MDLBM-REQ-F-041. Criteria: MDLBM-C11-AC-01, MDLBM-C11-AC-02. Golden cases: MDLBM-C11-GD-01, MDLBM-C11-GD-02. After: MDLBM-C11-T1, MDLBM-C11-T2, MDLBM-C11-T3.
  - 2 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/MDLBM-C11.json: 2 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] MDLBM-C11-T5 [compliance] Review the handling of audit. Requirements: MDLBM-REQ-F-040, MDLBM-REQ-F-041. After: MDLBM-C11-T1, MDLBM-C11-T2, MDLBM-C11-T3.
  - Check storage, logs, screens and audit against the rules.
