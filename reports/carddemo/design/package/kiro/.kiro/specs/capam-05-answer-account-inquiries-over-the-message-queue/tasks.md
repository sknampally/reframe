# Implementation plan: Answer account inquiries over the message queue (CAPAM-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 105 of 152, money, security and audit. Money, security or audit, so last: it touches money, reporting only; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. CAPAM-C05-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y (see data-contracts.md).
  - _Requirements: CAPAM-REQ-F-036, CAPAM-REQ-F-037, CAPAM-REQ-F-038, CAPAM-REQ-F-039, CAPAM-REQ-F-040, CAPAM-REQ-F-041, CAPAM-REQ-F-042, CAPAM-REQ-F-043, CAPAM-REQ-F-044, CAPAM-REQ-F-045, CAPAM-REQ-N-003_
- [ ] 2. CAPAM-C05-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: CAPAM-BR-039.
  - _Requirements: CAPAM-REQ-F-039, CAPAM-REQ-F-041, CAPAM-REQ-F-038_
  - _Rules: CAPAM-BR-039, CAPAM-BR-040, CAPAM-BR-042_
  - _After: CAPAM-C05-T1_
- [ ] 3. CAPAM-C05-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-042, CAPAM-REQ-F-043, CAPAM-REQ-F-044, CAPAM-REQ-F-040_
  - _Rules: CAPAM-BR-041, CAPAM-BR-043, CAPAM-BR-044, CAPAM-BR-045_
  - _After: CAPAM-C05-T1_
- [ ] 4. CAPAM-C05-T4 [api] Build the services behind the screens
  - CAPAM-BR-037: A message consumer on the account inquiry request queue that handles one message per transaction and commits the reply before taking the next.
  - CAPAM-BR-038: A 5-second receive timeout. With no message in that time, the consumer releases its connections and ends; it is restarted when new requests arrive.
  - CAPAM-BR-046: Publish replies to the fixed destination CARD.DEMO.REPLY.ACCT and ignore the request's reply-to field.
  - CAPAM-BR-047: The reply message contract: 1000-character text, sent within the same transaction as the request was consumed, with the request's message id and correlation id copied so the requester can match it.
  - _Requirements: CAPAM-REQ-F-036, CAPAM-REQ-F-037, CAPAM-REQ-F-045, CAPAM-REQ-N-003_
  - _Rules: CAPAM-BR-037, CAPAM-BR-038, CAPAM-BR-046, CAPAM-BR-047_
  - _After: CAPAM-C05-T1, CAPAM-C05-T2, CAPAM-C05-T3_
- [ ] 5. CAPAM-C05-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 13 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C05.json: 10 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-036, CAPAM-REQ-F-037, CAPAM-REQ-F-038, CAPAM-REQ-F-039, CAPAM-REQ-F-040, CAPAM-REQ-F-041, CAPAM-REQ-F-042, CAPAM-REQ-F-043, CAPAM-REQ-F-044, CAPAM-REQ-F-045, CAPAM-REQ-N-003_
  - _Criteria: CAPAM-C05-AC-01, CAPAM-C05-AC-02, CAPAM-C05-AC-03, CAPAM-C05-AC-04, CAPAM-C05-AC-05, CAPAM-C05-AC-06, CAPAM-C05-AC-07, CAPAM-C05-AC-08, CAPAM-C05-AC-09, CAPAM-C05-AC-10, CAPAM-C05-AC-11, CAPAM-C05-AC-12, CAPAM-C05-AC-13_
  - _Golden cases: CAPAM-C05-GD-01, CAPAM-C05-GD-02, CAPAM-C05-GD-03, CAPAM-C05-GD-04, CAPAM-C05-GD-05, CAPAM-C05-GD-06, CAPAM-C05-GD-07, CAPAM-C05-GD-08, CAPAM-C05-GD-09, CAPAM-C05-GD-10_
  - _After: CAPAM-C05-T1, CAPAM-C05-T2, CAPAM-C05-T3, CAPAM-C05-T4_
- [ ] 6. CAPAM-C05-T6 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-036, CAPAM-REQ-F-037, CAPAM-REQ-F-038, CAPAM-REQ-F-039, CAPAM-REQ-F-040, CAPAM-REQ-F-041, CAPAM-REQ-F-042, CAPAM-REQ-F-043, CAPAM-REQ-F-044, CAPAM-REQ-F-045, CAPAM-REQ-N-003_
  - _After: CAPAM-C05-T1, CAPAM-C05-T2, CAPAM-C05-T3, CAPAM-C05-T4_
