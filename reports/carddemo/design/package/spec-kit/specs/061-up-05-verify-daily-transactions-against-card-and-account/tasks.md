# Tasks: Verify daily transactions against card and account (UP-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 55 of 152, updates. It changes data, so after the read-only capabilities: it touches card data, reporting only; medium risk. Follows Find the account to update: they share CVACT01Y, CVACT03Y, CVCUS01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] UP-C05-T1 [data] Model the data the capability reads and writes. Requirements: UP-REQ-F-019, UP-REQ-F-020, UP-REQ-F-021, UP-REQ-F-022, UP-REQ-F-023, UP-REQ-F-024, UP-REQ-F-025, UP-REQ-F-026, UP-REQ-F-027, UP-REQ-F-028, UP-REQ-F-029, UP-REQ-F-030, UP-REQ-F-031.
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA06Y (see data-contracts.md).
  - Working records it passes or builds: CVACT02Y, CVCUS01Y, CVTRA05Y.
- [ ] UP-C05-T2 [business-rules] Implement the business rules. Requirements: UP-REQ-F-024, UP-REQ-F-026, UP-REQ-F-020. Rules: UP-BR-022, UP-BR-026, UP-BR-028. After: UP-C05-T1.
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: UP-BR-022.
- [ ] UP-C05-T3 [business-rules] Implement error handling and messages. Requirements: UP-REQ-F-028, UP-REQ-F-029, UP-REQ-F-030, UP-REQ-F-031, UP-REQ-F-021, UP-REQ-F-023. Rules: UP-BR-023, UP-BR-025, UP-BR-031, UP-BR-032, UP-BR-033, UP-BR-034. After: UP-C05-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] UP-C05-T4 [api] Build the service. Requirements: UP-REQ-F-019, UP-REQ-F-022, UP-REQ-F-025, UP-REQ-F-027. Rules: UP-BR-021, UP-BR-024, UP-BR-027, UP-BR-029, UP-BR-030. After: UP-C05-T1, UP-C05-T2, UP-C05-T3.
  - UP-BR-021: A batch step (or service call per batch) that streams the day's incoming transactions one at a time until none remain, logging start and end markers.
  - UP-BR-024: A keyed lookup of the card number in the card cross-reference to get its account and customer.
  - UP-BR-027: A keyed lookup of the cross-referenced account number in the account store.
  - UP-BR-029: After the last transaction, release all data sources, log the end marker and finish with a success status.
  - UP-BR-030: The legacy loop re-checks the last transaction at end of input, so its lookup messages appear twice; the new step should check each transaction once, and any equivalence test against legacy output must allow for this duplicate.
- [ ] UP-C05-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: UP-REQ-F-019, UP-REQ-F-020, UP-REQ-F-021, UP-REQ-F-022, UP-REQ-F-023, UP-REQ-F-024, UP-REQ-F-025, UP-REQ-F-026, UP-REQ-F-027, UP-REQ-F-028, UP-REQ-F-029, UP-REQ-F-030, UP-REQ-F-031. Criteria: UP-C05-AC-01, UP-C05-AC-02, UP-C05-AC-03, UP-C05-AC-04, UP-C05-AC-05, UP-C05-AC-06, UP-C05-AC-07, UP-C05-AC-08, UP-C05-AC-09, UP-C05-AC-10, UP-C05-AC-11, UP-C05-AC-12, UP-C05-AC-13, UP-C05-AC-14. Golden cases: UP-C05-GD-01, UP-C05-GD-02, UP-C05-GD-03, UP-C05-GD-04, UP-C05-GD-05, UP-C05-GD-06, UP-C05-GD-07, UP-C05-GD-08, UP-C05-GD-09, UP-C05-GD-10. After: UP-C05-T1, UP-C05-T2, UP-C05-T3, UP-C05-T4.
  - 14 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/UP-C05.json: 10 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] UP-C05-T6 [compliance] Review the handling of card data. Requirements: UP-REQ-F-019, UP-REQ-F-020, UP-REQ-F-021, UP-REQ-F-022, UP-REQ-F-023, UP-REQ-F-024, UP-REQ-F-025, UP-REQ-F-026, UP-REQ-F-027, UP-REQ-F-028, UP-REQ-F-029, UP-REQ-F-030, UP-REQ-F-031. After: UP-C05-T1, UP-C05-T2, UP-C05-T3, UP-C05-T4.
  - Check storage, logs, screens and audit against the rules.
