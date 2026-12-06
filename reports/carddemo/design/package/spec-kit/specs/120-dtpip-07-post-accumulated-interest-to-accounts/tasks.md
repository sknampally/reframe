# Tasks: Post accumulated interest to accounts (DTPIP-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 117 of 152, money, security and audit. Money, security or audit, so last: it touches money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] DTPIP-C07-T1 [data] Model the data the capability reads and writes. Requirements: DTPIP-REQ-F-038, DTPIP-REQ-F-039, DTPIP-REQ-F-040, DTPIP-REQ-F-041, DTPIP-REQ-F-042, DTPIP-REQ-F-043.
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA01Y, CVTRA02Y, CVTRA05Y (see data-contracts.md).
- [ ] DTPIP-C07-T2 [business-rules] Implement the business rules. Requirements: DTPIP-REQ-F-039, DTPIP-REQ-F-043. Rules: DTPIP-BR-043, DTPIP-BR-044, DTPIP-BR-048. After: DTPIP-C07-T1.
  - Keep each business rule exactly as specified.
- [ ] DTPIP-C07-T3 [business-rules] Implement error handling and messages. Requirements: DTPIP-REQ-F-040, DTPIP-REQ-F-041, DTPIP-REQ-F-042. Rules: DTPIP-BR-045, DTPIP-BR-046, DTPIP-BR-047. After: DTPIP-C07-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] DTPIP-C07-T4 [api] Build the scheduled job. Requirements: DTPIP-REQ-F-038. Rules: DTPIP-BR-043. After: DTPIP-C07-T1, DTPIP-C07-T2, DTPIP-C07-T3.
  - DTPIP-BR-043: Process category balances grouped by account (a control break on account id). On each new account, reset its interest total to 0 and look up the account and its card by account id. Post the previous account's total only when there was a previous account.
- [ ] DTPIP-C07-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: DTPIP-REQ-F-038, DTPIP-REQ-F-039, DTPIP-REQ-F-040, DTPIP-REQ-F-041, DTPIP-REQ-F-042, DTPIP-REQ-F-043. Criteria: DTPIP-C07-AC-01, DTPIP-C07-AC-02, DTPIP-C07-AC-03, DTPIP-C07-AC-04, DTPIP-C07-AC-05, DTPIP-C07-AC-06, DTPIP-C07-AC-07. Golden cases: DTPIP-C07-GD-01, DTPIP-C07-GD-02, DTPIP-C07-GD-03, DTPIP-C07-GD-04. After: DTPIP-C07-T1, DTPIP-C07-T2, DTPIP-C07-T3, DTPIP-C07-T4.
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/DTPIP-C07.json: 4 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] DTPIP-C07-T6 [compliance] Review the handling of money. Requirements: DTPIP-REQ-F-038, DTPIP-REQ-F-039, DTPIP-REQ-F-040, DTPIP-REQ-F-041, DTPIP-REQ-F-042, DTPIP-REQ-F-043. After: DTPIP-C07-T1, DTPIP-C07-T2, DTPIP-C07-T3, DTPIP-C07-T4.
  - Check storage, logs, screens and audit against the rules.
