# Tasks: Report export statistics (MDLBM-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 94 of 152, money, security and audit. Money, security or audit, so last: it touches audit, reporting only; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] MDLBM-C07-T1 [data] Model the data the capability reads and writes. Requirements: MDLBM-REQ-F-024, MDLBM-REQ-F-025.
  - Stored records (file records, tables or entities): CVACT01Y, CVACT02Y, CVACT03Y, CVCUS01Y, CVEXPORT, CVTRA05Y (see data-contracts.md).
- [ ] MDLBM-C07-T2 [business-rules] Implement the business rules. Requirements: MDLBM-REQ-F-025. Rules: MDLBM-BR-025. After: MDLBM-C07-T1.
  - Keep each business rule exactly as specified.
- [ ] MDLBM-C07-T3 [business-rules] Implement error handling and messages. Requirements: MDLBM-REQ-F-024. Rules: MDLBM-BR-024. After: MDLBM-C07-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] MDLBM-C07-T4 [api] Build the scheduled job. Requirements: MDLBM-REQ-F-024, MDLBM-REQ-F-025. Rules: MDLBM-BR-024, MDLBM-BR-025. After: MDLBM-C07-T1, MDLBM-C07-T2, MDLBM-C07-T3.
  - Build the scheduled job: CBEXPORT in the legacy source.
- [ ] MDLBM-C07-T5 [test-generation] Write a test for every acceptance criterion. Requirements: MDLBM-REQ-F-024, MDLBM-REQ-F-025. Criteria: MDLBM-C07-AC-01, MDLBM-C07-AC-02. After: MDLBM-C07-T1, MDLBM-C07-T2, MDLBM-C07-T3, MDLBM-C07-T4.
  - 2 acceptance criteria, each a test named by its ID.
- [ ] MDLBM-C07-T6 [compliance] Review the handling of audit. Requirements: MDLBM-REQ-F-024, MDLBM-REQ-F-025. After: MDLBM-C07-T1, MDLBM-C07-T2, MDLBM-C07-T3, MDLBM-C07-T4.
  - Check storage, logs, screens and audit against the rules.
