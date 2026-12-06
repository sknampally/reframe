# Golden datasets

One dataset per capability: the cases the new system must answer as the legacy one does. Each case comes from a worked example of a rule or a row of a decision table, and names its rule (`<CODE>-BR-<n>`), the legacy source lines and the acceptance criteria it backs.

**The expected outputs come from the reconciled rules and their worked examples, not from running the legacy programs: equivalence is asserted from the rules, not proven against the legacy system (P4-13 may capture real outputs).**

## A case

| Field | What it holds |
|---|---|
| `id` | `<capability>-GD-<n>`, kept with the capability's other IDs |
| `rule`, `from`, `source`, `program` | The rule it covers, the example or table row it comes from, and the legacy lines behind it |
| `input` | Each input field and value, with its kind: money, date, status, id, count or text |
| `expected` | The outcome in words, the messages and codes it quotes (`literals`), and any values to compare |
| `edge` | True for the failing or exceptional path: a validation or error-handling rule, or an outcome that rejects, fails or abends |
| `target` | What it is run against: a modern screen by its ID, the scheduled job that replaces a legacy program, or the capability's service |
| `criteria` | The acceptance criteria the case backs |

`uncovered` lists the input combinations a decision table leaves to no rule: each is a question for the owner, not a case.

## Running them

Run each case's input through the target on your stack, record what the system answered by case ID, then compare:

```bash
python3 golden/compare.py golden/<capability>.json actual.json --report report.json
```

`actual.json` maps each case ID to `{"text": "<what the system showed>", "values": {"<field>": "<value>"}}`. A quoted message must appear word for word, and money, dates, status codes, IDs and counts must have the same value. A difference only in how something is written (padding, case, spacing, an amount's or a date's layout) is reported as *formatting*, apart from a *business* difference. `compare.py` uses the Python standard library only; port it if your tests run elsewhere.

A case with nothing to compare (no quoted message and no stated value) is *unchecked*, and an unchecked case is never a pass: `compare.py` exits 0 only when every case was checked and none differs, 1 when a case differs or was not answered, and 2 when nothing differs but some cases were unchecked. Assert those outcomes in your own tests, then run it with `--allow-unchecked`.

## The datasets (131, 1435 cases)

| Capability | Status | Cases | Edge cases | Uncovered |
|---|---|---|---|---|
| [ADER-C01](ADER-C01.json) Extract account master into account extract file | draft | 7 | 2 | 0 |
| [ADER-C04](ADER-C04.json) Print sorted transaction category balance report | draft | 1 | 0 | 0 |
| [APPA-C01](APPA-C01.json) Find the account to update | draft | 5 | 1 | 0 |
| [APPA-C02](APPA-C02.json) Keep fetched details as the change baseline | draft | 3 | 3 | 0 |
| [APPA-C04](APPA-C04.json) Validate entered changes before saving | draft | 19 | 13 | 0 |
| [APPA-C05](APPA-C05.json) Move through the account update dialogue | draft | 9 | 4 | 1 |
| [APPA-C06](APPA-C06.json) Find the account to update | draft | 10 | 8 | 0 |
| [APPA-C07](APPA-C07.json) Edit account and customer details | draft | 4 | 2 | 0 |
| [APPA-C08](APPA-C08.json) Detect changes and decide whether to validate | draft | 8 | 2 | 0 |
| [APPA-C09](APPA-C09.json) Validate account and birth dates | draft | 19 | 18 | 0 |
| [APPA-C10](APPA-C10.json) Validate names and address | draft | 10 | 7 | 1 |
| [APPA-C11](APPA-C11.json) Validate yes/no indicators | draft | 1 | 1 | 0 |
| [APPA-C12](APPA-C12.json) Validate required numeric entries | draft | 6 | 5 | 1 |
| [APPA-C13](APPA-C13.json) Validate account amounts | draft | 5 | 3 | 0 |
| [APPA-C14](APPA-C14.json) Validate phone numbers | draft | 13 | 13 | 1 |
| [APPA-C15](APPA-C15.json) Report validation errors | draft | 2 | 2 | 0 |
| [APPA-C17](APPA-C17.json) Fetch account and customer for update | draft | 7 | 3 | 0 |
| [APPA-C18](APPA-C18.json) Validate customer profile changes | draft | 15 | 9 | 0 |
| [APPA-C19](APPA-C19.json) Confirm and save account and customer changes | draft | 16 | 9 | 0 |
| [APPA-C20](APPA-C20.json) Control the account update dialogue and its keys | draft | 13 | 1 | 1 |
| [APPA-C21](APPA-C21.json) Enter and check the account to view | draft | 9 | 7 | 0 |
| [APPA-C22](APPA-C22.json) Navigate the Account View screen | draft | 1 | 1 | 0 |
| [APPA-C23](APPA-C23.json) Look up and display account and customer details | draft | 10 | 6 | 2 |
| [APPA-C24](APPA-C24.json) Enter Bill Payment from an active session | draft | 2 | 1 | 0 |
| [APPA-C25](APPA-C25.json) Select account and confirm a bill payment | draft | 19 | 11 | 0 |
| [APPA-C26](APPA-C26.json) Post a full-balance bill payment | draft | 8 | 0 | 0 |
| [APPA-C27](APPA-C27.json) Handle failures while posting a payment | draft | 11 | 8 | 3 |
| [APPA-C28](APPA-C28.json) Validate dates against a format mask | draft | 16 | 10 | 0 |
| [MDLBM-C05](MDLBM-C05.json) Export the complete branch data set for migration | draft | 5 | 0 | 0 |
| [MDLBM-C06](MDLBM-C06.json) Stop the export on any file error | draft | 5 | 4 | 1 |
| [MDLBM-C08](MDLBM-C08.json) Carry sensitive customer and card data through migration in clear | draft | 3 | 0 | 0 |
| [MDLBM-C09](MDLBM-C09.json) Import the branch export into entity files by record type | draft | 17 | 8 | 1 |
| [MDLBM-C10](MDLBM-C10.json) Stop the import on any file error and leave no partial files | draft | 8 | 6 | 2 |
| [MDLBM-C11](MDLBM-C11.json) Report import reconciliation counts | draft | 2 | 2 | 0 |
| [USPM-C01](USPM-C01.json) Sign on and route by user type | draft | 22 | 8 | 0 |
| [USPM-C02](USPM-C02.json) Browse the user list | draft | 22 | 4 | 0 |
| [USPM-C03](USPM-C03.json) Choose a user to update or delete | draft | 6 | 1 | 1 |
| [USPM-C04](USPM-C04.json) Add a user | draft | 20 | 15 | 0 |
| [USPM-C05](USPM-C05.json) Update a user | draft | 2 | 2 | 0 |
| [USPM-C06](USPM-C06.json) Look up a user for update | draft | 13 | 5 | 0 |
| [USPM-C07](USPM-C07.json) Update a user's security profile | draft | 18 | 15 | 0 |
| [USPM-C08](USPM-C08.json) Navigate the Update User screen | draft | 10 | 2 | 2 |
| [USPM-C09](USPM-C09.json) Look up a user for deletion | draft | 4 | 4 | 0 |
| [USPM-C10](USPM-C10.json) Delete a user | draft | 13 | 6 | 0 |
| [USPM-C11](USPM-C11.json) Navigate the Delete User screen | draft | 7 | 1 | 0 |
| [USPM-C12](USPM-C12.json) Load the initial user security files | draft | 8 | 1 | 0 |
| [UP-C02](UP-C02.json) List the card master | draft | 9 | 4 | 0 |
| [UP-C03](UP-C03.json) List the card cross-reference | draft | 4 | 1 | 0 |
| [UP-C04](UP-C04.json) List the customer master | draft | 3 | 0 | 0 |
| [UP-C05](UP-C05.json) Verify daily transactions against card and account | draft | 10 | 6 | 1 |
| [UP-C06](UP-C06.json) Convert a date between compact and dashed formats | draft | 7 | 5 | 0 |
| [UP-C08](UP-C08.json) Set up transaction file generation groups | draft | 10 | 5 | 1 |
| [UP-C09](UP-C09.json) Produce the catalog listing report | draft | 2 | 0 | 0 |
| [SOAA-C01](SOAA-C01.json) Administration menu routing | draft | 16 | 6 | 1 |
| [SOAA-C02](SOAA-C02.json) Main menu routing | draft | 16 | 4 | 1 |
| [SOAA-C03](SOAA-C03.json) Transaction report request and submission | draft | 38 | 15 | 0 |
| [SOAA-C04](SOAA-C04.json) Date validation service | draft | 9 | 4 | 2 |
| [SOAA-C05](SOAA-C05.json) Batch file transfer and job submission | draft | 1 | 0 | 0 |
| [SOAA-C07](SOAA-C07.json) Secure online transaction CT02 under the CARD profile | draft | 1 | 0 | 0 |
| [ASGD-C02](ASGD-C02.json) Produce one statement per card with holder and account details | draft | 2 | 0 | 0 |
| [ASGD-C03](ASGD-C03.json) List the card's transactions and total expenses | draft | 5 | 0 | 0 |
| [ASGD-C04](ASGD-C04.json) Read master data read-only and stop on file errors | draft | 8 | 5 | 4 |
| [CAPAM-C01](CAPAM-C01.json) Decide card authorization requests | draft | 20 | 11 | 0 |
| [CAPAM-C02](CAPAM-C02.json) Record pending authorizations and account totals | draft | 4 | 2 | 0 |
| [CAPAM-C03](CAPAM-C03.json) Purge expired pending authorizations | draft | 17 | 5 | 0 |
| [CAPAM-C04](CAPAM-C04.json) Control purge run parameters and checkpoints | draft | 6 | 2 | 0 |
| [CAPAM-C05](CAPAM-C05.json) Answer account inquiries over the message queue | draft | 10 | 8 | 0 |
| [CAPAM-C06](CAPAM-C06.json) Answer system date and time inquiries over the message queue | draft | 8 | 6 | 0 |
| [CAPAM-C07](CAPAM-C07.json) Decide a card authorization request | draft | 13 | 8 | 1 |
| [CAPAM-C08](CAPAM-C08.json) Record the pending authorization | draft | 3 | 3 | 0 |
| [CAPAM-C09](CAPAM-C09.json) Reply to the authorization request | draft | 1 | 1 | 0 |
| [CAPAM-C10](CAPAM-C10.json) Look up an account's pending authorization summary | draft | 7 | 4 | 0 |
| [CAPAM-C11](CAPAM-C11.json) Page through an account's pending authorizations | draft | 12 | 1 | 0 |
| [CAPAM-C12](CAPAM-C12.json) Navigate and select from the pending authorization list | draft | 12 | 4 | 1 |
| [CAPAM-C13](CAPAM-C13.json) View authorization details and mark fraud | draft | 8 | 2 | 1 |
| [CAPAM-C14](CAPAM-C14.json) View pending authorization detail | draft | 19 | 9 | 3 |
| [CAPAM-C15](CAPAM-C15.json) Mark or unmark an authorization as fraud | draft | 17 | 4 | 1 |
| [CAPAM-C16](CAPAM-C16.json) Back up the pending authorization database | draft | 2 | 2 | 0 |
| [CAPAM-C17](CAPAM-C17.json) Extract pending authorizations to summary and detail files | draft | 9 | 2 | 0 |
| [CAPAM-C18](CAPAM-C18.json) Load the pending authorization database | draft | 15 | 9 | 0 |
| [CAPAM-C19](CAPAM-C19.json) Unload pending authorization summaries and details to extract files | draft | 11 | 3 | 0 |
| [CAPAM-C20](CAPAM-C20.json) Run the pending authorization database unload job | draft | 2 | 2 | 0 |
| [CCRM-C01](CCRM-C01.json) Browse and filter the credit card list | draft | 30 | 14 | 0 |
| [CCRM-C02](CCRM-C02.json) Page through the credit card list | draft | 10 | 0 | 1 |
| [CCRM-C03](CCRM-C03.json) Select a card from the list to view or update | draft | 11 | 7 | 2 |
| [CCRM-C04](CCRM-C04.json) Enter and leave the credit card list | draft | 3 | 0 | 0 |
| [CCRM-C05](CCRM-C05.json) View a credit card's details | draft | 35 | 26 | 1 |
| [CCRM-C06](CCRM-C06.json) View card details | draft | 10 | 4 | 0 |
| [CCRM-C07](CCRM-C07.json) Find a card to update | draft | 33 | 25 | 1 |
| [CCRM-C08](CCRM-C08.json) Change card details | draft | 24 | 12 | 1 |
| [CCRM-C09](CCRM-C09.json) Save confirmed card changes | draft | 13 | 8 | 1 |
| [CCRM-C10](CCRM-C10.json) Fetch a card for editing | draft | 3 | 1 | 0 |
| [CCRM-C11](CCRM-C11.json) Validate card changes | draft | 21 | 17 | 1 |
| [CCRM-C12](CCRM-C12.json) Save confirmed card changes | draft | 12 | 3 | 0 |
| [CCRM-C13](CCRM-C13.json) Navigate and leave the card update screen | draft | 3 | 0 | 0 |
| [DTPIP-C01](DTPIP-C01.json) Validate daily transactions | draft | 23 | 20 | 0 |
| [DTPIP-C02](DTPIP-C02.json) Record rejected transactions and signal the run outcome | draft | 5 | 4 | 0 |
| [DTPIP-C03](DTPIP-C03.json) Post valid transactions to the transaction master | draft | 4 | 2 | 0 |
| [DTPIP-C04](DTPIP-C04.json) Maintain transaction category balances during posting | draft | 10 | 4 | 0 |
| [DTPIP-C05](DTPIP-C05.json) Update account balances for posted transactions | draft | 5 | 1 | 0 |
| [DTPIP-C06](DTPIP-C06.json) Calculate monthly interest per category balance | draft | 19 | 5 | 0 |
| [DTPIP-C07](DTPIP-C07.json) Post accumulated interest to accounts | draft | 4 | 1 | 0 |
| [DTPIP-C08](DTPIP-C08.json) Combine and reload the transaction master | draft | 2 | 2 | 0 |
| [DTRB-C01](DTRB-C01.json) Back up the transaction master | draft | 2 | 2 | 0 |
| [DTRB-C02](DTRB-C02.json) Select the period's transactions sorted by card | draft | 5 | 2 | 0 |
| [DTRB-C03](DTRB-C03.json) Control the report by its date range | draft | 6 | 2 | 1 |
| [DTRB-C04](DTRB-C04.json) Print transaction details with page, account and grand totals | draft | 13 | 1 | 2 |
| [OTEI-C01](OTEI-C01.json) Require a signed-on session | draft | 6 | 0 | 0 |
| [OTEI-C02](OTEI-C02.json) Browse and search the transaction list | draft | 30 | 7 | 1 |
| [OTEI-C03](OTEI-C03.json) Select a transaction from the list | draft | 9 | 3 | 0 |
| [OTEI-C04](OTEI-C04.json) View transaction details | draft | 13 | 8 | 0 |
| [OTEI-C05](OTEI-C05.json) Identify the account and card for a new transaction | draft | 19 | 12 | 0 |
| [OTEI-C06](OTEI-C06.json) Enter and add a new transaction | draft | 13 | 9 | 2 |
| [OTEI-C07](OTEI-C07.json) Check a new transaction entry | draft | 35 | 34 | 0 |
| [OTEI-C08](OTEI-C08.json) Confirm and record a new transaction | draft | 6 | 2 | 2 |
| [OTEI-C09](OTEI-C09.json) Validate a date | draft | 11 | 6 | 2 |
| [TTRDM-C01](TTRDM-C01.json) Batch maintenance of transaction types | draft | 19 | 9 | 0 |
| [TTRDM-C02](TTRDM-C02.json) Browse and filter the transaction type list | draft | 44 | 24 | 1 |
| [TTRDM-C03](TTRDM-C03.json) Update or delete a transaction type from the list | draft | 32 | 15 | 4 |
| [TTRDM-C04](TTRDM-C04.json) Browse and filter the transaction type list | draft | 4 | 0 | 1 |
| [TTRDM-C05](TTRDM-C05.json) Update a transaction type description from the list | draft | 11 | 8 | 0 |
| [TTRDM-C06](TTRDM-C06.json) Delete a transaction type from the list | draft | 12 | 6 | 0 |
| [TTRDM-C07](TTRDM-C07.json) Look up a transaction type for maintenance | draft | 17 | 9 | 0 |
| [TTRDM-C08](TTRDM-C08.json) Edit, confirm and cancel transaction type changes on the maintenance screen | draft | 23 | 8 | 3 |
| [TTRDM-C09](TTRDM-C09.json) Look up a transaction type | draft | 4 | 2 | 0 |
| [TTRDM-C10](TTRDM-C10.json) Change or add a transaction type description | draft | 11 | 3 | 2 |
| [TTRDM-C11](TTRDM-C11.json) Delete a transaction type | draft | 6 | 1 | 1 |
| [TTRDM-C12](TTRDM-C12.json) Cancel pending work and restart | draft | 10 | 2 | 2 |
| [TTRDM-C13](TTRDM-C13.json) Allow only the keys valid at each step | draft | 10 | 4 | 2 |
| [TTRDM-C14](TTRDM-C14.json) Set up reference data backup generations | draft | 3 | 0 | 1 |
| [TTRDM-C16](TTRDM-C16.json) Extract transaction types and categories to reference files | draft | 10 | 1 | 2 |
