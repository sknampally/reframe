# Tasks: Unload pending authorization summaries and details to extract files (CAPAM-C19)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds CAPAM-C20 Run the pending authorization database unload job**, which only move or prepare data for this capability: their business needs are built here.

**Order of replacement:** 57 of 152, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Navigate and select from the pending authorization list: they share CIPAUDTY, CIPAUSMY.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CAPAM-C19-T1 [data] Model the data the capability reads and writes. Requirements: CAPAM-REQ-F-168, CAPAM-REQ-F-169, CAPAM-REQ-F-170, CAPAM-REQ-F-171, CAPAM-REQ-F-172, CAPAM-REQ-F-173, CAPAM-REQ-N-008, CAPAM-REQ-N-009, CAPAM-REQ-N-010.
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, IMSFUNCS, PAUTBPCB.
- [ ] CAPAM-C19-T2 [business-rules] Implement the business rules. Requirements: CAPAM-REQ-F-169, CAPAM-REQ-F-170, CAPAM-REQ-F-171. Rules: CAPAM-BR-182, CAPAM-BR-183, CAPAM-BR-184. After: CAPAM-C19-T1.
  - Keep each business rule exactly as specified.
- [ ] CAPAM-C19-T3 [business-rules] Implement error handling and messages. Requirements: CAPAM-REQ-N-008, CAPAM-REQ-N-009, CAPAM-REQ-N-010. Rules: CAPAM-BR-187, CAPAM-BR-188, CAPAM-BR-189. After: CAPAM-C19-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] CAPAM-C19-T4 [api] Build the scheduled job. Requirements: CAPAM-REQ-F-168, CAPAM-REQ-F-172, CAPAM-REQ-F-173. Rules: CAPAM-BR-181, CAPAM-BR-185, CAPAM-BR-186. After: CAPAM-C19-T1, CAPAM-C19-T2, CAPAM-C19-T3.
  - CAPAM-BR-181: A scheduled extract job: open both outputs once, stream all summaries in key order until there are no more, close both outputs and end successfully. One ordered query or cursor replaces the database walk.
  - CAPAM-BR-185: Each detail extract record is the authorization plus its parent account number, so the load job can find its summary. The legacy layout is fixed 206 bytes (packed 11-digit account number, then the 200-byte authorization). Keep that layout only if the legacy load or other consumers must read the file; otherwise use a self-describing format that carries the account ID.
  - CAPAM-BR-186: Reaching the end of a summary's authorizations is the normal way to move to the next summary, not an error. Log it at information level ('CHILD SEG FLAG GE : Y') if the run log should match the legacy one.
- [ ] CAPAM-C19-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: CAPAM-REQ-F-168, CAPAM-REQ-F-169, CAPAM-REQ-F-170, CAPAM-REQ-F-171, CAPAM-REQ-F-172, CAPAM-REQ-F-173, CAPAM-REQ-N-008, CAPAM-REQ-N-009, CAPAM-REQ-N-010. Criteria: CAPAM-C19-AC-01, CAPAM-C19-AC-02, CAPAM-C19-AC-03, CAPAM-C19-AC-04, CAPAM-C19-AC-05, CAPAM-C19-AC-06, CAPAM-C19-AC-07, CAPAM-C19-AC-08, CAPAM-C19-AC-09, CAPAM-C19-AC-10, CAPAM-C19-AC-11. Golden cases: CAPAM-C19-GD-01, CAPAM-C19-GD-02, CAPAM-C19-GD-03, CAPAM-C19-GD-04, CAPAM-C19-GD-05, CAPAM-C19-GD-06, CAPAM-C19-GD-07, CAPAM-C19-GD-08, CAPAM-C19-GD-09, CAPAM-C19-GD-10, CAPAM-C19-GD-11. After: CAPAM-C19-T1, CAPAM-C19-T2, CAPAM-C19-T3, CAPAM-C19-T4.
  - 11 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C19.json: 11 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] CAPAM-C19-T6 [compliance] Review the handling of card data. Requirements: CAPAM-REQ-F-168, CAPAM-REQ-F-169, CAPAM-REQ-F-170, CAPAM-REQ-F-171, CAPAM-REQ-F-172, CAPAM-REQ-F-173, CAPAM-REQ-N-008, CAPAM-REQ-N-009, CAPAM-REQ-N-010. After: CAPAM-C19-T1, CAPAM-C19-T2, CAPAM-C19-T3, CAPAM-C19-T4.
  - Check storage, logs, screens and audit against the rules.
