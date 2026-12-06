# aws-carddemo, modernized

Build the modernized application from the specifications here. Each capability's specification is in `specs/`; the build tasks, each for a role, are in `tasks.md`; the prototype in `ui-reference/index.html` is the UI to build to; the data contracts are in `data-contracts.md`; `traceability.md` takes every ID back to the legacy source.

## Target stack

- Front end: Blazor (.NET)
- Back end: .NET serverless APIs on AWS (API Gateway and Lambda)
- Data: Amazon Aurora PostgreSQL

Given by the engineer (--stack) on 2026-12-06.

### Target architecture

- Versions: [FILL IN: language, framework and runtime versions]
- Build and dependencies: [FILL IN: build tool, package manager, repository layout]
- Testing: [FILL IN: unit, integration and end-to-end test frameworks, and the command that runs them]
- Hosting and deployment: [FILL IN: where it runs, environments, CI/CD]
- Security: [FILL IN: authentication, authorization, secrets handling]
- Integration: [FILL IN: the systems it calls or is called by, messaging, file transfers]
- Non-functional needs: [FILL IN: response times, volumes, availability, batch windows, retention]

Or put these in `target-architecture.md` in the design context folder and write the package again with `--context`.

## Conventions

- Keep every ID: name the requirement and rule IDs in a comment where they are implemented, and each acceptance criterion's ID in its test.
- A business rule is kept exactly; formatting may be restyled; error handling keeps its messages word for word; ask before carrying a historical artifact.
- The legacy source is read-only and only for reference. Use synthetic data only, never production or personal data.
- Build a draft capability only after the owner confirms it; build final ones first.
- Money is an exact decimal, never a float; keep each field's precision from the data contracts.
- The screens follow the prototype in the Claude Code form's ui-reference/ and the screen specifications; meet WCAG 2.2 AA.
- A capability is done when its acceptance criteria pass and its golden dataset in golden/ shows no business difference (golden/README.md).

## House conventions

- Coding standards: [FILL IN: style guide, linters and formatters]
- Naming: [FILL IN: packages, modules, classes, endpoints, tables]
- Error handling and logging: [FILL IN: exception policy, log format, what is never logged (card numbers, personal data)]
- Style reference: [FILL IN: path or link to the house's example screens and code, or its design system]
- Branching and review: [FILL IN: branch naming, pull request rules, who reviews]
- Definition of done: [FILL IN: the checks a task must pass: tests, coverage, review, security scan]

## Skills

In `.claude/skills/`: `build-capability`, `write-acceptance-tests`, `model-data-contract`, `build-screen`. Fill in their placeholders first; START-HERE.md says how.

## Capabilities

- [ADER-C01 Extract account master into account extract file](specs/ader-01-extract-account-master-into-account-extract-file.md): draft, scheduled job
- [ADER-C02 Build account balance array record](specs/ader-02-build-account-balance-array-record.md): draft, scheduled job
- [ADER-C03 Write variable-length account status and balance records](specs/ader-03-write-variable-length-account-status-and-balance-r.md): draft, scheduled job
- [ADER-C04 Print sorted transaction category balance report](specs/ader-04-print-sorted-transaction-category-balance-report.md): draft, scheduled job
- [APPA-C01 Find the account to update](specs/appa-01-find-the-account-to-update.md): draft, online
- [APPA-C02 Keep fetched details as the change baseline](specs/appa-02-keep-fetched-details-as-the-change-baseline.md): draft, online
- [APPA-C03 Enter changes to account and customer details](specs/appa-03-enter-changes-to-account-and-customer-details.md): draft, online
- [APPA-C04 Validate entered changes before saving](specs/appa-04-validate-entered-changes-before-saving.md): draft, online
- [APPA-C05 Move through the account update dialogue](specs/appa-05-move-through-the-account-update-dialogue.md): draft, online
- [APPA-C06 Find the account to update](specs/appa-06-find-the-account-to-update.md): draft, online
- [APPA-C07 Edit account and customer details](specs/appa-07-edit-account-and-customer-details.md): draft, online
- [APPA-C08 Detect changes and decide whether to validate](specs/appa-08-detect-changes-and-decide-whether-to-validate.md): draft, online
- [APPA-C09 Validate account and birth dates](specs/appa-09-validate-account-and-birth-dates.md): draft, online
- [APPA-C10 Validate names and address](specs/appa-10-validate-names-and-address.md): draft, online
- [APPA-C11 Validate yes/no indicators](specs/appa-11-validate-yes-no-indicators.md): draft, online
- [APPA-C12 Validate required numeric entries](specs/appa-12-validate-required-numeric-entries.md): draft, online
- [APPA-C13 Validate account amounts](specs/appa-13-validate-account-amounts.md): draft, online
- [APPA-C14 Validate phone numbers](specs/appa-14-validate-phone-numbers.md): draft, online
- [APPA-C15 Report validation errors](specs/appa-15-report-validation-errors.md): draft, online
- [APPA-C16 Save confirmed account and customer changes](specs/appa-16-save-confirmed-account-and-customer-changes.md): draft, online
- [APPA-C17 Fetch account and customer for update](specs/appa-17-fetch-account-and-customer-for-update.md): draft, online
- [APPA-C18 Validate customer profile changes](specs/appa-18-validate-customer-profile-changes.md): draft, online
- [APPA-C19 Confirm and save account and customer changes](specs/appa-19-confirm-and-save-account-and-customer-changes.md): draft, online
- [APPA-C20 Control the account update dialogue and its keys](specs/appa-20-control-the-account-update-dialogue-and-its-keys.md): draft, online
- [APPA-C21 Enter and check the account to view](specs/appa-21-enter-and-check-the-account-to-view.md): draft, online
- [APPA-C22 Navigate the Account View screen](specs/appa-22-navigate-the-account-view-screen.md): draft, online
- [APPA-C23 Look up and display account and customer details](specs/appa-23-look-up-and-display-account-and-customer-details.md): draft, online
- [APPA-C24 Enter Bill Payment from an active session](specs/appa-24-enter-bill-payment-from-an-active-session.md): draft, online
- [APPA-C25 Select account and confirm a bill payment](specs/appa-25-select-account-and-confirm-a-bill-payment.md): draft, online
- [APPA-C26 Post a full-balance bill payment](specs/appa-26-post-a-full-balance-bill-payment.md): draft, online
- [APPA-C27 Handle failures while posting a payment](specs/appa-27-handle-failures-while-posting-a-payment.md): draft, online
- [APPA-C28 Validate dates against a format mask](specs/appa-28-validate-dates-against-a-format-mask.md): draft, online
- [MDLBM-C01 Reload the account master from the account flat file](specs/mdlbm-01-reload-the-account-master-from-the-account-flat-fi.md): draft, scheduled job
- [MDLBM-C02 Reload the card master and its account index](specs/mdlbm-02-reload-the-card-master-and-its-account-index.md): draft, scheduled job
- [MDLBM-C03 Reload the customer master from the customer flat file](specs/mdlbm-03-reload-the-customer-master-from-the-customer-flat.md): draft, scheduled job
- [MDLBM-C04 Index the card cross-reference by account](specs/mdlbm-04-index-the-card-cross-reference-by-account.md): draft, scheduled job
- [MDLBM-C05 Export the complete branch data set for migration](specs/mdlbm-05-export-the-complete-branch-data-set-for-migration.md): draft, scheduled job
- [MDLBM-C06 Stop the export on any file error](specs/mdlbm-06-stop-the-export-on-any-file-error.md): draft, scheduled job
- [MDLBM-C07 Report export statistics](specs/mdlbm-07-report-export-statistics.md): draft, scheduled job
- [MDLBM-C08 Carry sensitive customer and card data through migration in clear](specs/mdlbm-08-carry-sensitive-customer-and-card-data-through-mig.md): draft, scheduled job
- [MDLBM-C09 Import the branch export into entity files by record type](specs/mdlbm-09-import-the-branch-export-into-entity-files-by-reco.md): draft, scheduled job
- [MDLBM-C10 Stop the import on any file error and leave no partial files](specs/mdlbm-10-stop-the-import-on-any-file-error-and-leave-no-par.md): draft, scheduled job
- [MDLBM-C11 Report import reconciliation counts](specs/mdlbm-11-report-import-reconciliation-counts.md): draft, scheduled job
- [MDLBM-C12 Load card cross-reference into keyed store](specs/mdlbm-12-load-card-cross-reference-into-keyed-store.md): draft, scheduled job
- [USPM-C01 Sign on and route by user type](specs/uspm-01-sign-on-and-route-by-user-type.md): draft, online
- [USPM-C02 Browse the user list](specs/uspm-02-browse-the-user-list.md): draft, online
- [USPM-C03 Choose a user to update or delete](specs/uspm-03-choose-a-user-to-update-or-delete.md): draft, online
- [USPM-C04 Add a user](specs/uspm-04-add-a-user.md): draft, online
- [USPM-C05 Update a user](specs/uspm-05-update-a-user.md): draft, online
- [USPM-C06 Look up a user for update](specs/uspm-06-look-up-a-user-for-update.md): draft, online
- [USPM-C07 Update a user's security profile](specs/uspm-07-update-a-user-s-security-profile.md): draft, online
- [USPM-C08 Navigate the Update User screen](specs/uspm-08-navigate-the-update-user-screen.md): draft, online
- [USPM-C09 Look up a user for deletion](specs/uspm-09-look-up-a-user-for-deletion.md): draft, online
- [USPM-C10 Delete a user](specs/uspm-10-delete-a-user.md): draft, online
- [USPM-C11 Navigate the Delete User screen](specs/uspm-11-navigate-the-delete-user-screen.md): draft, online
- [USPM-C12 Load the initial user security files](specs/uspm-12-load-the-initial-user-security-files.md): draft, scheduled job
- [UP-C01 Build a screen map](specs/up-01-build-a-screen-map.md): draft, scheduled job
- [UP-C02 List the card master](specs/up-02-list-the-card-master.md): draft, scheduled job
- [UP-C03 List the card cross-reference](specs/up-03-list-the-card-cross-reference.md): draft, scheduled job
- [UP-C04 List the customer master](specs/up-04-list-the-customer-master.md): draft, scheduled job
- [UP-C05 Verify daily transactions against card and account](specs/up-05-verify-daily-transactions-against-card-and-account.md): draft, service
- [UP-C06 Convert a date between compact and dashed formats](specs/up-06-convert-a-date-between-compact-and-dashed-formats.md): draft, scheduled job
- [UP-C07 Pause processing for a set interval](specs/up-07-pause-processing-for-a-set-interval.md): draft, scheduled job
- [UP-C08 Set up transaction file generation groups](specs/up-08-set-up-transaction-file-generation-groups.md): draft, scheduled job
- [UP-C09 Produce the catalog listing report](specs/up-09-produce-the-catalog-listing-report.md): draft, scheduled job
- [UP-C10 Build the transaction alternate index](specs/up-10-build-the-transaction-alternate-index.md): draft, scheduled job
- [SOAA-C01 Administration menu routing](specs/soaa-01-administration-menu-routing.md): draft, online
- [SOAA-C02 Main menu routing](specs/soaa-02-main-menu-routing.md): draft, online
- [SOAA-C03 Transaction report request and submission](specs/soaa-03-transaction-report-request-and-submission.md): draft, online
- [SOAA-C04 Date validation service](specs/soaa-04-date-validation-service.md): draft, service
- [SOAA-C05 Batch file transfer and job submission](specs/soaa-05-batch-file-transfer-and-job-submission.md): draft, scheduled job
- [SOAA-C06 Back up and replicate the FTP test file](specs/soaa-06-back-up-and-replicate-the-ftp-test-file.md): draft, scheduled job
- [SOAA-C07 Secure online transaction CT02 under the CARD profile](specs/soaa-07-secure-online-transaction-ct02-under-the-card-prof.md): draft, scheduled job
- [ASGD-C01 Prepare card-ordered transactions for statements](specs/asgd-01-prepare-card-ordered-transactions-for-statements.md): draft, scheduled job
- [ASGD-C02 Produce one statement per card with holder and account details](specs/asgd-02-produce-one-statement-per-card-with-holder-and-acc.md): draft, scheduled job
- [ASGD-C03 List the card's transactions and total expenses](specs/asgd-03-list-the-card-s-transactions-and-total-expenses.md): draft, scheduled job
- [ASGD-C04 Read master data read-only and stop on file errors](specs/asgd-04-read-master-data-read-only-and-stop-on-file-errors.md): draft, scheduled job
- [ASGD-C05 Run statement production and write the statement reports](specs/asgd-05-run-statement-production-and-write-the-statement-r.md): draft, scheduled job
- [ASGD-C06 Publish statements as PDF](specs/asgd-06-publish-statements-as-pdf.md): draft, scheduled job
- [CAPAM-C01 Decide card authorization requests](specs/capam-01-decide-card-authorization-requests.md): draft, online
- [CAPAM-C02 Record pending authorizations and account totals](specs/capam-02-record-pending-authorizations-and-account-totals.md): draft, online
- [CAPAM-C03 Purge expired pending authorizations](specs/capam-03-purge-expired-pending-authorizations.md): draft, scheduled job
- [CAPAM-C04 Control purge run parameters and checkpoints](specs/capam-04-control-purge-run-parameters-and-checkpoints.md): draft, scheduled job
- [CAPAM-C05 Answer account inquiries over the message queue](specs/capam-05-answer-account-inquiries-over-the-message-queue.md): draft, online
- [CAPAM-C06 Answer system date and time inquiries over the message queue](specs/capam-06-answer-system-date-and-time-inquiries-over-the-mes.md): draft, online
- [CAPAM-C07 Decide a card authorization request](specs/capam-07-decide-a-card-authorization-request.md): draft, online
- [CAPAM-C08 Record the pending authorization](specs/capam-08-record-the-pending-authorization.md): draft, online
- [CAPAM-C09 Reply to the authorization request](specs/capam-09-reply-to-the-authorization-request.md): draft, online
- [CAPAM-C10 Look up an account's pending authorization summary](specs/capam-10-look-up-an-account-s-pending-authorization-summary.md): draft, online
- [CAPAM-C11 Page through an account's pending authorizations](specs/capam-11-page-through-an-account-s-pending-authorizations.md): draft, online
- [CAPAM-C12 Navigate and select from the pending authorization list](specs/capam-12-navigate-and-select-from-the-pending-authorization.md): draft, online
- [CAPAM-C13 View authorization details and mark fraud](specs/capam-13-view-authorization-details-and-mark-fraud.md): draft, online
- [CAPAM-C14 View pending authorization detail](specs/capam-14-view-pending-authorization-detail.md): draft, online
- [CAPAM-C15 Mark or unmark an authorization as fraud](specs/capam-15-mark-or-unmark-an-authorization-as-fraud.md): draft, online
- [CAPAM-C16 Back up the pending authorization database](specs/capam-16-back-up-the-pending-authorization-database.md): draft, scheduled job
- [CAPAM-C17 Extract pending authorizations to summary and detail files](specs/capam-17-extract-pending-authorizations-to-summary-and-deta.md): draft, scheduled job
- [CAPAM-C18 Load the pending authorization database](specs/capam-18-load-the-pending-authorization-database.md): draft, scheduled job
- [CAPAM-C19 Unload pending authorization summaries and details to extract files](specs/capam-19-unload-pending-authorization-summaries-and-details.md): draft, scheduled job
- [CAPAM-C20 Run the pending authorization database unload job](specs/capam-20-run-the-pending-authorization-database-unload-job.md): draft, scheduled job
- [CAPAM-C21 Run the pending authorization GSAM unload job](specs/capam-21-run-the-pending-authorization-gsam-unload-job.md): draft, scheduled job
- [CCRM-C01 Browse and filter the credit card list](specs/ccrm-01-browse-and-filter-the-credit-card-list.md): draft, online
- [CCRM-C02 Page through the credit card list](specs/ccrm-02-page-through-the-credit-card-list.md): draft, online
- [CCRM-C03 Select a card from the list to view or update](specs/ccrm-03-select-a-card-from-the-list-to-view-or-update.md): draft, online
- [CCRM-C04 Enter and leave the credit card list](specs/ccrm-04-enter-and-leave-the-credit-card-list.md): draft, online
- [CCRM-C05 View a credit card's details](specs/ccrm-05-view-a-credit-card-s-details.md): draft, online
- [CCRM-C06 View card details](specs/ccrm-06-view-card-details.md): draft, online
- [CCRM-C07 Find a card to update](specs/ccrm-07-find-a-card-to-update.md): draft, online
- [CCRM-C08 Change card details](specs/ccrm-08-change-card-details.md): draft, online
- [CCRM-C09 Save confirmed card changes](specs/ccrm-09-save-confirmed-card-changes.md): draft, online
- [CCRM-C10 Fetch a card for editing](specs/ccrm-10-fetch-a-card-for-editing.md): draft, online
- [CCRM-C11 Validate card changes](specs/ccrm-11-validate-card-changes.md): draft, online
- [CCRM-C12 Save confirmed card changes](specs/ccrm-12-save-confirmed-card-changes.md): draft, online
- [CCRM-C13 Navigate and leave the card update screen](specs/ccrm-13-navigate-and-leave-the-card-update-screen.md): draft, online
- [DTPIP-C01 Validate daily transactions](specs/dtpip-01-validate-daily-transactions.md): draft, scheduled job
- [DTPIP-C02 Record rejected transactions and signal the run outcome](specs/dtpip-02-record-rejected-transactions-and-signal-the-run-ou.md): draft, scheduled job
- [DTPIP-C03 Post valid transactions to the transaction master](specs/dtpip-03-post-valid-transactions-to-the-transaction-master.md): draft, scheduled job
- [DTPIP-C04 Maintain transaction category balances during posting](specs/dtpip-04-maintain-transaction-category-balances-during-post.md): draft, scheduled job
- [DTPIP-C05 Update account balances for posted transactions](specs/dtpip-05-update-account-balances-for-posted-transactions.md): draft, scheduled job
- [DTPIP-C06 Calculate monthly interest per category balance](specs/dtpip-06-calculate-monthly-interest-per-category-balance.md): draft, scheduled job
- [DTPIP-C07 Post accumulated interest to accounts](specs/dtpip-07-post-accumulated-interest-to-accounts.md): draft, scheduled job
- [DTPIP-C08 Combine and reload the transaction master](specs/dtpip-08-combine-and-reload-the-transaction-master.md): draft, scheduled job
- [DTPIP-C09 Reload disclosure group and category balance masters](specs/dtpip-09-reload-disclosure-group-and-category-balance-maste.md): draft, scheduled job
- [DTRB-C01 Back up the transaction master](specs/dtrb-01-back-up-the-transaction-master.md): draft, scheduled job
- [DTRB-C02 Select the period's transactions sorted by card](specs/dtrb-02-select-the-period-s-transactions-sorted-by-card.md): draft, scheduled job
- [DTRB-C03 Control the report by its date range](specs/dtrb-03-control-the-report-by-its-date-range.md): draft, scheduled job
- [DTRB-C04 Print transaction details with page, account and grand totals](specs/dtrb-04-print-transaction-details-with-page-account-and-gr.md): draft, scheduled job
- [OTEI-C01 Require a signed-on session](specs/otei-01-require-a-signed-on-session.md): draft, online
- [OTEI-C02 Browse and search the transaction list](specs/otei-02-browse-and-search-the-transaction-list.md): draft, online
- [OTEI-C03 Select a transaction from the list](specs/otei-03-select-a-transaction-from-the-list.md): draft, online
- [OTEI-C04 View transaction details](specs/otei-04-view-transaction-details.md): draft, online
- [OTEI-C05 Identify the account and card for a new transaction](specs/otei-05-identify-the-account-and-card-for-a-new-transactio.md): draft, online
- [OTEI-C06 Enter and add a new transaction](specs/otei-06-enter-and-add-a-new-transaction.md): draft, online
- [OTEI-C07 Check a new transaction entry](specs/otei-07-check-a-new-transaction-entry.md): draft, online
- [OTEI-C08 Confirm and record a new transaction](specs/otei-08-confirm-and-record-a-new-transaction.md): draft, online
- [OTEI-C09 Validate a date](specs/otei-09-validate-a-date.md): draft, online
- [TTRDM-C01 Batch maintenance of transaction types](specs/ttrdm-01-batch-maintenance-of-transaction-types.md): draft, scheduled job
- [TTRDM-C02 Browse and filter the transaction type list](specs/ttrdm-02-browse-and-filter-the-transaction-type-list.md): draft, online
- [TTRDM-C03 Update or delete a transaction type from the list](specs/ttrdm-03-update-or-delete-a-transaction-type-from-the-list.md): draft, online
- [TTRDM-C04 Browse and filter the transaction type list](specs/ttrdm-04-browse-and-filter-the-transaction-type-list.md): draft, online
- [TTRDM-C05 Update a transaction type description from the list](specs/ttrdm-05-update-a-transaction-type-description-from-the-lis.md): draft, online
- [TTRDM-C06 Delete a transaction type from the list](specs/ttrdm-06-delete-a-transaction-type-from-the-list.md): draft, online
- [TTRDM-C07 Look up a transaction type for maintenance](specs/ttrdm-07-look-up-a-transaction-type-for-maintenance.md): draft, online
- [TTRDM-C08 Edit, confirm and cancel transaction type changes on the maintenance screen](specs/ttrdm-08-edit-confirm-and-cancel-transaction-type-changes-o.md): draft, online
- [TTRDM-C09 Look up a transaction type](specs/ttrdm-09-look-up-a-transaction-type.md): draft, online
- [TTRDM-C10 Change or add a transaction type description](specs/ttrdm-10-change-or-add-a-transaction-type-description.md): draft, online
- [TTRDM-C11 Delete a transaction type](specs/ttrdm-11-delete-a-transaction-type.md): draft, online
- [TTRDM-C12 Cancel pending work and restart](specs/ttrdm-12-cancel-pending-work-and-restart.md): draft, online
- [TTRDM-C13 Allow only the keys valid at each step](specs/ttrdm-13-allow-only-the-keys-valid-at-each-step.md): draft, online
- [TTRDM-C14 Set up reference data backup generations](specs/ttrdm-14-set-up-reference-data-backup-generations.md): draft, scheduled job
- [TTRDM-C15 Run batch transaction type maintenance](specs/ttrdm-15-run-batch-transaction-type-maintenance.md): draft, scheduled job
- [TTRDM-C16 Extract transaction types and categories to reference files](specs/ttrdm-16-extract-transaction-types-and-categories-to-refere.md): draft, scheduled job
- [TTRDM-C17 Load transaction types and categories into keyed files](specs/ttrdm-17-load-transaction-types-and-categories-into-keyed-f.md): draft, scheduled job
