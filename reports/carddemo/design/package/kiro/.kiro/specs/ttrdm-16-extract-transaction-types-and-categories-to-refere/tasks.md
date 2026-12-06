# Implementation plan: Extract transaction types and categories to reference files (TTRDM-C16)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 70 of 152, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk.

- [ ] 1. TTRDM-C16-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-145, TTRDM-REQ-F-147_
  - _Rules: TTRDM-BR-159, TTRDM-BR-161_
- [ ] 2. TTRDM-C16-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-149_
  - _Rules: TTRDM-BR-160, TTRDM-BR-163_
- [ ] 3. TTRDM-C16-T3 [api] Build the scheduled job
  - TTRDM-BR-156: The first step of the scheduled extract job copies the current transaction type reference file into versioned backup storage that keeps the last 5 versions.
  - TTRDM-BR-157: Once the transaction type backup succeeds, the job copies the current transaction category reference file into its own versioned backup storage that keeps the last 5 versions.
  - TTRDM-BR-158: Only once both backups have succeeded does the job remove the previous transaction type and category reference files, so the new extracts can take their place. An atomic replace that keeps the old file until the new one is ready serves the same purpose.
  - TTRDM-BR-160: The transaction type extract writes fixed-width 60-character records (2-character type code, 50-character description, '00000000'). It writes to a temporary location and publishes the file only when the step completes, removing it if the step fails.
  - TTRDM-BR-162: The transaction category extract writes fixed-width 60-character records (2-character type code, 4-character category code, 50-character description, '0000') in the layout the downstream load expects.
  - _Requirements: TTRDM-REQ-F-142, TTRDM-REQ-F-143, TTRDM-REQ-F-144, TTRDM-REQ-F-146, TTRDM-REQ-F-148_
  - _Rules: TTRDM-BR-156, TTRDM-BR-157, TTRDM-BR-158, TTRDM-BR-160, TTRDM-BR-162_
  - _After: TTRDM-C16-T1, TTRDM-C16-T2_
- [ ] 4. TTRDM-C16-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 11 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C16.json: 10 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-142, TTRDM-REQ-F-143, TTRDM-REQ-F-144, TTRDM-REQ-F-145, TTRDM-REQ-F-146, TTRDM-REQ-F-147, TTRDM-REQ-F-148, TTRDM-REQ-F-149_
  - _Criteria: TTRDM-C16-AC-01, TTRDM-C16-AC-02, TTRDM-C16-AC-03, TTRDM-C16-AC-04, TTRDM-C16-AC-05, TTRDM-C16-AC-06, TTRDM-C16-AC-07, TTRDM-C16-AC-08, TTRDM-C16-AC-09, TTRDM-C16-AC-10, TTRDM-C16-AC-11_
  - _Golden cases: TTRDM-C16-GD-01, TTRDM-C16-GD-02, TTRDM-C16-GD-03, TTRDM-C16-GD-04, TTRDM-C16-GD-05, TTRDM-C16-GD-06, TTRDM-C16-GD-07, TTRDM-C16-GD-08, TTRDM-C16-GD-09, TTRDM-C16-GD-10_
  - _After: TTRDM-C16-T1, TTRDM-C16-T2, TTRDM-C16-T3_
