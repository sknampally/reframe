# Tasks: Record the pending authorization (CAPAM-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 107 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CAPAM-C08-T1 [data] Model the data the capability reads and writes. Requirements: CAPAM-REQ-F-065, CAPAM-REQ-F-066, CAPAM-REQ-F-067.
  - Stored records (file records, tables or entities): CCPAUERY, CCPAURQY, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CCPAURLY, CIPAUDTY, CIPAUSMY.
- [ ] CAPAM-C08-T2 [business-rules] Implement the business rules. Requirements: CAPAM-REQ-F-066. Rules: CAPAM-BR-069. After: CAPAM-C08-T1.
  - Keep each business rule exactly as specified.
- [ ] CAPAM-C08-T3 [business-rules] Implement error handling and messages. Requirements: CAPAM-REQ-F-067. Rules: CAPAM-BR-070. After: CAPAM-C08-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] CAPAM-C08-T4 [api] Build the services behind the screens. Requirements: CAPAM-REQ-F-065. Rules: CAPAM-BR-068. After: CAPAM-C08-T1, CAPAM-C08-T2, CAPAM-C08-T3.
  - CAPAM-BR-068: Insert an authorization detail row linked to the account's summary and keyed by account and authorization date and time (newest first), in the same transaction as the summary update.
- [ ] CAPAM-C08-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: CAPAM-REQ-F-065, CAPAM-REQ-F-066, CAPAM-REQ-F-067. Criteria: CAPAM-C08-AC-01, CAPAM-C08-AC-02, CAPAM-C08-AC-03, CAPAM-C08-AC-04, CAPAM-C08-AC-05. Golden cases: CAPAM-C08-GD-01, CAPAM-C08-GD-02, CAPAM-C08-GD-03. After: CAPAM-C08-T1, CAPAM-C08-T2, CAPAM-C08-T3, CAPAM-C08-T4.
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C08.json: 3 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] CAPAM-C08-T6 [compliance] Review the handling of card data, money. Requirements: CAPAM-REQ-F-065, CAPAM-REQ-F-066, CAPAM-REQ-F-067. After: CAPAM-C08-T1, CAPAM-C08-T2, CAPAM-C08-T3, CAPAM-C08-T4.
  - Check storage, logs, screens and audit against the rules.
