# Implementation plan: Administration menu routing (SOAA-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Administration (S-ADMIN-HOME)

Administrator's starting page: open user and transaction-type maintenance directly, replacing the numbered Admin Menu. Header, date, time and sign-out come from the shared S-APP-SHELL.

Prototype: `ui-reference/index.html#/S-ADMIN-HOME`. Replaces the legacy screens COADM1A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Administration | section | The six admin functions as links grouped by Users and Transaction types, instead of a numbered list with a typed option number |  |  | SOAA-REQ-F-001, SOAA-REQ-F-002 |
| Users | link | Admin function 1 User List |  | S-USER-LIST | SOAA-REQ-F-003, SOAA-REQ-F-004, SOAA-REQ-F-006 |
| Add user | link | Admin function 2 User Add |  | S-USER-ADD | SOAA-REQ-F-006 |
| Edit user | link | Admin function 3 User Update; opens Edit user (users are usually picked from the Users list row action) |  | S-USER-EDIT | SOAA-REQ-F-006 |
| Delete user | link | Admin function 4 User Delete; deleting is a row action on the Users list, which replaces the delete screen |  | S-USER-LIST | SOAA-REQ-F-006 |
| Transaction types | link | Admin function 5 Transaction Type List; shown disabled with the reason 'This option is not installed' when the optional add-on is not installed |  | S-TRAN-TYPE-LIST | SOAA-REQ-F-006, SOAA-REQ-F-007, SOAA-REQ-F-008 |
| Maintain transaction type | link | Admin function 6 Transaction Type Maintenance; shown disabled with the reason 'This option is not installed' when the optional add-on is not installed |  | S-TRAN-TYPE-EDIT | SOAA-REQ-F-006, SOAA-REQ-F-007, SOAA-REQ-F-008 |
| Admin menu message | message | Error or information message, announced to screen readers | A function not in the list shows 'Please enter a valid option number...' as 'That function is not available - choose one of the functions listed.'; a function that is not installed shows 'This option is not installed ...'; a key with no action shows 'Invalid key pressed. Please see below...' as 'That key has no action here - use a link or the shortcuts shown.' |  | SOAA-REQ-F-004, SOAA-REQ-F-005, SOAA-REQ-F-007, SOAA-REQ-F-008 |
| Access | display | Legacy relied only on sign-in routing (no admin-type check); the page is offered only to administrators through S-APP-SHELL/nav, and a session without one goes to Sign in |  | S-SIGN-IN | SOAA-REQ-N-001 |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- SOAA-BR-001 Show administrator menu on first entry: session plumbing.
- SOAA-BR-005 Reject unsupported key on menu: an unsupported key.

## Data model

- COADM02Y (working storage of COADM01C): see data-contracts.md.
- COCOM01Y (working storage of COADM01C): see data-contracts.md.
- COTTL01Y (working storage of COADM01C): see data-contracts.md.
- CSDAT01Y (working storage of COADM01C): see data-contracts.md.
- CSMSG01Y (working storage of COADM01C): see data-contracts.md.
- CSUSR01Y (working storage of COADM01C): see data-contracts.md.

## Design notes

- SOAA-BR-002: The menu screen needs a submit action that sends the entered option to the server as a menu selection. The first display of the menu must be told apart from a submission, so that opening the menu never acts as a selection.
- SOAA-BR-003: Trim the entered option, read it as an integer and show it back as two digits (for example '1' becomes '01'). Do this before checking it against the range 1–6; a numeric input or a list of options can replace this padding in the new screen.

## Decision tables

#### Admin Menu option selection outcome

| Option valid (numeric, 1 to 6) | Program name begins with 'DUMMY' | Program defined in the CICS region | Admin Menu response | Rule |
|---|---|---|---|---|
| No | - | - | Redisplay menu with 'Please enter a valid option number...', no transfer | SOAA-BR-004 |
| Yes | No | Yes | Transfer to the option's program with origin CA00/COADM01C and program context 0 | SOAA-BR-006 |
| Yes | No | No | Redisplay menu with green 'This option is not installed ...' under CA00 | SOAA-BR-007 |
| Yes | Yes | - | Redisplay menu with green 'This option is not installed ...' | SOAA-BR-008 |

#### Admin Menu key handling

| Key pressed | Admin Menu response | Rule |
|---|---|---|
| Enter | Read and process the option entered | SOAA-BR-002 |
| Any key other than Enter or PF3 | Redisplay menu with 'Invalid key pressed. Please see below...' | SOAA-BR-005 |
| PF3 | **Gap:** No rule says what the Admin Menu does when PF3 is pressed; R3 only excludes it from the invalid-key handling. | |

