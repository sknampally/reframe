# Implementation plan: Set up transaction file generation groups (UP-C08)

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

None found in the source.

## Design notes

- UP-BR-045: A retention policy on daily transaction file versions: keep the latest 5 and delete the oldest when a new one is written (e.g. versioned object storage with a lifecycle rule or dated partitions with a cleanup).
- UP-BR-046: The same keep-latest-5 retention policy on transaction backups.
- UP-BR-047: The same keep-latest-5 retention policy on combined transaction files.
- UP-BR-048: The same keep-latest-5 retention policy on transaction reports.
- UP-BR-049: The same keep-latest-5 retention policy on system transaction files.

## Decision tables

#### Generation group definition outcome

| Generation group | Definition condition code | Job action | Rule |
|---|---|---|---|
| AWS.M2.CARDDEMO.TRANSACT.DALY | 12 | Reset highest return code to 0 and go on to the next definition | UP-BR-050 |
| AWS.M2.CARDDEMO.TRANSACT.BKUP | 12 | Reset highest return code to 0 and go on to the next definition | UP-BR-051 |
| AWS.M2.CARDDEMO.TRANSACT.COMBINED | 12 | Reset highest return code to 0 | UP-BR-054 |
| AWS.M2.CARDDEMO.TRANREPT | 12 | Reset highest return code to 0 and go on to the next definition | UP-BR-052 |
| AWS.M2.CARDDEMO.SYSTRAN | 12 | Reset highest return code to 0 and go on to the next definition | UP-BR-053 |
| Any group | Non-zero code other than 12 | **Gap:** No rule says what the job does when a group definition fails with a condition code other than 12. | |

