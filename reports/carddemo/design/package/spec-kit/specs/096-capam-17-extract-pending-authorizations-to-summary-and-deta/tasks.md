# Tasks: Extract pending authorizations to summary and detail files (CAPAM-C17)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds CAPAM-C21 Run the pending authorization GSAM unload job**, which only move or prepare data for this capability: their business needs are built here.

**Order of replacement:** 144 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk. Follows Decide card authorization requests: they share CIPAUDTY, CIPAUSMY.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CAPAM-C17-T1 [data] Model the data the capability reads and writes. Requirements: CAPAM-REQ-F-145, CAPAM-REQ-F-146, CAPAM-REQ-F-147, CAPAM-REQ-F-148, CAPAM-REQ-F-149, CAPAM-REQ-F-150, CAPAM-REQ-F-151, CAPAM-REQ-F-152, CAPAM-REQ-N-007.
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, IMSFUNCS, PADFLPCB, PASFLPCB, PAUTBPCB.
- [ ] CAPAM-C17-T2 [business-rules] Implement the business rules. Requirements: CAPAM-REQ-F-146, CAPAM-REQ-F-147, CAPAM-REQ-F-152, CAPAM-REQ-N-007. Rules: CAPAM-BR-158, CAPAM-BR-159, CAPAM-BR-164, CAPAM-BR-165. After: CAPAM-C17-T1.
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: CAPAM-BR-164, CAPAM-BR-165.
- [ ] CAPAM-C17-T3 [business-rules] Implement error handling and messages. Requirements: CAPAM-REQ-F-148, CAPAM-REQ-F-149, CAPAM-REQ-F-150, CAPAM-REQ-F-151. Rules: CAPAM-BR-160, CAPAM-BR-161, CAPAM-BR-162, CAPAM-BR-163. After: CAPAM-C17-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] CAPAM-C17-T4 [api] Build the scheduled job. Requirements: CAPAM-REQ-F-145. Rules: CAPAM-BR-157. After: CAPAM-C17-T1, CAPAM-C17-T2, CAPAM-C17-T3.
  - CAPAM-BR-157: A scheduled extract job that reads all pending authorization summaries in key order and, for each, its authorizations in stored order, streaming them to two output files. A single ordered query or cursor over the store replaces the database walk until end of data.
- [ ] CAPAM-C17-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: CAPAM-REQ-F-145, CAPAM-REQ-F-146, CAPAM-REQ-F-147, CAPAM-REQ-F-148, CAPAM-REQ-F-149, CAPAM-REQ-F-150, CAPAM-REQ-F-151, CAPAM-REQ-F-152, CAPAM-REQ-N-007. Criteria: CAPAM-C17-AC-01, CAPAM-C17-AC-02, CAPAM-C17-AC-03, CAPAM-C17-AC-04, CAPAM-C17-AC-05, CAPAM-C17-AC-06, CAPAM-C17-AC-07, CAPAM-C17-AC-08, CAPAM-C17-AC-09, CAPAM-C17-AC-10, CAPAM-C17-AC-11, CAPAM-C17-AC-12. Golden cases: CAPAM-C17-GD-01, CAPAM-C17-GD-02, CAPAM-C17-GD-03, CAPAM-C17-GD-04, CAPAM-C17-GD-05, CAPAM-C17-GD-06, CAPAM-C17-GD-07, CAPAM-C17-GD-08, CAPAM-C17-GD-09. After: CAPAM-C17-T1, CAPAM-C17-T2, CAPAM-C17-T3, CAPAM-C17-T4.
  - 12 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C17.json: 9 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] CAPAM-C17-T6 [compliance] Review the handling of card data, money. Requirements: CAPAM-REQ-F-145, CAPAM-REQ-F-146, CAPAM-REQ-F-147, CAPAM-REQ-F-148, CAPAM-REQ-F-149, CAPAM-REQ-F-150, CAPAM-REQ-F-151, CAPAM-REQ-F-152, CAPAM-REQ-N-007. After: CAPAM-C17-T1, CAPAM-C17-T2, CAPAM-C17-T3, CAPAM-C17-T4.
  - Check storage, logs, screens and audit against the rules.
