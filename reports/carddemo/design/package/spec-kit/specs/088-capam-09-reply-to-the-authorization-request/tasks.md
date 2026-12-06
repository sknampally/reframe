# Tasks: Reply to the authorization request (CAPAM-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 108 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CAPAM-C09-T1 [data] Model the data the capability reads and writes. Requirements: CAPAM-REQ-F-068, CAPAM-REQ-N-006, CAPAM-REQ-F-069.
  - Stored records (file records, tables or entities): CCPAUERY, CCPAURQY, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CCPAURLY, CIPAUDTY, CIPAUSMY.
- [ ] CAPAM-C09-T2 [business-rules] Implement the business rules. Requirements: CAPAM-REQ-F-068. Rules: CAPAM-BR-071. After: CAPAM-C09-T1.
  - Keep each business rule exactly as specified.
- [ ] CAPAM-C09-T3 [business-rules] Implement error handling and messages. Requirements: CAPAM-REQ-F-069. Rules: CAPAM-BR-073. After: CAPAM-C09-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] CAPAM-C09-T4 [api] Build the services behind the screens. Requirements: CAPAM-REQ-N-006. Rules: CAPAM-BR-072. After: CAPAM-C09-T1, CAPAM-C09-T2, CAPAM-C09-T3.
  - CAPAM-BR-072: Publish the reply outside the request's transaction to the request's reply-to destination, non-persistent, with a 5-second time-to-live and the request's correlation id.
- [ ] CAPAM-C09-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: CAPAM-REQ-F-068, CAPAM-REQ-N-006, CAPAM-REQ-F-069. Criteria: CAPAM-C09-AC-01, CAPAM-C09-AC-02, CAPAM-C09-AC-03, CAPAM-C09-AC-04. Golden cases: CAPAM-C09-GD-01. After: CAPAM-C09-T1, CAPAM-C09-T2, CAPAM-C09-T3, CAPAM-C09-T4.
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C09.json: 1 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] CAPAM-C09-T6 [compliance] Review the handling of card data, money. Requirements: CAPAM-REQ-F-068, CAPAM-REQ-N-006, CAPAM-REQ-F-069. After: CAPAM-C09-T1, CAPAM-C09-T2, CAPAM-C09-T3, CAPAM-C09-T4.
  - Check storage, logs, screens and audit against the rules.
