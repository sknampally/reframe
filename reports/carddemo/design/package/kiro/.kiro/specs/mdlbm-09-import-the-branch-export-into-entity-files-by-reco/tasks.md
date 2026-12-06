# Implementation plan: Import the branch export into entity files by record type (MDLBM-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 96 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. MDLBM-C09-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT02Y, CVACT03Y, CVCUS01Y, CVEXPORT, CVTRA05Y (see data-contracts.md).
  - _Requirements: MDLBM-REQ-F-026, MDLBM-REQ-F-027, MDLBM-REQ-F-028, MDLBM-REQ-F-029, MDLBM-REQ-F-030, MDLBM-REQ-F-031, MDLBM-REQ-F-032, MDLBM-REQ-F-033, MDLBM-REQ-F-034, MDLBM-REQ-F-035_
- [ ] 2. MDLBM-C09-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: MDLBM-REQ-F-027, MDLBM-REQ-F-028, MDLBM-REQ-F-034, MDLBM-REQ-F-035, MDLBM-REQ-F-033_
  - _Rules: MDLBM-BR-030, MDLBM-BR-031, MDLBM-BR-032, MDLBM-BR-033, MDLBM-BR-034, MDLBM-BR-036, MDLBM-BR-038, MDLBM-BR-040, MDLBM-BR-042, MDLBM-BR-043, MDLBM-BR-044, MDLBM-BR-045, MDLBM-BR-046_
  - _After: MDLBM-C09-T1_
- [ ] 3. MDLBM-C09-T3 [api] Build the scheduled job
  - MDLBM-BR-029: A scheduled import job reads the export and creates fresh customer, account, cross-reference and transaction outputs plus an error report, as staging tables or files. The outputs are created per run and discarded if the run fails.
  - MDLBM-BR-030: Stream the export in sequence-number order until it is exhausted, increment a records-read counter for each record, and dispatch on the record-type field.
  - MDLBM-BR-033: A customer mapper copies the exported customer fields one-to-one into a new customer row and leaves every other column null or empty.
  - MDLBM-BR-034: Type 'C' records go to the customer writer, and the customer counter is incremented after the write succeeds.
  - MDLBM-BR-035: An account mapper copies the exported account fields one-to-one into a new account row and leaves every other column null or empty.
  - MDLBM-BR-036: Type 'A' records go to the account writer, and the account counter is incremented after the write succeeds.
  - MDLBM-BR-037: A cross-reference mapper copies card number, customer ID and account ID one-to-one.
  - MDLBM-BR-038: Type 'X' records go to the cross-reference writer, and the cross-reference counter is incremented after the write succeeds.
  - MDLBM-BR-039: A transaction mapper copies the exported transaction fields and both timestamps one-to-one, keeping amount precision.
  - MDLBM-BR-040: Type 'T' records go to the transaction writer, and the transaction counter is incremented after the write succeeds.
  - MDLBM-BR-041: A card mapper copies card number, account ID, CVV, embossed name, expiry date and active status one-to-one.
  - MDLBM-BR-042: Type 'D' records go to the card output writer, and the card counter is incremented after the write succeeds.
  - _Requirements: MDLBM-REQ-F-026, MDLBM-REQ-F-029, MDLBM-REQ-F-030, MDLBM-REQ-F-031, MDLBM-REQ-F-032_
  - _Rules: MDLBM-BR-029, MDLBM-BR-035, MDLBM-BR-036, MDLBM-BR-037, MDLBM-BR-038, MDLBM-BR-039, MDLBM-BR-040, MDLBM-BR-041, MDLBM-BR-042_
  - _After: MDLBM-C09-T1, MDLBM-C09-T2_
- [ ] 4. MDLBM-C09-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 20 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/MDLBM-C09.json: 17 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: MDLBM-REQ-F-026, MDLBM-REQ-F-027, MDLBM-REQ-F-028, MDLBM-REQ-F-029, MDLBM-REQ-F-030, MDLBM-REQ-F-031, MDLBM-REQ-F-032, MDLBM-REQ-F-033, MDLBM-REQ-F-034, MDLBM-REQ-F-035_
  - _Criteria: MDLBM-C09-AC-01, MDLBM-C09-AC-02, MDLBM-C09-AC-03, MDLBM-C09-AC-04, MDLBM-C09-AC-05, MDLBM-C09-AC-06, MDLBM-C09-AC-07, MDLBM-C09-AC-08, MDLBM-C09-AC-09, MDLBM-C09-AC-10, MDLBM-C09-AC-11, MDLBM-C09-AC-12, MDLBM-C09-AC-13, MDLBM-C09-AC-14, MDLBM-C09-AC-15, MDLBM-C09-AC-16, MDLBM-C09-AC-17, MDLBM-C09-AC-18, MDLBM-C09-AC-19, MDLBM-C09-AC-20_
  - _Golden cases: MDLBM-C09-GD-01, MDLBM-C09-GD-02, MDLBM-C09-GD-03, MDLBM-C09-GD-04, MDLBM-C09-GD-05, MDLBM-C09-GD-06, MDLBM-C09-GD-07, MDLBM-C09-GD-08, MDLBM-C09-GD-09, MDLBM-C09-GD-10, MDLBM-C09-GD-11, MDLBM-C09-GD-12, MDLBM-C09-GD-13, MDLBM-C09-GD-14, MDLBM-C09-GD-15, MDLBM-C09-GD-16, MDLBM-C09-GD-17_
  - _After: MDLBM-C09-T1, MDLBM-C09-T2, MDLBM-C09-T3_
- [ ] 5. MDLBM-C09-T5 [compliance] Review the handling of card data, money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: MDLBM-REQ-F-026, MDLBM-REQ-F-027, MDLBM-REQ-F-028, MDLBM-REQ-F-029, MDLBM-REQ-F-030, MDLBM-REQ-F-031, MDLBM-REQ-F-032, MDLBM-REQ-F-033, MDLBM-REQ-F-034, MDLBM-REQ-F-035_
  - _After: MDLBM-C09-T1, MDLBM-C09-T2, MDLBM-C09-T3_
