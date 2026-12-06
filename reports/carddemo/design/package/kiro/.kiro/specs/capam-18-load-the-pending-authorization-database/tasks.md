# Implementation plan: Load the pending authorization database (CAPAM-C18)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 145 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Decide card authorization requests: they share CIPAUDTY, CIPAUSMY.

- [ ] 1. CAPAM-C18-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, IMSFUNCS, PAUTBPCB.
  - _Requirements: CAPAM-REQ-F-153, CAPAM-REQ-F-154, CAPAM-REQ-F-155, CAPAM-REQ-F-156, CAPAM-REQ-F-157, CAPAM-REQ-F-158, CAPAM-REQ-F-159, CAPAM-REQ-F-160, CAPAM-REQ-F-161, CAPAM-REQ-F-162, CAPAM-REQ-F-163, CAPAM-REQ-F-164, CAPAM-REQ-F-165, CAPAM-REQ-F-166, CAPAM-REQ-F-167_
- [ ] 2. CAPAM-C18-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CAPAM-REQ-F-162_
  - _Rules: CAPAM-BR-175_
  - _After: CAPAM-C18-T1_
- [ ] 3. CAPAM-C18-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-156, CAPAM-REQ-F-158, CAPAM-REQ-F-159, CAPAM-REQ-F-160, CAPAM-REQ-F-164, CAPAM-REQ-F-165, CAPAM-REQ-F-166, CAPAM-REQ-F-167_
  - _Rules: CAPAM-BR-169, CAPAM-BR-171, CAPAM-BR-172, CAPAM-BR-173, CAPAM-BR-177, CAPAM-BR-178, CAPAM-BR-179, CAPAM-BR-180_
  - _After: CAPAM-C18-T1_
- [ ] 4. CAPAM-C18-T4 [api] Build the scheduled job
  - CAPAM-BR-166: A batch load job that writes into the live pending authorization store while the online application keeps running. It uses the same data access as the online screens, so its inserts do not conflict with online updates.
  - CAPAM-BR-167: The job takes two inputs: the summary extract and the authorization detail extract that the unload job produces, in that order. Their locations are job parameters.
  - CAPAM-BR-168: Two ordered phases: load all summaries to the end of the summary extract, then load the authorizations. Authorizations depend on their summary already existing, for example through a foreign key from authorization to account summary.
  - CAPAM-BR-170: Insert each summary keyed by account ID. A duplicate-key result is not an error: keep the existing row unchanged (insert-if-absent, not upsert).
  - CAPAM-BR-174: Before inserting an authorization, do a keyed lookup of the account summary by the authorization's account ID. Skip the authorization if the account ID is not numeric or the summary is not found.
  - CAPAM-BR-176: Insert the authorization as a child of the found summary, keyed by account ID plus authorization key. A duplicate key keeps the existing row unchanged (insert-if-absent).
  - _Requirements: CAPAM-REQ-F-153, CAPAM-REQ-F-154, CAPAM-REQ-F-155, CAPAM-REQ-F-157, CAPAM-REQ-F-161, CAPAM-REQ-F-163_
  - _Rules: CAPAM-BR-166, CAPAM-BR-167, CAPAM-BR-168, CAPAM-BR-170, CAPAM-BR-174, CAPAM-BR-176_
  - _After: CAPAM-C18-T1, CAPAM-C18-T2, CAPAM-C18-T3_
- [ ] 5. CAPAM-C18-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 17 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C18.json: 15 cases, 9 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-153, CAPAM-REQ-F-154, CAPAM-REQ-F-155, CAPAM-REQ-F-156, CAPAM-REQ-F-157, CAPAM-REQ-F-158, CAPAM-REQ-F-159, CAPAM-REQ-F-160, CAPAM-REQ-F-161, CAPAM-REQ-F-162, CAPAM-REQ-F-163, CAPAM-REQ-F-164, CAPAM-REQ-F-165, CAPAM-REQ-F-166, CAPAM-REQ-F-167_
  - _Criteria: CAPAM-C18-AC-01, CAPAM-C18-AC-02, CAPAM-C18-AC-03, CAPAM-C18-AC-04, CAPAM-C18-AC-05, CAPAM-C18-AC-06, CAPAM-C18-AC-07, CAPAM-C18-AC-08, CAPAM-C18-AC-09, CAPAM-C18-AC-10, CAPAM-C18-AC-11, CAPAM-C18-AC-12, CAPAM-C18-AC-13, CAPAM-C18-AC-14, CAPAM-C18-AC-15, CAPAM-C18-AC-16, CAPAM-C18-AC-17_
  - _Golden cases: CAPAM-C18-GD-01, CAPAM-C18-GD-02, CAPAM-C18-GD-03, CAPAM-C18-GD-04, CAPAM-C18-GD-05, CAPAM-C18-GD-06, CAPAM-C18-GD-07, CAPAM-C18-GD-08, CAPAM-C18-GD-09, CAPAM-C18-GD-10, CAPAM-C18-GD-11, CAPAM-C18-GD-12, CAPAM-C18-GD-13, CAPAM-C18-GD-14, CAPAM-C18-GD-15_
  - _After: CAPAM-C18-T1, CAPAM-C18-T2, CAPAM-C18-T3, CAPAM-C18-T4_
- [ ] 6. CAPAM-C18-T6 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-153, CAPAM-REQ-F-154, CAPAM-REQ-F-155, CAPAM-REQ-F-156, CAPAM-REQ-F-157, CAPAM-REQ-F-158, CAPAM-REQ-F-159, CAPAM-REQ-F-160, CAPAM-REQ-F-161, CAPAM-REQ-F-162, CAPAM-REQ-F-163, CAPAM-REQ-F-164, CAPAM-REQ-F-165, CAPAM-REQ-F-166, CAPAM-REQ-F-167_
  - _After: CAPAM-C18-T1, CAPAM-C18-T2, CAPAM-C18-T3, CAPAM-C18-T4_
