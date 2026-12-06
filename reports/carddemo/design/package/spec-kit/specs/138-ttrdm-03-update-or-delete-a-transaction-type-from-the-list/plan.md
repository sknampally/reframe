# Implementation plan: Update or delete a transaction type from the list (TTRDM-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Transaction types (S-TRAN-TYPE-LIST)

Filter and page transaction types, edit a description in its row, delete a type after confirming, or add a new one.

Prototype: `ui-reference/index.html#/S-TRAN-TYPE-LIST`. Replaces the legacy screens CTRTLIA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Edit description | button | Row action making that row's description editable; one row at a time, so no action code is typed | One row at a time (legacy 'Action code selected is invalid', 'Please select only 1 action'). |  | TTRDM-REQ-F-039, TTRDM-REQ-F-040, TTRDM-REQ-F-041 |
| Description | text | The row's description while editing | Required: 'Transaction Desc must be supplied.' Letters, digits and spaces only: 'Transaction Desc can have numbers or alphabets only.' Unchanged: 'No change detected with respect to database values.' |  | TTRDM-REQ-F-042, TTRDM-REQ-F-043, TTRDM-REQ-F-044 |
| Save description | button | Asks to confirm, then saves; changing the filters or row first cancels the pending save | The save is honoured only while an update is pending and nothing changed since the prompt. |  | TTRDM-REQ-F-049, TTRDM-REQ-F-050 |
| Save description? | dialog | Old and new description; Save / Cancel |  |  | TTRDM-REQ-F-045 |
| Delete transaction type? | dialog | Names the type; Delete / Cancel; a type other records still use cannot be deleted and the dialog says so | Delete is carried out only while a delete is pending and the filters and row are unchanged since it was asked. |  |  |


## Data model

#### TRANSACTION_TYPE

Table of COTRTLIC. Source: `app/app-transaction-type-db2/ddl/TRNTYPE.ddl`.

Table `TRANSACTION_TYPE`:

| Column | Key | Declared as | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TR_TYPE | primary | CHAR(2) NOT NULL | text, 2 characters | string | VARCHAR(2) |  |
| TR_DESCRIPTION |  | VARCHAR(50) NOT NULL | text, 50 characters | string | VARCHAR(50) |  |

Host variables: copybook DCLTRTYP, declared as the table is.
Also defined in: `app/app-transaction-type-db2/ctl/DB2CREAT.ctl`.

- COCOM01Y (working storage of COTRTLIC): see data-contracts.md.
- COTTL01Y (working storage of COTRTLIC): see data-contracts.md.
- CSDAT01Y (working storage of COTRTLIC): see data-contracts.md.
- CSDB2RPY (working storage of COTRTLIC): see data-contracts.md.
- CSDB2RWY (working storage of COTRTLIC): see data-contracts.md.
- CSMSG01Y (working storage of COTRTLIC): see data-contracts.md.
- CSSTRPFY (working storage of COTRTLIC): see data-contracts.md.
- CSUSR01Y (working storage of COTRTLIC): see data-contracts.md.
- CVACT02Y (working storage of COTRTLIC): see data-contracts.md.
- CVCRD01Y (working storage of COTRTLIC): see data-contracts.md.

## Design notes

- TTRDM-BR-040: The list's submit request carries the two filters and, for each listed row, its type code, action and edited description; the service trims descriptions and treats '*' or blank as absent before any check.
- TTRDM-BR-041: Same input normalisation as the list submit: one shared function trims each row's description and maps '*' or all spaces to 'not supplied', so every check sees the same value.
- TTRDM-BR-044: Selection checking is a small pure function over the submitted rows: it counts 'D', 'U', blank and other actions and returns the topmost 'D' or 'U' row as the selected row; it runs only when the filters are unchanged.
- TTRDM-BR-045: Keep the selected row's type code (not its screen position) in the pending-action state returned to the client, and compare it on the next submit; a different row means the selection changed and any confirmation is not honoured.

## Decision tables

#### Row action selection on Enter

| Filters changed | Invalid action code on any row | Rows carrying an action code | Selection result | Rule |
|---|---|---|---|---|
| Yes | - | - | Clear all row action selections without checking them | TTRDM-BR-042 |
| Yes | - | 1 ('D' or 'U') | Keep action code on the same screen line of the newly read list; no confirmation message | TTRDM-BR-043 |
| No | Yes | - | Reject with 'Action code selected is invalid'; row highlighted red; no delete or update | TTRDM-BR-046 |
| No | - | 2 to 7 | Reject with 'Please select only 1 action'; rows highlighted red; no delete or update | TTRDM-BR-047 |
| No | No | 1 ('U') | Redisplay page with description open for editing, update pending; show 'Update HIGHLIGHTED row. Press F10 to save' | TTRDM-BR-054 |
| No | No | 1 ('D') | **Gap:** No rule says what the list shows or prompts when exactly one row is marked 'D' with unchanged filters. | |
| Yes | - | 1 ('D' or 'U') | **Gap:** R37 clears all row action selections while R58 keeps the action code on the same screen line; an expert should confirm which applies. | |

#### New description check for a 'U' row

| Equals stored description (ignoring case and surrounding spaces) | Blank or '*' | Only letters, digits and spaces | Description check result | Rule |
|---|---|---|---|---|
| Yes | - | - | Show 'No change detected with respect to database values.'; no other checks | TTRDM-BR-050 |
| No | Yes | - | Reject with 'Transaction Desc must be supplied.' unless an earlier message is set | TTRDM-BR-051 |
| No | No | No | Reject with 'Transaction Desc can have numbers or alphabets only.' unless an earlier message is set | TTRDM-BR-052 |
| No | No | Yes | **Gap:** No rule states that a changed, letters-and-digits description passes the check; only the confirmation prompt for a valid update (R60) implies it. | |

#### F10 confirmation handling

| Delete or update awaiting confirmation | Filters or selected row changed since prompt | Filters unchanged and action moved to another row | F10 result | Rule |
|---|---|---|---|---|
| No | - | - | Treat F10 as Enter | TTRDM-BR-057 |
| Yes | Yes | - | Treat F10 as Enter; apply no delete or update | TTRDM-BR-058 |
| Yes | Yes | Yes | Ask for confirmation of the action on the newly selected row | TTRDM-BR-059 |
| Yes | No | - | **Gap:** No rule says that the pending update or delete is saved, or what message follows, when F10 is pressed and nothing changed since the prompt (apart from a delete with child records being kept pending, R13). | |

