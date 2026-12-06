# Implementation plan: Main menu routing (SOAA-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Home (S-HOME)

Signed-on user's starting page: open any business function with one click or shortcut, replacing the numbered Main Menu and its typed option number. Header, date, time and sign-out come from the shared S-APP-SHELL.

Prototype: `ui-reference/index.html#/S-HOME`. Replaces the legacy screens COMEN1A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| What would you like to do? | section | The 11 business functions as links, grouped by Accounts, Cards, Transactions and Authorizations, instead of a numbered list with a typed option number (new grouping); tab order follows the groups |  |  | SOAA-REQ-F-010, SOAA-REQ-F-011, SOAA-REQ-F-012 |
| View account | link | Function 01 Account View |  | S-ACCOUNT-VIEW | SOAA-REQ-F-011, SOAA-REQ-F-013, SOAA-REQ-F-016, SOAA-REQ-F-017, SOAA-REQ-F-018 |
| Update account | link | Function 02 Account Update |  | S-ACCOUNT-UPDATE | SOAA-REQ-F-011, SOAA-REQ-F-018 |
| Pay balance | link | Function 10 Bill Payment |  | S-BILL-PAYMENT | SOAA-REQ-F-011, SOAA-REQ-F-018 |
| Cards | link | Function 03 Credit Card List |  | S-CARD-LIST | SOAA-REQ-F-011, SOAA-REQ-F-018 |
| Card details | link | Function 04 Credit Card View |  | S-CARD-VIEW | SOAA-REQ-F-011, SOAA-REQ-F-018 |
| Edit card | link | Function 05 Credit Card Update |  | S-CARD-EDIT | SOAA-REQ-F-011, SOAA-REQ-F-018 |
| Transactions | link | Function 06 Transaction List |  | S-TRANSACTION-LIST | SOAA-REQ-F-011, SOAA-REQ-F-018 |
| Transaction details | link | Function 07 Transaction View |  | S-TRANSACTION-VIEW | SOAA-REQ-F-011, SOAA-REQ-F-018 |
| Add transaction | link | Function 08 Transaction Add |  | S-TRANSACTION-ADD | SOAA-REQ-F-011, SOAA-REQ-F-018 |
| Transaction reports | link | Function 09 Transaction Reports |  | S-TRANSACTION-REPORTS | SOAA-REQ-F-011, SOAA-REQ-F-018 |
| Pending authorizations | link | Function 11 Pending Authorization View; shown disabled with the reason 'Pending Authorization View is not installed' when that function is not installed |  | S-PENDING-AUTHS | SOAA-REQ-F-019, SOAA-REQ-F-020 |
| Menu message | message | Error or information message for the function chosen, announced to screen readers | Only functions the user may open are offered as links; if another is requested (for example from a bookmark) show 'Please enter a valid option number...' as 'That function is not available - choose one of the functions listed.'; an admin-only function shows 'No access - Admin Only option...'; a key with no action shows 'Invalid key pressed. Please see below...' as 'That key has no action here - use a link or the shortcuts shown.'; Pending Authorization View not installed shows 'This option Pending Authorization View is not installed...'. |  | SOAA-REQ-F-015, SOAA-REQ-F-016, SOAA-REQ-F-017, SOAA-REQ-F-020 |
| Signed-in session required | display | Opening Home without a signed-in session goes to Sign in (S-APP-SHELL/session-guard); Sign out (S-APP-SHELL/nav-sign-out) also returns to Sign in |  | S-SIGN-IN | SOAA-REQ-F-009, SOAA-REQ-F-014 |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- SOAA-BR-010 Menu screen conversation lifecycle (first entry, re-entry, exit): session plumbing.
- SOAA-BR-013 Menu screen conversation lifecycle (first entry, re-entry, exit): session plumbing.
- SOAA-BR-015 Menu screen conversation lifecycle (first entry, re-entry, exit): an exit key, session plumbing.
- SOAA-BR-016 Reject unsupported key press: an unsupported key.

## Data model

- COCOM01Y (working storage of COMEN01C): see data-contracts.md.
- COMEN02Y (working storage of COMEN01C): see data-contracts.md.
- COTTL01Y (working storage of COMEN01C): see data-contracts.md.
- CSDAT01Y (working storage of COMEN01C): see data-contracts.md.
- CSMSG01Y (working storage of COMEN01C): see data-contracts.md.
- CSUSR01Y (working storage of COMEN01C): see data-contracts.md.

## Design notes

- SOAA-BR-014: Trim the entered option, read it as an integer and show it back as two digits (for example '7' becomes '07'). Do this before the 1–11 range check and the admin-only check; a numeric input or a list of options can replace this padding in the new screen.

## Decision tables

#### Main Menu option selection outcome

| Option valid (numeric, 1 to 11) | Regular user ('U') selecting an option of user type 'A' | Option is 11 'Pending Authorization View' | COPAUS0C installed | Option program is a placeholder | Main Menu response | Rule |
|---|---|---|---|---|---|---|
| No | - | - | - | - | Flag error, redisplay with 'Please enter a valid option number...' | SOAA-BR-017 |
| Yes | Yes | - | - | - | Deny access, redisplay with 'No access - Admin Only option... ' | SOAA-BR-018 |
| Yes | No | No | - | No | Record origin CM00/COMEN01C, program context 0, transfer to the option's program | SOAA-BR-019 |
| Yes | No | Yes | Yes | - | Transfer to Pending Authorization View with origin CM00/COMEN01C | SOAA-BR-020 |
| Yes | No | Yes | No | - | Stay on menu, show in red 'This option Pending Authorization View is not installed...' | SOAA-BR-021 |
| Yes | No | No | - | Yes | **Gap:** R13 excludes placeholder programs but no rule says what the Main Menu shows when a valid option's program is a placeholder. | |

#### Main Menu entry and key handling

| Session context present | Key pressed | Main Menu response | Rule |
|---|---|---|---|
| No | - | Transfer to sign-on screen (COSGN00C) | SOAA-BR-010 |
| Yes | Enter | Process the option number entered | SOAA-BR-013 |
| Yes | PF3 | Return to sign-on screen (COSGN00C) | SOAA-BR-015 |
| Yes | Any other key | Redisplay menu with 'Invalid key pressed. Please see below...' | SOAA-BR-016 |

