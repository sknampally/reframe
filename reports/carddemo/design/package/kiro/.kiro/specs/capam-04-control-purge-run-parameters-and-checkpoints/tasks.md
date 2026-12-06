# Implementation plan: Control purge run parameters and checkpoints (CAPAM-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 56 of 152, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Navigate and select from the pending authorization list: they share CIPAUDTY, CIPAUSMY.

- [ ] 1. CAPAM-C04-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CIPAUSMY (see data-contracts.md).
  - Working records it passes or builds: CIPAUDTY.
  - _Requirements: CAPAM-REQ-F-029, CAPAM-REQ-F-030, CAPAM-REQ-F-031, CAPAM-REQ-N-002, CAPAM-REQ-F-032, CAPAM-REQ-F-033, CAPAM-REQ-F-034, CAPAM-REQ-F-035_
- [ ] 2. CAPAM-C04-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CAPAM-REQ-F-030, CAPAM-REQ-F-031_
  - _Rules: CAPAM-BR-031, CAPAM-BR-032_
  - _After: CAPAM-C04-T1_
- [ ] 3. CAPAM-C04-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-032, CAPAM-REQ-F-033, CAPAM-REQ-F-034_
  - _Rules: CAPAM-BR-034, CAPAM-BR-035_
  - _After: CAPAM-C04-T1_
- [ ] 4. CAPAM-C04-T4 [api] Build the scheduled job
  - CAPAM-BR-030: Read the run parameters from the job's parameters or configuration at start-up, take today's date as the run date, and log both.
  - CAPAM-BR-033: Periodic commits of the purge's progress with a recorded restart position (the last account processed), taken after more summaries than the checkpoint frequency and at the end of the run.
  - CAPAM-BR-036: The scheduled job's parameters set checkpoint frequency 1, checkpoint-message frequency 1 and debug 'Y'. Keep them as job configuration, not code.
  - _Requirements: CAPAM-REQ-F-029, CAPAM-REQ-N-002, CAPAM-REQ-F-035_
  - _Rules: CAPAM-BR-030, CAPAM-BR-033, CAPAM-BR-036_
  - _After: CAPAM-C04-T1, CAPAM-C04-T2, CAPAM-C04-T3_
- [ ] 5. CAPAM-C04-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 11 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C04.json: 6 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-029, CAPAM-REQ-F-030, CAPAM-REQ-F-031, CAPAM-REQ-N-002, CAPAM-REQ-F-032, CAPAM-REQ-F-033, CAPAM-REQ-F-034, CAPAM-REQ-F-035_
  - _Criteria: CAPAM-C04-AC-01, CAPAM-C04-AC-02, CAPAM-C04-AC-03, CAPAM-C04-AC-04, CAPAM-C04-AC-05, CAPAM-C04-AC-06, CAPAM-C04-AC-07, CAPAM-C04-AC-08, CAPAM-C04-AC-09, CAPAM-C04-AC-10, CAPAM-C04-AC-11_
  - _Golden cases: CAPAM-C04-GD-01, CAPAM-C04-GD-02, CAPAM-C04-GD-03, CAPAM-C04-GD-04, CAPAM-C04-GD-05, CAPAM-C04-GD-06_
  - _After: CAPAM-C04-T1, CAPAM-C04-T2, CAPAM-C04-T3, CAPAM-C04-T4_
