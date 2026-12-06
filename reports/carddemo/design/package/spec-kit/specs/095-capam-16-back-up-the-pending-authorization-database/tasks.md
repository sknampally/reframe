# Tasks: Back up the pending authorization database (CAPAM-C16)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 150 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CAPAM-C16-T1 [business-rules] Implement error handling and messages. Requirements: CAPAM-REQ-F-144. Rules: CAPAM-BR-156.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] CAPAM-C16-T2 [api] Build the scheduled job. Requirements: CAPAM-REQ-F-142, CAPAM-REQ-F-143. Rules: CAPAM-BR-154, CAPAM-BR-155. After: CAPAM-C16-T1.
  - CAPAM-BR-154: A scheduled backup job that replaces the previous backup of the pending authorization store. It should write the new backup under a new name and swap it in only when the run succeeds, so that a good backup is always there.
  - CAPAM-BR-155: A full backup of the whole pending authorization store (summaries and their authorizations) taken while online work continues, for example a consistent database snapshot or export, using the store's own backup tooling.
- [ ] CAPAM-C16-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: CAPAM-REQ-F-142, CAPAM-REQ-F-143, CAPAM-REQ-F-144. Criteria: CAPAM-C16-AC-01, CAPAM-C16-AC-02, CAPAM-C16-AC-03, CAPAM-C16-AC-04. Golden cases: CAPAM-C16-GD-01, CAPAM-C16-GD-02. After: CAPAM-C16-T1, CAPAM-C16-T2.
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C16.json: 2 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] CAPAM-C16-T4 [compliance] Review the handling of card data, money. Requirements: CAPAM-REQ-F-142, CAPAM-REQ-F-143, CAPAM-REQ-F-144. After: CAPAM-C16-T1, CAPAM-C16-T2.
  - Check storage, logs, screens and audit against the rules.
