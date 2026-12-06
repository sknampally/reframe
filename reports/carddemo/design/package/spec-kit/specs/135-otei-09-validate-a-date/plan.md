# Implementation plan: Validate a date (OTEI-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

No screens: it runs as online. Also in its journeys, with nothing of this capability: Add transaction (S-TRANSACTION-ADD).

## Data model

None found in the source.

## Design notes

- OTEI-BR-089: A stateless date check (a shared library function or small internal service) that takes a 10-character date and a 10-character format, checks it with a standard calendar library, and builds a new result every call. It keeps the legacy message numbers (2507, 2513, 2517, 2518, 2520, 2521) so callers can still accept 2513 as described in the add-transaction checks.
- OTEI-BR-091: Return the severity as a typed result field (zero meaning valid) next to the message, so callers decide on the code rather than by parsing the text.

## Decision tables

#### Date validation result text by calendar service feedback

| Calendar service feedback | Result text reported | Rule |
|---|---|---|
| Insufficient data (X'000309CB59C3C5C5', message 2507) | 'Insufficient' | OTEI-BR-092 |
| Invalid era (X'000309CD59C3C5C5') | 'Invalid Era ' | OTEI-BR-093 |
| Unsupported range (X'000309D159C3C5C5', message 2513) | 'Unsupp. Range ' | OTEI-BR-094 |
| Invalid month (X'000309D559C3C5C5', message 2517) | 'Invalid month ' | OTEI-BR-095 |
| Bad mask (X'000309D659C3C5C5', message 2518) | 'Bad Pic String ' | OTEI-BR-096 |
| Non-numeric data (X'000309D859C3C5C5', message 2520) | 'Nonnumeric data' | OTEI-BR-097 |
| Year-in-era zero (X'000309D959C3C5C5', message 2521) | 'YearInEra is 0 ' | OTEI-BR-098 |
| None of the recognised outcomes | 'Date is invalid' | OTEI-BR-099 |
| Valid | **Gap:** Recognised as an outcome, but no rule gives the result text reported for a valid date. | |
| Bad date value | **Gap:** Recognised as an outcome, but no rule gives the result text or message number reported for a bad date value. | |

