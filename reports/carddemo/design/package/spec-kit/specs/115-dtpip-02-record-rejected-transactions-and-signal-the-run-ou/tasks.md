# Tasks: Record rejected transactions and signal the run outcome (DTPIP-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 112 of 152, money, security and audit. Money, security or audit, so last: it touches audit, card data, reporting only; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] DTPIP-C02-T1 [data] Model the data the capability reads and writes. Requirements: DTPIP-REQ-F-007, DTPIP-REQ-F-008, DTPIP-REQ-F-009, DTPIP-REQ-F-010, DTPIP-REQ-F-011.
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA01Y, CVTRA05Y, CVTRA06Y (see data-contracts.md).
- [ ] DTPIP-C02-T2 [business-rules] Implement the business rules. Requirements: DTPIP-REQ-F-007, DTPIP-REQ-F-009. Rules: DTPIP-BR-010, DTPIP-BR-012. After: DTPIP-C02-T1.
  - Keep each business rule exactly as specified.
- [ ] DTPIP-C02-T3 [business-rules] Implement error handling and messages. Requirements: DTPIP-REQ-F-008, DTPIP-REQ-F-011, DTPIP-REQ-F-010. Rules: DTPIP-BR-011, DTPIP-BR-013, DTPIP-BR-014, DTPIP-BR-015. After: DTPIP-C02-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] DTPIP-C02-T4 [api] Build the scheduled job. Requirements: DTPIP-REQ-F-007, DTPIP-REQ-F-008, DTPIP-REQ-F-009, DTPIP-REQ-F-010, DTPIP-REQ-F-011. Rules: DTPIP-BR-010, DTPIP-BR-011, DTPIP-BR-012, DTPIP-BR-013, DTPIP-BR-014, DTPIP-BR-015. After: DTPIP-C02-T1, DTPIP-C02-T2, DTPIP-C02-T3.
  - DTPIP-BR-015: The posting job must end with a distinct warning status (return code 4) when the reject count is above 0. The scheduler and operations alerting read it to tell 'completed with rejects' apart from a clean run or a failure.
- [ ] DTPIP-C02-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: DTPIP-REQ-F-007, DTPIP-REQ-F-008, DTPIP-REQ-F-009, DTPIP-REQ-F-010, DTPIP-REQ-F-011. Criteria: DTPIP-C02-AC-01, DTPIP-C02-AC-02, DTPIP-C02-AC-03, DTPIP-C02-AC-04, DTPIP-C02-AC-05, DTPIP-C02-AC-06, DTPIP-C02-AC-07, DTPIP-C02-AC-08, DTPIP-C02-AC-09. Golden cases: DTPIP-C02-GD-01, DTPIP-C02-GD-02, DTPIP-C02-GD-03, DTPIP-C02-GD-04, DTPIP-C02-GD-05. After: DTPIP-C02-T1, DTPIP-C02-T2, DTPIP-C02-T3, DTPIP-C02-T4.
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/DTPIP-C02.json: 5 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] DTPIP-C02-T6 [compliance] Review the handling of audit, card data. Requirements: DTPIP-REQ-F-007, DTPIP-REQ-F-008, DTPIP-REQ-F-009, DTPIP-REQ-F-010, DTPIP-REQ-F-011. After: DTPIP-C02-T1, DTPIP-C02-T2, DTPIP-C02-T3, DTPIP-C02-T4.
  - Check storage, logs, screens and audit against the rules.
