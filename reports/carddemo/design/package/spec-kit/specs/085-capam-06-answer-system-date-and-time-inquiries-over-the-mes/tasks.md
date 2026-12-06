# Tasks: Answer system date and time inquiries over the message queue (CAPAM-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 15 of 152, read-only. Read-only, so first: it touches reporting only; low risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CAPAM-C06-T1 [business-rules] Implement the business rules. Requirements: CAPAM-REQ-F-052, CAPAM-REQ-N-005, CAPAM-REQ-F-053. Rules: CAPAM-BR-054, CAPAM-BR-055, CAPAM-BR-057, CAPAM-BR-059.
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: CAPAM-BR-057.
- [ ] CAPAM-C06-T2 [business-rules] Implement error handling and messages. Requirements: CAPAM-REQ-F-046, CAPAM-REQ-F-048, CAPAM-REQ-F-049, CAPAM-REQ-F-051, CAPAM-REQ-F-054, CAPAM-REQ-F-055. Rules: CAPAM-BR-048, CAPAM-BR-050, CAPAM-BR-051, CAPAM-BR-053, CAPAM-BR-058, CAPAM-BR-060.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] CAPAM-C06-T3 [api] Build the services behind the screens. Requirements: CAPAM-REQ-F-047, CAPAM-REQ-F-050, CAPAM-REQ-N-004. Rules: CAPAM-BR-049, CAPAM-BR-052, CAPAM-BR-056. After: CAPAM-C06-T1, CAPAM-C06-T2.
  - CAPAM-BR-049: The service is started for a named request queue (by a queue trigger or a listener's configuration) and always replies to 'CARD.DEMO.REPLY.DATE'.
  - CAPAM-BR-052: A message consumer with a 5-second receive timeout that handles one request per transaction, commits after each, and ends when the timeout passes with no message.
  - CAPAM-BR-056: The reply message contract: 1000-character text in the queue manager's character set, sent in the consuming transaction to 'CARD.DEMO.REPLY.DATE', with the request's message and correlation ids copied.
- [ ] CAPAM-C06-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: CAPAM-REQ-F-046, CAPAM-REQ-F-047, CAPAM-REQ-F-048, CAPAM-REQ-F-049, CAPAM-REQ-F-050, CAPAM-REQ-F-051, CAPAM-REQ-F-052, CAPAM-REQ-N-004, CAPAM-REQ-F-053, CAPAM-REQ-F-054, CAPAM-REQ-N-005, CAPAM-REQ-F-055. Criteria: CAPAM-C06-AC-01, CAPAM-C06-AC-02, CAPAM-C06-AC-03, CAPAM-C06-AC-04, CAPAM-C06-AC-05, CAPAM-C06-AC-06, CAPAM-C06-AC-07, CAPAM-C06-AC-08, CAPAM-C06-AC-09, CAPAM-C06-AC-10, CAPAM-C06-AC-11, CAPAM-C06-AC-12, CAPAM-C06-AC-13. Golden cases: CAPAM-C06-GD-01, CAPAM-C06-GD-02, CAPAM-C06-GD-03, CAPAM-C06-GD-04, CAPAM-C06-GD-05, CAPAM-C06-GD-06, CAPAM-C06-GD-07, CAPAM-C06-GD-08. After: CAPAM-C06-T1, CAPAM-C06-T2, CAPAM-C06-T3.
  - 13 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C06.json: 8 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
