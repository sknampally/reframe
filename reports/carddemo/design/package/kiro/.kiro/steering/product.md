---
inclusion: always
---

# Product: aws-carddemo, modernized

The modernized application, designed by Reframe from the legacy source's reconciled requirements and rules. Signed-off functions are final; the rest are draft.

## Functions

- **Account Administration: Account Data Extraction and Reporting (ADER)**, draft: 4 capabilities
- **Account Administration: Account Profile and Payment Administration (APPA)**, draft: 28 capabilities
- **Account Administration: Master Data Loading and Branch Migration (MDLBM)**, draft: 12 capabilities
- **Account Administration: User Security Profile Management (USPM)**, draft: 12 capabilities
- **Programs not in a business function: Unassigned-Programs (UP)**, draft: 10 capabilities
- **Technical: System Operations and Application Administration (SOAA)**, draft: 7 capabilities
- **Transaction Processing: Account Statement Generation and Delivery (ASGD)**, draft: 6 capabilities
- **Transaction Processing: Card Authorization and Pending Authorization Management (CAPAM)**, draft: 21 capabilities
- **Transaction Processing: Credit Card Record Management (CCRM)**, draft: 13 capabilities
- **Transaction Processing: Daily Transaction Processing and Interest Posting (DTPIP)**, draft: 9 capabilities
- **Transaction Processing: Daily Transaction Reporting and Backup (DTRB)**, draft: 4 capabilities
- **Transaction Processing: Online Transaction Entry and Inquiry (OTEI)**, draft: 9 capabilities
- **Transaction Processing: Transaction Type Reference Data Maintenance (TTRDM)**, draft: 17 capabilities

## Journeys

- J01 Sign in: Sign on with a User ID and password and reach the menu that matches the user type.
- J02 View an account: Look up an account by number and see its account and customer details.
- J03 Update an account: Change an account's and its customer's details and save them after validation and confirmation.
- J04 Pay an account balance: Pay the account's full current balance and have the payment recorded.
- J05 Add a user: Create a new CardDemo user with name, User ID, password and user type.
- J06 Find and update a user: Find a user in the user list and change their security profile.
- J07 Delete a user: Find a user and remove them from the user security file.
- J08 Sign in and open a business function: Get from sign-on to the business function they need through the Main Menu, and sign off when done.
- J09 Sign in as administrator and open an admin function: Reach user or transaction-type maintenance from the Admin Menu and sign off afterwards.
- J10 Request a transaction report: Submit a monthly, yearly or custom-period transaction report job for printing.
- J11 Review pending authorizations and flag fraud: Look up an account's pending card authorizations, inspect the ones in question and mark or unmark them as fraud.
- J12 Find and view a card: Find a credit card by account and/or card number and see its embossed name, expiry date and status.
- J13 Update a card: Change a credit card's embossed name, active status or expiry month and year, and save the change safely.
- J14 Look up a transaction: Find a posted transaction in the transaction list and see all its details.
- J15 Add a transaction: Enter a new card transaction online, have it checked and confirmed, and get its new transaction ID.
- J16 Update or delete transaction types from the list: Find transaction types by code or description and change a type's description or remove an obsolete type.
- J17 Add, change or delete a transaction type: Maintain one transaction type by its code: add a new type, change its description or delete it.
