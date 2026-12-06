# Implementation plan: View pending authorization detail (CAPAM-C14)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 136 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y.

- [ ] 1. CAPAM-C14-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y.
  - _Requirements: CAPAM-REQ-F-111, CAPAM-REQ-F-112, CAPAM-REQ-F-113, CAPAM-REQ-F-114, CAPAM-REQ-F-115, CAPAM-REQ-F-116, CAPAM-REQ-F-117, CAPAM-REQ-F-118, CAPAM-REQ-F-119, CAPAM-REQ-F-120, CAPAM-REQ-F-121, CAPAM-REQ-F-122, CAPAM-REQ-F-123, CAPAM-REQ-F-124, CAPAM-REQ-F-125, CAPAM-REQ-F-126_
- [ ] 2. CAPAM-C14-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CAPAM-REQ-F-112, CAPAM-REQ-F-116_
  - _Rules: CAPAM-BR-122, CAPAM-BR-127, CAPAM-BR-128_
  - _After: CAPAM-C14-T1_
- [ ] 3. CAPAM-C14-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-117, CAPAM-REQ-F-118, CAPAM-REQ-F-119, CAPAM-REQ-F-120, CAPAM-REQ-F-121, CAPAM-REQ-F-122, CAPAM-REQ-F-123, CAPAM-REQ-F-124_
  - _Rules: CAPAM-BR-129, CAPAM-BR-130, CAPAM-BR-131, CAPAM-BR-132, CAPAM-BR-133, CAPAM-BR-134, CAPAM-BR-135, CAPAM-BR-136_
  - _After: CAPAM-C14-T1_
- [ ] 4. CAPAM-C14-T4 [api] Build the services behind the screens
  - CAPAM-BR-124: Every show, refresh, next and fraud switch looks up the authorization through its account: first a keyed lookup of the account's pending authorization summary by account number, then the authorization by its key within that account only. Never fetch an authorization by its key alone.
  - CAPAM-BR-125: The pending authorization store needs a keyed lookup of the account summary by account number. When the summary is found, the account's authorizations are available. Access is read-only, through the same data service that the list screen uses.
  - CAPAM-BR-126: Authorizations are a child collection of the account summary, keyed by authorization key (date and time), so the selected one can be read directly. 'Next' needs an ordered read, in stored order, of the authorization after the current key within the same account.
  - _Requirements: CAPAM-REQ-F-114, CAPAM-REQ-F-115_
  - _Rules: CAPAM-BR-124, CAPAM-BR-125, CAPAM-BR-126_
  - _After: CAPAM-C14-T1, CAPAM-C14-T2, CAPAM-C14-T3_
- [ ] 5. CAPAM-C14-T5 [ui-modernization] Build the screen Authorization details (S-AUTH-DETAIL)
  - To the prototype: ui-reference/index.html#/S-AUTH-DETAIL.
  - page "Authorization details": Opens only for a selected authorization of a valid account; otherwise the details stay blank and the page says to choose an authorization from the list.
  - display "Card number"
  - display "Date"
  - display "Time"
  - display "Amount"
  - display "Response"
  - display "Reason"
  - display "Card expiry"
  - display "Fraud status"
  - button "Next authorization": Disabled on the account's last authorization, with a note that there are no more.
  - button "Refresh"
  - message "Page message": Only the shortcuts shown act; any other key reloads the selected authorization and says 'Invalid key pressed. Please see below...'.
  - _Requirements: CAPAM-REQ-F-112, CAPAM-REQ-F-113, CAPAM-REQ-F-116, CAPAM-REQ-F-117, CAPAM-REQ-F-118, CAPAM-REQ-F-119, CAPAM-REQ-F-120, CAPAM-REQ-F-121, CAPAM-REQ-F-122, CAPAM-REQ-F-123, CAPAM-REQ-F-124, CAPAM-REQ-F-125, CAPAM-REQ-F-126, CAPAM-REQ-F-111_
  - _Rules: CAPAM-BR-121, CAPAM-BR-122, CAPAM-BR-123, CAPAM-BR-127, CAPAM-BR-128, CAPAM-BR-129, CAPAM-BR-130, CAPAM-BR-131, CAPAM-BR-132, CAPAM-BR-133, CAPAM-BR-134, CAPAM-BR-135, CAPAM-BR-136, CAPAM-BR-137, CAPAM-BR-138_
  - _After: CAPAM-C14-T2, CAPAM-C14-T3, CAPAM-C14-T4_
- [ ] 6. CAPAM-C14-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 21 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C14.json: 19 cases, 9 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-111, CAPAM-REQ-F-112, CAPAM-REQ-F-113, CAPAM-REQ-F-114, CAPAM-REQ-F-115, CAPAM-REQ-F-116, CAPAM-REQ-F-117, CAPAM-REQ-F-118, CAPAM-REQ-F-119, CAPAM-REQ-F-120, CAPAM-REQ-F-121, CAPAM-REQ-F-122, CAPAM-REQ-F-123, CAPAM-REQ-F-124, CAPAM-REQ-F-125, CAPAM-REQ-F-126_
  - _Criteria: CAPAM-C14-AC-01, CAPAM-C14-AC-02, CAPAM-C14-AC-03, CAPAM-C14-AC-04, CAPAM-C14-AC-05, CAPAM-C14-AC-06, CAPAM-C14-AC-07, CAPAM-C14-AC-08, CAPAM-C14-AC-09, CAPAM-C14-AC-10, CAPAM-C14-AC-11, CAPAM-C14-AC-12, CAPAM-C14-AC-13, CAPAM-C14-AC-14, CAPAM-C14-AC-15, CAPAM-C14-AC-16, CAPAM-C14-AC-17, CAPAM-C14-AC-18, CAPAM-C14-AC-19, CAPAM-C14-AC-20, CAPAM-C14-AC-21_
  - _Golden cases: CAPAM-C14-GD-01, CAPAM-C14-GD-02, CAPAM-C14-GD-03, CAPAM-C14-GD-04, CAPAM-C14-GD-05, CAPAM-C14-GD-06, CAPAM-C14-GD-07, CAPAM-C14-GD-08, CAPAM-C14-GD-09, CAPAM-C14-GD-10, CAPAM-C14-GD-11, CAPAM-C14-GD-12, CAPAM-C14-GD-13, CAPAM-C14-GD-14, CAPAM-C14-GD-15, CAPAM-C14-GD-16, CAPAM-C14-GD-17, CAPAM-C14-GD-18, CAPAM-C14-GD-19_
  - _After: CAPAM-C14-T1, CAPAM-C14-T2, CAPAM-C14-T3, CAPAM-C14-T4, CAPAM-C14-T5_
- [ ] 7. CAPAM-C14-T7 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-111, CAPAM-REQ-F-112, CAPAM-REQ-F-113, CAPAM-REQ-F-114, CAPAM-REQ-F-115, CAPAM-REQ-F-116, CAPAM-REQ-F-117, CAPAM-REQ-F-118, CAPAM-REQ-F-119, CAPAM-REQ-F-120, CAPAM-REQ-F-121, CAPAM-REQ-F-122, CAPAM-REQ-F-123, CAPAM-REQ-F-124, CAPAM-REQ-F-125, CAPAM-REQ-F-126_
  - _After: CAPAM-C14-T1, CAPAM-C14-T2, CAPAM-C14-T3, CAPAM-C14-T4, CAPAM-C14-T5_
