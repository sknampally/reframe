# aws-carddemo modernization constitution

## Non-negotiables

1. The legacy source is read-only; it is the reference, never changed.
2. Data is synthetic only; no production or personal data in code, tests or logs.
3. Every requirement, rule, acceptance criterion and task keeps its ID, so the build stays traceable to the legacy source (traceability.md).
4. The target stack is the engineer's: Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.
5. Final capabilities (signed off) are built to as written; draft ones are confirmed with the owner first.
6. Order of replacement: the order below, from each capability's risk and what it touches (P4-12): read-only first, then updates, then money, security and audit; capabilities that share data or screens are built together. Draft ones are confirmed with the owner first.
7. A business rule is kept exactly; a historical artifact is carried only after asking.

## Roles

- `business-rules`: Implements the capability's business rules and requirements exactly as specified, in the service layer.
- `ui-modernization`: Builds the modern screens to the prototype in ui-reference/ and the screen specifications.
- `data`: Models the data contracts on the target stack: tables, entities and their types.
- `api`: Builds the services and scheduled jobs the capability runs as, from the design notes.
- `test-generation`: Writes an automated test for every acceptance criterion, named by its ID.
- `compliance`: Reviews capabilities that touch money, card data, personal data, security or audit.

## Order of replacement

1. APPA-C21 Enter and check the account to view (read-only): Read-only, so first: it touches nothing on the list; low risk.
2. DTRB-C03 Control the report by its date range (read-only): Read-only, so first: it touches reporting only; low risk. Follows Enter and check the account to view: they share CVACT03Y.
3. OTEI-C03 Select a transaction from the list (read-only): Read-only, so first: it touches reporting only; low risk. Follows Enter and check the account to view: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
4. TTRDM-C02 Browse and filter the transaction type list (read-only): Read-only, so first: it touches reporting only; low risk. Follows Enter and check the account to view: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
5. TTRDM-C04 Browse and filter the transaction type list (read-only): Read-only, so first: it touches reporting only; low risk. Follows Enter and check the account to view: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
6. TTRDM-C07 Look up a transaction type for maintenance (read-only): Read-only, so first: it touches nothing on the list; low risk. Follows Enter and check the account to view: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
7. TTRDM-C09 Look up a transaction type (read-only): Read-only, so first: it touches reporting only; low risk. Follows Enter and check the account to view: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
8. TTRDM-C12 Cancel pending work and restart (read-only): Read-only, so first: it touches nothing on the list; low risk. Follows Enter and check the account to view: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
9. TTRDM-C13 Allow only the keys valid at each step (read-only): Read-only, so first: it touches nothing on the list; low risk. Follows Enter and check the account to view: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
10. APPA-C28 Validate dates against a format mask (read-only): Read-only, so first: it touches nothing on the list; low risk.
11. SOAA-C04 Date validation service (read-only): Read-only, so first: it touches nothing on the list; low risk.
12. SOAA-C06 Back up and replicate the FTP test file (read-only): Read-only, so first: it touches nothing on the list; low risk.
13. ASGD-C05 Run statement production and write the statement reports (read-only): Read-only, so first: it touches reporting only; low risk.
14. ASGD-C06 Publish statements as PDF (read-only): Read-only, so first: it touches reporting only; low risk.
15. CAPAM-C06 Answer system date and time inquiries over the message queue (read-only): Read-only, so first: it touches reporting only; low risk.
16. OTEI-C09 Validate a date (read-only): Read-only, so first: it touches nothing on the list; low risk.
17. UP-C01 Build a screen map (read-only): Read-only, so first: it touches nothing on the list; low risk.
18. UP-C06 Convert a date between compact and dashed formats (read-only): Read-only, so first: it touches nothing on the list; low risk.
19. UP-C07 Pause processing for a set interval (read-only): Read-only, so first: it touches nothing on the list; low risk.
20. UP-C08 Set up transaction file generation groups (read-only): Read-only, so first: it touches nothing on the list; low risk.
21. UP-C09 Produce the catalog listing report (read-only): Read-only, so first: it touches reporting only; low risk.
22. UP-C10 Build the transaction alternate index (read-only): Read-only, so first: it touches nothing on the list; low risk.
23. APPA-C06 Find the account to update (updates): It changes data, so after the read-only capabilities: it touches personal data; medium risk.
24. APPA-C09 Validate account and birth dates (updates): It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-UPDATE.
25. APPA-C10 Validate names and address (updates): It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-UPDATE.
26. APPA-C11 Validate yes/no indicators (updates): It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-UPDATE.
27. APPA-C12 Validate required numeric entries (updates): It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-UPDATE.
28. APPA-C14 Validate phone numbers (updates): It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-UPDATE.
29. APPA-C15 Report validation errors (updates): It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-UPDATE.
30. APPA-C18 Validate customer profile changes (updates): It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-UPDATE.
31. APPA-C20 Control the account update dialogue and its keys (updates): It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-UPDATE.
32. CAPAM-C12 Navigate and select from the pending authorization list (updates): It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y.
33. CAPAM-C13 View authorization details and mark fraud (updates): It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y.
34. CCRM-C02 Page through the credit card list (updates): It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
35. CCRM-C03 Select a card from the list to view or update (updates): It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
36. CCRM-C04 Enter and leave the credit card list (updates): It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
37. CCRM-C05 View a credit card's details (updates): It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
38. CCRM-C06 View card details (updates): It changes data, so after the read-only capabilities: it touches card data, personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
39. CCRM-C07 Find a card to update (updates): It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
40. CCRM-C08 Change card details (updates): It changes data, so after the read-only capabilities: it touches card data, personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
41. CCRM-C09 Save confirmed card changes (updates): It changes data, so after the read-only capabilities: it touches card data, personal data, record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
42. CCRM-C10 Fetch a card for editing (updates): It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
43. CCRM-C11 Validate card changes (updates): It changes data, so after the read-only capabilities: it touches card data, personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
44. CCRM-C12 Save confirmed card changes (updates): It changes data, so after the read-only capabilities: it touches card data, personal data, record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
45. CCRM-C13 Navigate and leave the card update screen (updates): It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
46. OTEI-C05 Identify the account and card for a new transaction (updates): It changes data, so after the read-only capabilities: it touches card data, personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVACT01Y, CVACT03Y.
47. TTRDM-C03 Update or delete a transaction type from the list (updates): It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
48. TTRDM-C05 Update a transaction type description from the list (updates): It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
49. TTRDM-C06 Delete a transaction type from the list (updates): It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
50. TTRDM-C08 Edit, confirm and cancel transaction type changes on the maintenance screen (updates): It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
51. TTRDM-C10 Change or add a transaction type description (updates): It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
52. TTRDM-C11 Delete a transaction type (updates): It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
53. UP-C03 List the card cross-reference (updates): It changes data, so after the read-only capabilities: it touches card data, reporting only; medium risk. Follows Find the account to update: they share CVACT03Y.
54. UP-C04 List the customer master (updates): It changes data, so after the read-only capabilities: it touches personal data, reporting only; medium risk. Follows Find the account to update: they share CVCUS01Y.
55. UP-C05 Verify daily transactions against card and account (updates): It changes data, so after the read-only capabilities: it touches card data, reporting only; medium risk. Follows Find the account to update: they share CVACT01Y, CVACT03Y, CVCUS01Y.
56. CAPAM-C04 Control purge run parameters and checkpoints (updates): It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Navigate and select from the pending authorization list: they share CIPAUDTY, CIPAUSMY.
57. CAPAM-C19 Unload pending authorization summaries and details to extract files (updates): It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Navigate and select from the pending authorization list: they share CIPAUDTY, CIPAUSMY.
58. TTRDM-C01 Batch maintenance of transaction types (updates): It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Update or delete a transaction type from the list: they share TRANSACTION_TYPE.
59. MDLBM-C01 Reload the account master from the account flat file (updates): It changes data, so after the read-only capabilities: it touches record updates; medium risk.
60. MDLBM-C02 Reload the card master and its account index (updates): It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk.
61. MDLBM-C03 Reload the customer master from the customer flat file (updates): It changes data, so after the read-only capabilities: it touches personal data, record updates; medium risk.
62. MDLBM-C04 Index the card cross-reference by account (updates): It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk.
63. MDLBM-C12 Load card cross-reference into keyed store (updates): It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk.
64. CAPAM-C20 Run the pending authorization database unload job (updates): It changes data, so after the read-only capabilities: it touches card data; medium risk.
65. CAPAM-C21 Run the pending authorization GSAM unload job (updates): It changes data, so after the read-only capabilities: it touches card data; medium risk.
66. DTPIP-C08 Combine and reload the transaction master (updates): It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk.
67. DTRB-C02 Select the period's transactions sorted by card (updates): It changes data, so after the read-only capabilities: it touches card data, reporting only; medium risk.
68. TTRDM-C14 Set up reference data backup generations (updates): It changes data, so after the read-only capabilities: it touches record updates; medium risk.
69. TTRDM-C15 Run batch transaction type maintenance (updates): It changes data, so after the read-only capabilities: it touches record updates; medium risk.
70. TTRDM-C16 Extract transaction types and categories to reference files (updates): It changes data, so after the read-only capabilities: it touches record updates; medium risk.
71. TTRDM-C17 Load transaction types and categories into keyed files (updates): It changes data, so after the read-only capabilities: it touches record updates; medium risk.
72. ADER-C01 Extract account master into account extract file (money, security and audit): Money, security or audit, so last: it touches money, reporting only; high risk.
73. ADER-C02 Build account balance array record (money, security and audit): Money, security or audit, so last: it touches money, reporting only; high risk. Follows Extract account master into account extract file: they share CODATECN, CVACT01Y.
74. ADER-C03 Write variable-length account status and balance records (money, security and audit): Money, security or audit, so last: it touches money, reporting only; high risk. Follows Extract account master into account extract file: they share CODATECN, CVACT01Y.
75. APPA-C01 Find the account to update (money, security and audit): Money, security or audit, so last: it touches security; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
76. APPA-C02 Keep fetched details as the change baseline (money, security and audit): Money, security or audit, so last: it touches card data, money, personal data, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
77. APPA-C03 Enter changes to account and customer details (money, security and audit): Money, security or audit, so last: it touches card data, money, personal data, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
78. APPA-C04 Validate entered changes before saving (money, security and audit): Money, security or audit, so last: it touches money, personal data, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
79. APPA-C05 Move through the account update dialogue (money, security and audit): Money, security or audit, so last: it touches money; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
80. APPA-C07 Edit account and customer details (money, security and audit): Money, security or audit, so last: it touches money, personal data; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
81. APPA-C08 Detect changes and decide whether to validate (money, security and audit): Money, security or audit, so last: it touches money, personal data; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
82. APPA-C13 Validate account amounts (money, security and audit): Money, security or audit, so last: it touches money; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
83. APPA-C16 Save confirmed account and customer changes (money, security and audit): Money, security or audit, so last: it touches money, personal data, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
84. APPA-C17 Fetch account and customer for update (money, security and audit): Money, security or audit, so last: it touches money, personal data; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
85. APPA-C19 Confirm and save account and customer changes (money, security and audit): Money, security or audit, so last: it touches money, personal data, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
86. APPA-C22 Navigate the Account View screen (money, security and audit): Money, security or audit, so last: it touches security; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
87. APPA-C23 Look up and display account and customer details (money, security and audit): Money, security or audit, so last: it touches card data, money, personal data; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
88. APPA-C24 Enter Bill Payment from an active session (money, security and audit): Money, security or audit, so last: it touches security; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
89. APPA-C25 Select account and confirm a bill payment (money, security and audit): Money, security or audit, so last: it touches money; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
90. APPA-C26 Post a full-balance bill payment (money, security and audit): Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
91. APPA-C27 Handle failures while posting a payment (money, security and audit): Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
92. MDLBM-C05 Export the complete branch data set for migration (money, security and audit): Money, security or audit, so last: it touches card data, money, personal data; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
93. MDLBM-C06 Stop the export on any file error (money, security and audit): Money, security or audit, so last: it touches audit; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
94. MDLBM-C07 Report export statistics (money, security and audit): Money, security or audit, so last: it touches audit, reporting only; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
95. MDLBM-C08 Carry sensitive customer and card data through migration in clear (money, security and audit): Money, security or audit, so last: it touches card data, personal data, security; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
96. MDLBM-C09 Import the branch export into entity files by record type (money, security and audit): Money, security or audit, so last: it touches card data, money, personal data, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
97. MDLBM-C10 Stop the import on any file error and leave no partial files (money, security and audit): Money, security or audit, so last: it touches audit, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
98. MDLBM-C11 Report import reconciliation counts (money, security and audit): Money, security or audit, so last: it touches audit, reporting only; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
99. ASGD-C01 Prepare card-ordered transactions for statements (money, security and audit): Money, security or audit, so last: it touches card data, money; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
100. ASGD-C02 Produce one statement per card with holder and account details (money, security and audit): Money, security or audit, so last: it touches card data, money, personal data, reporting only; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
101. ASGD-C03 List the card's transactions and total expenses (money, security and audit): Money, security or audit, so last: it touches card data, money, reporting only; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
102. ASGD-C04 Read master data read-only and stop on file errors (money, security and audit): Money, security or audit, so last: it touches card data, money, personal data, security; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
103. CAPAM-C01 Decide card authorization requests (money, security and audit): Money, security or audit, so last: it touches audit, card data, money, personal data; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
104. CAPAM-C02 Record pending authorizations and account totals (money, security and audit): Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
105. CAPAM-C05 Answer account inquiries over the message queue (money, security and audit): Money, security or audit, so last: it touches money, reporting only; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
106. CAPAM-C07 Decide a card authorization request (money, security and audit): Money, security or audit, so last: it touches card data, money, personal data; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
107. CAPAM-C08 Record the pending authorization (money, security and audit): Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
108. CAPAM-C09 Reply to the authorization request (money, security and audit): Money, security or audit, so last: it touches card data, money; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
109. CAPAM-C10 Look up an account's pending authorization summary (money, security and audit): Money, security or audit, so last: it touches card data, money, personal data; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
110. CAPAM-C11 Page through an account's pending authorizations (money, security and audit): Money, security or audit, so last: it touches card data, money; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
111. DTPIP-C01 Validate daily transactions (money, security and audit): Money, security or audit, so last: it touches card data, money; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
112. DTPIP-C02 Record rejected transactions and signal the run outcome (money, security and audit): Money, security or audit, so last: it touches audit, card data, reporting only; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
113. DTPIP-C03 Post valid transactions to the transaction master (money, security and audit): Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
114. DTPIP-C04 Maintain transaction category balances during posting (money, security and audit): Money, security or audit, so last: it touches money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
115. DTPIP-C05 Update account balances for posted transactions (money, security and audit): Money, security or audit, so last: it touches money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
116. DTPIP-C06 Calculate monthly interest per category balance (money, security and audit): Money, security or audit, so last: it touches card data, money; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
117. DTPIP-C07 Post accumulated interest to accounts (money, security and audit): Money, security or audit, so last: it touches money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
118. OTEI-C01 Require a signed-on session (money, security and audit): Money, security or audit, so last: it touches security; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
119. OTEI-C06 Enter and add a new transaction (money, security and audit): Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
120. OTEI-C07 Check a new transaction entry (money, security and audit): Money, security or audit, so last: it touches card data, money; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
121. OTEI-C08 Confirm and record a new transaction (money, security and audit): Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.
122. USPM-C01 Sign on and route by user type (money, security and audit): Money, security or audit, so last: it touches personal data, security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
123. USPM-C02 Browse the user list (money, security and audit): Money, security or audit, so last: it touches personal data, security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
124. USPM-C03 Choose a user to update or delete (money, security and audit): Money, security or audit, so last: it touches personal data, security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
125. USPM-C04 Add a user (money, security and audit): Money, security or audit, so last: it touches personal data, security, record updates; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
126. USPM-C05 Update a user (money, security and audit): Money, security or audit, so last: it touches personal data, security, record updates; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
127. USPM-C06 Look up a user for update (money, security and audit): Money, security or audit, so last: it touches personal data, security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
128. USPM-C07 Update a user's security profile (money, security and audit): Money, security or audit, so last: it touches personal data, security, record updates; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
129. USPM-C08 Navigate the Update User screen (money, security and audit): Money, security or audit, so last: it touches security, record updates; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
130. USPM-C09 Look up a user for deletion (money, security and audit): Money, security or audit, so last: it touches personal data, security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
131. USPM-C10 Delete a user (money, security and audit): Money, security or audit, so last: it touches security, record updates; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
132. USPM-C11 Navigate the Delete User screen (money, security and audit): Money, security or audit, so last: it touches security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
133. SOAA-C01 Administration menu routing (money, security and audit): Money, security or audit, so last: it touches security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
134. SOAA-C02 Main menu routing (money, security and audit): Money, security or audit, so last: it touches security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
135. SOAA-C03 Transaction report request and submission (money, security and audit): Money, security or audit, so last: it touches reporting only, security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
136. CAPAM-C14 View pending authorization detail (money, security and audit): Money, security or audit, so last: it touches card data, money; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y.
137. CAPAM-C15 Mark or unmark an authorization as fraud (money, security and audit): Money, security or audit, so last: it touches audit, card data, money, personal data, record updates; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y.
138. CCRM-C01 Browse and filter the credit card list (money, security and audit): Money, security or audit, so last: it touches card data, security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
139. DTRB-C04 Print transaction details with page, account and grand totals (money, security and audit): Money, security or audit, so last: it touches card data, money, reporting only; high risk. Follows Find the account to update: they share CVACT03Y.
140. OTEI-C02 Browse and search the transaction list (money, security and audit): Money, security or audit, so last: it touches money, reporting only; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
141. OTEI-C04 View transaction details (money, security and audit): Money, security or audit, so last: it touches card data, money, reporting only; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
142. UP-C02 List the card master (money, security and audit): Money, security or audit, so last: it touches card data, personal data, reporting only; high risk. Follows Navigate the Account View screen: they share CVACT02Y.
143. CAPAM-C03 Purge expired pending authorizations (money, security and audit): Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Decide card authorization requests: they share CIPAUDTY, CIPAUSMY.
144. CAPAM-C17 Extract pending authorizations to summary and detail files (money, security and audit): Money, security or audit, so last: it touches card data, money; high risk. Follows Decide card authorization requests: they share CIPAUDTY, CIPAUSMY.
145. CAPAM-C18 Load the pending authorization database (money, security and audit): Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Decide card authorization requests: they share CIPAUDTY, CIPAUSMY.
146. ADER-C04 Print sorted transaction category balance report (money, security and audit): Money, security or audit, so last: it touches money, reporting only; high risk.
147. USPM-C12 Load the initial user security files (money, security and audit): Money, security or audit, so last: it touches personal data, security, record updates; high risk.
148. SOAA-C05 Batch file transfer and job submission (money, security and audit): Money, security or audit, so last: it touches security; high risk.
149. SOAA-C07 Secure online transaction CT02 under the CARD profile (money, security and audit): Money, security or audit, so last: it touches audit, security; high risk.
150. CAPAM-C16 Back up the pending authorization database (money, security and audit): Money, security or audit, so last: it touches card data, money; high risk.
151. DTPIP-C09 Reload disclosure group and category balance masters (money, security and audit): Money, security or audit, so last: it touches money, record updates; high risk.
152. DTRB-C01 Back up the transaction master (money, security and audit): Money, security or audit, so last: it touches audit, card data; high risk.

## Technical context

- **Language and version:** .NET serverless APIs on AWS (API Gateway and Lambda)
- **Primary dependencies:** [FILL IN: frameworks and libraries]
- **Storage:** Amazon Aurora PostgreSQL
- **Front end:** Blazor (.NET)
- **Testing:** [FILL IN: test frameworks]
- **Target platform:** [FILL IN: runtime and hosting]
- **Performance goals:** [FILL IN: response times and batch windows]
- **Constraints:** [FILL IN: limits the build must respect]
- **Scale and scope:** [FILL IN: users, volumes, data size]

## House conventions

- Coding standards: [FILL IN: style guide, linters and formatters]
- Naming: [FILL IN: packages, modules, classes, endpoints, tables]
- Error handling and logging: [FILL IN: exception policy, log format, what is never logged (card numbers, personal data)]
- Style reference: [FILL IN: path or link to the house's example screens and code, or its design system]
- Branching and review: [FILL IN: branch naming, pull request rules, who reviews]
- Definition of done: [FILL IN: the checks a task must pass: tests, coverage, review, security scan]

## Conventions

- Keep every ID: name the requirement and rule IDs in a comment where they are implemented, and each acceptance criterion's ID in its test.
- A business rule is kept exactly; formatting may be restyled; error handling keeps its messages word for word; ask before carrying a historical artifact.
- The legacy source is read-only and only for reference. Use synthetic data only, never production or personal data.
- Build a draft capability only after the owner confirms it; build final ones first.
- Money is an exact decimal, never a float; keep each field's precision from the data contracts.
- The screens follow the prototype in the Claude Code form's ui-reference/ and the screen specifications; meet WCAG 2.2 AA.
- A capability is done when its acceptance criteria pass and its golden dataset in golden/ shows no business difference (golden/README.md).
