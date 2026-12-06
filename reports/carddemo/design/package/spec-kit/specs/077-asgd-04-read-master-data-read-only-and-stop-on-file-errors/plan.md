# Implementation plan: Read master data read-only and stop on file errors (ASGD-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as scheduled job.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

No screens: it runs as scheduled job.

## Data model

- COSTM01 (working storage of CBSTM03A): see data-contracts.md.
- CUSTREC (working storage of CBSTM03A): see data-contracts.md.
- CVACT01Y (working storage of CBSTM03A): see data-contracts.md.
- CVACT03Y (working storage of CBSTM03A): see data-contracts.md.

## Design notes

- ASGD-BR-024: Read transactions and card cross-references through read-only, ordered queries (by key), e.g. a read-only connection or repository with no write methods.
- ASGD-BR-025: Look up customers by customer ID and accounts by account ID with read-only keyed lookups returning a typed record, not a fixed 1,000-byte data area.

## Decision tables

#### File request outcome by file and status

| File | Operation | Status returned | Statement run action | Rule |
|---|---|---|---|---|
| CUSTFILE | read by key | not '00' | Display 'ERROR READING CUSTFILE' and the return code; abend, no further statements | ASGD-BR-029 |
| ACCTFILE | read by key | not '00' | Display 'ERROR READING ACCTFILE' and the return code; abend, no further statements | ASGD-BR-031 |
| CUSTFILE or ACCTFILE | read by key | not '00' | Stop the run abnormally rather than skip the card | ASGD-BR-030 |
| TRNXFILE | open or first read | other than '00' or '04' | Display 'ERROR OPENING TRNXFILE' or 'ERROR READING TRNXFILE' with the return code; abend | ASGD-BR-032 |
| Not TRNXFILE, XREFFILE, CUSTFILE or ACCTFILE | any | none | Return without touching any file; return code left as caller set it | ASGD-BR-028 |
| XREFFILE | open or read | other than '00' or '10' | **Gap:** No rule says what the statement run does when the cross-reference file cannot be opened or read. | |
| TRNXFILE | later read (after the first) | other than '00', '04' or '10' | **Gap:** No rule says what happens when a later transaction read fails. | |
| Any of the four files | close | not '00' | **Gap:** No rule says what happens when closing a file fails. | |
| CUSTFILE or ACCTFILE | open | not '00' | **Gap:** No rule says what happens when the customer or account file cannot be opened. | |

