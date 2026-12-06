# Tasks: Save confirmed account and customer changes (APPA-C16)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 83 of 152, money, security and audit. Money, security or audit, so last: it touches money, personal data, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] APPA-C16-T1 [data] Model the data the capability reads and writes. Requirements: APPA-REQ-F-088, APPA-REQ-F-089.
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
- [ ] APPA-C16-T2 [api] Build the services behind the screens. Requirements: APPA-REQ-F-088, APPA-REQ-F-089. Rules: APPA-BR-118, APPA-BR-119, APPA-BR-120. After: APPA-C16-T1.
  - APPA-BR-118: Save in one transaction with optimistic concurrency: compare a version (or the values as fetched) for both the account and the customer before writing. Write dates as ISO 'YYYY-MM-DD', built from the validated year, month and day parts.
  - APPA-BR-119: Map the validated form fields onto the account and customer entities without changing them, apart from the date and phone formatting. Put each phone number's three parts together as '(AAA)BBB-CCCC' when it is saved.
  - APPA-BR-120: Store phone numbers in the single canonical form '(AAA)PPP-LLLL', and split it back into its three parts when the edit form is loaded, so formatting round-trips cleanly.
- [ ] APPA-C16-T3 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE). Requirements: APPA-REQ-F-088, APPA-REQ-F-089. Rules: APPA-BR-118, APPA-BR-119, APPA-BR-120. After: APPA-C16-T2.
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - text "Phone 1 (optional)": Optional (all blank is accepted); otherwise 'Phone Number 1: Area code must be supplied.', 'Phone Number 1: Area code must be A 3 digit number.', 'Phone Number 1: Area code cannot be zero', 'Phone Number 1: Not valid North America general purpose area code', 'Phone Number 1: Prefix code must be supplied.', 'Phone Number 1: Prefix code must be A 3 digit number.', 'Phone Number 1: Prefix code cannot be zero', 'Phone Number 1: Line number code must be supplied.', 'Phone Number 1: Line number code must be A 4 digit number.', 'Phone Number 1: Line number code cannot be zero'
  - button "Save changes": Changed meanwhile: 'Record changed by some one else. Please review' and the form reloads the current values
- [ ] APPA-C16-T4 [test-generation] Write a test for every acceptance criterion. Requirements: APPA-REQ-F-088, APPA-REQ-F-089. Criteria: APPA-C16-AC-01, APPA-C16-AC-02. After: APPA-C16-T1, APPA-C16-T2, APPA-C16-T3.
  - 2 acceptance criteria, each a test named by its ID.
- [ ] APPA-C16-T5 [compliance] Review the handling of money, personal data. Requirements: APPA-REQ-F-088, APPA-REQ-F-089. After: APPA-C16-T1, APPA-C16-T2, APPA-C16-T3.
  - Check storage, logs, screens and audit against the rules.
