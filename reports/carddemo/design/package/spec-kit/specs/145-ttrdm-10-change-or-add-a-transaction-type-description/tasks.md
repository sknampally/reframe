# Tasks: Change or add a transaction type description (TTRDM-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 51 of 152, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] TTRDM-C10-T1 [data] Model the data the capability reads and writes. Requirements: TTRDM-REQ-F-112, TTRDM-REQ-F-113, TTRDM-REQ-F-114, TTRDM-REQ-F-115, TTRDM-REQ-F-116, TTRDM-REQ-F-117, TTRDM-REQ-F-118, TTRDM-REQ-F-119, TTRDM-REQ-F-120.
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
- [ ] TTRDM-C10-T2 [business-rules] Implement the business rules. Requirements: TTRDM-REQ-F-112, TTRDM-REQ-F-113, TTRDM-REQ-F-114, TTRDM-REQ-F-115, TTRDM-REQ-F-116, TTRDM-REQ-F-117, TTRDM-REQ-F-118. Rules: TTRDM-BR-125, TTRDM-BR-126, TTRDM-BR-127, TTRDM-BR-128, TTRDM-BR-129, TTRDM-BR-130, TTRDM-BR-131, TTRDM-BR-132. After: TTRDM-C10-T1.
  - Keep each business rule exactly as specified.
- [ ] TTRDM-C10-T3 [business-rules] Implement error handling and messages. Requirements: TTRDM-REQ-F-119, TTRDM-REQ-F-120. Rules: TTRDM-BR-133, TTRDM-BR-134. After: TTRDM-C10-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] TTRDM-C10-T4 [api] Build the services behind the screens. Requirements: TTRDM-REQ-F-112, TTRDM-REQ-F-113, TTRDM-REQ-F-114, TTRDM-REQ-F-115, TTRDM-REQ-F-116, TTRDM-REQ-F-117, TTRDM-REQ-F-118, TTRDM-REQ-F-119, TTRDM-REQ-F-120. Rules: TTRDM-BR-125, TTRDM-BR-126, TTRDM-BR-127, TTRDM-BR-128, TTRDM-BR-129, TTRDM-BR-130, TTRDM-BR-131, TTRDM-BR-132, TTRDM-BR-133, TTRDM-BR-134. After: TTRDM-C10-T1, TTRDM-C10-T2, TTRDM-C10-T3.
  - Expose the rules as the service the screens call.
- [ ] TTRDM-C10-T5 [ui-modernization] Build the screen Transaction type (S-TRAN-TYPE-EDIT). Requirements: TTRDM-REQ-F-112, TTRDM-REQ-F-114, TTRDM-REQ-F-115. Rules: TTRDM-BR-125, TTRDM-BR-127, TTRDM-BR-128, TTRDM-BR-129. After: TTRDM-C10-T2, TTRDM-C10-T3, TTRDM-C10-T4.
  - To the prototype: ui-reference/index.html#/S-TRAN-TYPE-EDIT.
  - text "Description": Required: 'Transaction Desc must be supplied.' Letters, digits and spaces only: 'Transaction Desc can have numbers or alphabets only.' Unchanged: 'No change detected with respect to database values.'
  - button "Save"
- [ ] TTRDM-C10-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: TTRDM-REQ-F-112, TTRDM-REQ-F-113, TTRDM-REQ-F-114, TTRDM-REQ-F-115, TTRDM-REQ-F-116, TTRDM-REQ-F-117, TTRDM-REQ-F-118, TTRDM-REQ-F-119, TTRDM-REQ-F-120. Criteria: TTRDM-C10-AC-01, TTRDM-C10-AC-02, TTRDM-C10-AC-03, TTRDM-C10-AC-04, TTRDM-C10-AC-05, TTRDM-C10-AC-06, TTRDM-C10-AC-07, TTRDM-C10-AC-08, TTRDM-C10-AC-09, TTRDM-C10-AC-10. Golden cases: TTRDM-C10-GD-01, TTRDM-C10-GD-02, TTRDM-C10-GD-03, TTRDM-C10-GD-04, TTRDM-C10-GD-05, TTRDM-C10-GD-06, TTRDM-C10-GD-07, TTRDM-C10-GD-08, TTRDM-C10-GD-09, TTRDM-C10-GD-10, TTRDM-C10-GD-11. After: TTRDM-C10-T1, TTRDM-C10-T2, TTRDM-C10-T3, TTRDM-C10-T4, TTRDM-C10-T5.
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C10.json: 11 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
