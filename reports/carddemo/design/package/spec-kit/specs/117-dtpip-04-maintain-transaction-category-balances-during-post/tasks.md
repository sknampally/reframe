# Tasks: Maintain transaction category balances during posting (DTPIP-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 114 of 152, money, security and audit. Money, security or audit, so last: it touches money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] DTPIP-C04-T1 [data] Model the data the capability reads and writes. Requirements: DTPIP-REQ-F-017, DTPIP-REQ-F-018, DTPIP-REQ-F-019, DTPIP-REQ-F-020, DTPIP-REQ-F-021, DTPIP-REQ-F-022.
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA01Y, CVTRA05Y, CVTRA06Y (see data-contracts.md).
- [ ] DTPIP-C04-T2 [business-rules] Implement the business rules. Requirements: DTPIP-REQ-F-017, DTPIP-REQ-F-018, DTPIP-REQ-F-019. Rules: DTPIP-BR-023, DTPIP-BR-024, DTPIP-BR-025. After: DTPIP-C04-T1.
  - Keep each business rule exactly as specified.
- [ ] DTPIP-C04-T3 [business-rules] Implement error handling and messages. Requirements: DTPIP-REQ-F-020, DTPIP-REQ-F-021, DTPIP-REQ-F-022. Rules: DTPIP-BR-026, DTPIP-BR-027, DTPIP-BR-028. After: DTPIP-C04-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] DTPIP-C04-T4 [api] Build the scheduled job. Requirements: DTPIP-REQ-F-017, DTPIP-REQ-F-018, DTPIP-REQ-F-019, DTPIP-REQ-F-020, DTPIP-REQ-F-021, DTPIP-REQ-F-022. Rules: DTPIP-BR-023, DTPIP-BR-024, DTPIP-BR-025, DTPIP-BR-026, DTPIP-BR-027, DTPIP-BR-028. After: DTPIP-C04-T1, DTPIP-C04-T2, DTPIP-C04-T3.
  - Build the scheduled job: CBTRN02C in the legacy source.
- [ ] DTPIP-C04-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: DTPIP-REQ-F-017, DTPIP-REQ-F-018, DTPIP-REQ-F-019, DTPIP-REQ-F-020, DTPIP-REQ-F-021, DTPIP-REQ-F-022. Criteria: DTPIP-C04-AC-01, DTPIP-C04-AC-02, DTPIP-C04-AC-03, DTPIP-C04-AC-04, DTPIP-C04-AC-05, DTPIP-C04-AC-06, DTPIP-C04-AC-07, DTPIP-C04-AC-08. Golden cases: DTPIP-C04-GD-01, DTPIP-C04-GD-02, DTPIP-C04-GD-03, DTPIP-C04-GD-04, DTPIP-C04-GD-05, DTPIP-C04-GD-06, DTPIP-C04-GD-07, DTPIP-C04-GD-08, DTPIP-C04-GD-09, DTPIP-C04-GD-10. After: DTPIP-C04-T1, DTPIP-C04-T2, DTPIP-C04-T3, DTPIP-C04-T4.
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/DTPIP-C04.json: 10 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] DTPIP-C04-T6 [compliance] Review the handling of money. Requirements: DTPIP-REQ-F-017, DTPIP-REQ-F-018, DTPIP-REQ-F-019, DTPIP-REQ-F-020, DTPIP-REQ-F-021, DTPIP-REQ-F-022. After: DTPIP-C04-T1, DTPIP-C04-T2, DTPIP-C04-T3, DTPIP-C04-T4.
  - Check storage, logs, screens and audit against the rules.
