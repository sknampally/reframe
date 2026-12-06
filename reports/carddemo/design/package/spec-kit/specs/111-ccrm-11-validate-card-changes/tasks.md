# Tasks: Validate card changes (CCRM-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 43 of 152, updates. It changes data, so after the read-only capabilities: it touches card data, personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CCRM-C11-T1 [data] Model the data the capability reads and writes. Requirements: CCRM-REQ-F-111, CCRM-REQ-F-112, CCRM-REQ-F-113, CCRM-REQ-F-114, CCRM-REQ-F-115, CCRM-REQ-F-116, CCRM-REQ-F-117.
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
- [ ] CCRM-C11-T2 [business-rules] Implement the business rules. Requirements: CCRM-REQ-F-111, CCRM-REQ-F-112, CCRM-REQ-F-113, CCRM-REQ-F-114, CCRM-REQ-F-115, CCRM-REQ-F-116, CCRM-REQ-F-117. Rules: CCRM-BR-123, CCRM-BR-124, CCRM-BR-125, CCRM-BR-126, CCRM-BR-127, CCRM-BR-128, CCRM-BR-129, CCRM-BR-130, CCRM-BR-131. After: CCRM-C11-T1.
  - Keep each business rule exactly as specified.
- [ ] CCRM-C11-T3 [api] Build the services behind the screens. Requirements: CCRM-REQ-F-111, CCRM-REQ-F-112, CCRM-REQ-F-113, CCRM-REQ-F-114, CCRM-REQ-F-115, CCRM-REQ-F-116, CCRM-REQ-F-117. Rules: CCRM-BR-123, CCRM-BR-124, CCRM-BR-125, CCRM-BR-126, CCRM-BR-127, CCRM-BR-128, CCRM-BR-129, CCRM-BR-130, CCRM-BR-131. After: CCRM-C11-T1, CCRM-C11-T2.
  - Expose the rules as the service the screens call.
- [ ] CCRM-C11-T4 [ui-modernization] Build the screen Edit card (S-CARD-EDIT). Requirements: CCRM-REQ-F-111, CCRM-REQ-F-112, CCRM-REQ-F-113, CCRM-REQ-F-114, CCRM-REQ-F-115, CCRM-REQ-F-116, CCRM-REQ-F-117. Rules: CCRM-BR-123, CCRM-BR-124, CCRM-BR-125, CCRM-BR-126, CCRM-BR-127, CCRM-BR-128, CCRM-BR-129, CCRM-BR-130, CCRM-BR-131. After: CCRM-C11-T2, CCRM-C11-T3.
  - To the prototype: ui-reference/index.html#/S-CARD-EDIT.
  - form "Card details"
  - select "Expiry month": 'Card expiry month must be between 1 and 12'.
  - number "Expiry year": 1950 to 2099: 'Invalid card expiry year'.
  - message "Errors to fix": 'No change detected with respect to values fetched.' when nothing changed; the first failing field's message is shown first.
  - button "Save changes"
- [ ] CCRM-C11-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: CCRM-REQ-F-111, CCRM-REQ-F-112, CCRM-REQ-F-113, CCRM-REQ-F-114, CCRM-REQ-F-115, CCRM-REQ-F-116, CCRM-REQ-F-117. Criteria: CCRM-C11-AC-01, CCRM-C11-AC-02, CCRM-C11-AC-03, CCRM-C11-AC-04, CCRM-C11-AC-05, CCRM-C11-AC-06, CCRM-C11-AC-07, CCRM-C11-AC-08, CCRM-C11-AC-09, CCRM-C11-AC-10, CCRM-C11-AC-11, CCRM-C11-AC-12, CCRM-C11-AC-13, CCRM-C11-AC-14. Golden cases: CCRM-C11-GD-01, CCRM-C11-GD-02, CCRM-C11-GD-03, CCRM-C11-GD-04, CCRM-C11-GD-05, CCRM-C11-GD-06, CCRM-C11-GD-07, CCRM-C11-GD-08, CCRM-C11-GD-09, CCRM-C11-GD-10, CCRM-C11-GD-11, CCRM-C11-GD-12, CCRM-C11-GD-13, CCRM-C11-GD-14, CCRM-C11-GD-15, CCRM-C11-GD-16, CCRM-C11-GD-17, CCRM-C11-GD-18, CCRM-C11-GD-19, CCRM-C11-GD-20, CCRM-C11-GD-21. After: CCRM-C11-T1, CCRM-C11-T2, CCRM-C11-T3, CCRM-C11-T4.
  - 14 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C11.json: 21 cases, 17 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] CCRM-C11-T6 [compliance] Review the handling of card data, personal data. Requirements: CCRM-REQ-F-111, CCRM-REQ-F-112, CCRM-REQ-F-113, CCRM-REQ-F-114, CCRM-REQ-F-115, CCRM-REQ-F-116, CCRM-REQ-F-117. After: CCRM-C11-T1, CCRM-C11-T2, CCRM-C11-T3, CCRM-C11-T4.
  - Check storage, logs, screens and audit against the rules.
