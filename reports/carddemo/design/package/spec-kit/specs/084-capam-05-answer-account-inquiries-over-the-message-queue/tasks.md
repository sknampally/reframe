# Tasks: Answer account inquiries over the message queue (CAPAM-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 105 of 152, money, security and audit. Money, security or audit, so last: it touches money, reporting only; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CAPAM-C05-T1 [data] Model the data the capability reads and writes. Requirements: CAPAM-REQ-F-036, CAPAM-REQ-F-037, CAPAM-REQ-F-038, CAPAM-REQ-F-039, CAPAM-REQ-F-040, CAPAM-REQ-F-041, CAPAM-REQ-F-042, CAPAM-REQ-F-043, CAPAM-REQ-F-044, CAPAM-REQ-F-045, CAPAM-REQ-N-003.
  - Stored records (file records, tables or entities): CVACT01Y (see data-contracts.md).
- [ ] CAPAM-C05-T2 [business-rules] Implement the business rules. Requirements: CAPAM-REQ-F-039, CAPAM-REQ-F-041, CAPAM-REQ-F-038. Rules: CAPAM-BR-039, CAPAM-BR-040, CAPAM-BR-042. After: CAPAM-C05-T1.
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: CAPAM-BR-039.
- [ ] CAPAM-C05-T3 [business-rules] Implement error handling and messages. Requirements: CAPAM-REQ-F-042, CAPAM-REQ-F-043, CAPAM-REQ-F-044, CAPAM-REQ-F-040. Rules: CAPAM-BR-041, CAPAM-BR-043, CAPAM-BR-044, CAPAM-BR-045. After: CAPAM-C05-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] CAPAM-C05-T4 [api] Build the services behind the screens. Requirements: CAPAM-REQ-F-036, CAPAM-REQ-F-037, CAPAM-REQ-F-045, CAPAM-REQ-N-003. Rules: CAPAM-BR-037, CAPAM-BR-038, CAPAM-BR-046, CAPAM-BR-047. After: CAPAM-C05-T1, CAPAM-C05-T2, CAPAM-C05-T3.
  - CAPAM-BR-037: A message consumer on the account inquiry request queue that handles one message per transaction and commits the reply before taking the next.
  - CAPAM-BR-038: A 5-second receive timeout. With no message in that time, the consumer releases its connections and ends; it is restarted when new requests arrive.
  - CAPAM-BR-046: Publish replies to the fixed destination CARD.DEMO.REPLY.ACCT and ignore the request's reply-to field.
  - CAPAM-BR-047: The reply message contract: 1000-character text, sent within the same transaction as the request was consumed, with the request's message id and correlation id copied so the requester can match it.
- [ ] CAPAM-C05-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: CAPAM-REQ-F-036, CAPAM-REQ-F-037, CAPAM-REQ-F-038, CAPAM-REQ-F-039, CAPAM-REQ-F-040, CAPAM-REQ-F-041, CAPAM-REQ-F-042, CAPAM-REQ-F-043, CAPAM-REQ-F-044, CAPAM-REQ-F-045, CAPAM-REQ-N-003. Criteria: CAPAM-C05-AC-01, CAPAM-C05-AC-02, CAPAM-C05-AC-03, CAPAM-C05-AC-04, CAPAM-C05-AC-05, CAPAM-C05-AC-06, CAPAM-C05-AC-07, CAPAM-C05-AC-08, CAPAM-C05-AC-09, CAPAM-C05-AC-10, CAPAM-C05-AC-11, CAPAM-C05-AC-12, CAPAM-C05-AC-13. Golden cases: CAPAM-C05-GD-01, CAPAM-C05-GD-02, CAPAM-C05-GD-03, CAPAM-C05-GD-04, CAPAM-C05-GD-05, CAPAM-C05-GD-06, CAPAM-C05-GD-07, CAPAM-C05-GD-08, CAPAM-C05-GD-09, CAPAM-C05-GD-10. After: CAPAM-C05-T1, CAPAM-C05-T2, CAPAM-C05-T3, CAPAM-C05-T4.
  - 13 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C05.json: 10 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] CAPAM-C05-T6 [compliance] Review the handling of money. Requirements: CAPAM-REQ-F-036, CAPAM-REQ-F-037, CAPAM-REQ-F-038, CAPAM-REQ-F-039, CAPAM-REQ-F-040, CAPAM-REQ-F-041, CAPAM-REQ-F-042, CAPAM-REQ-F-043, CAPAM-REQ-F-044, CAPAM-REQ-F-045, CAPAM-REQ-N-003. After: CAPAM-C05-T1, CAPAM-C05-T2, CAPAM-C05-T3, CAPAM-C05-T4.
  - Check storage, logs, screens and audit against the rules.
