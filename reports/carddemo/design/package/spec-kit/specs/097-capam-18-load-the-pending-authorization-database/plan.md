# Implementation plan: Load the pending authorization database (CAPAM-C18)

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

- CIPAUDTY (working storage of PAUDBLOD): see data-contracts.md.
- CIPAUSMY (working storage of PAUDBLOD): see data-contracts.md.
- IMSFUNCS (working storage of PAUDBLOD): see data-contracts.md.
- PAUTBPCB (working storage of PAUDBLOD): see data-contracts.md.

## Design notes

- CAPAM-BR-166: A batch load job that writes into the live pending authorization store while the online application keeps running. It uses the same data access as the online screens, so its inserts do not conflict with online updates.
- CAPAM-BR-167: The job takes two inputs: the summary extract and the authorization detail extract that the unload job produces, in that order. Their locations are job parameters.
- CAPAM-BR-168: Two ordered phases: load all summaries to the end of the summary extract, then load the authorizations. Authorizations depend on their summary already existing, for example through a foreign key from authorization to account summary.
- CAPAM-BR-170: Insert each summary keyed by account ID. A duplicate-key result is not an error: keep the existing row unchanged (insert-if-absent, not upsert).
- CAPAM-BR-174: Before inserting an authorization, do a keyed lookup of the account summary by the authorization's account ID. Skip the authorization if the account ID is not numeric or the summary is not found.
- CAPAM-BR-176: Insert the authorization as a child of the found summary, keyed by account ID plus authorization key. A duplicate key keeps the existing row unchanged (insert-if-absent).

## Decision tables

#### Loading a pending authorization detail record

| Account key numeric | Summary lookup status | Detail insert status | Load action | Rule |
|---|---|---|---|---|
| No | not looked up | not inserted | Skip record without a message | CAPAM-BR-175 |
| Yes | not blank (not found or other) | not inserted | Skip detail without message; run continues | CAPAM-BR-177 |
| Yes | blank (found) | blank | Insert as child; display 'CHILD SEGMENT INSERTED SUCCESS' | CAPAM-BR-176 |
| Yes | blank (found) | 'II' | Display 'CHILD SEGMENT ALREADY IN DB'; keep existing; continue | CAPAM-BR-178 |
| Yes | blank (found) | any other status | Display 'INSERT CALL FAIL FOR CHILD:' and 'IMS LOAD ABENDING ...'; end with return code 16 | CAPAM-BR-179 |

#### Loading a pending authorization summary record

| Summary insert status | Load action | Rule |
|---|---|---|
| blank | Display 'ROOT INSERT SUCCESS' | CAPAM-BR-170 |
| 'II' | Display 'ROOT SEGMENT ALREADY IN DB'; keep existing; continue | CAPAM-BR-171 |
| any other status | Display 'ROOT INSERT FAILED :' and 'IMS LOAD ABENDING ...'; end with return code 16 | CAPAM-BR-172 |

