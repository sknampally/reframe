# Implementation plan: Build a screen map (UP-C01)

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

- UP-BR-001: A build step parameterised by screen name (the legacy sample uses the placeholder 'CICSMAP'); in the new application this is part of the front-end build pipeline, run per screen, not a scheduled business job.
- UP-BR-002: Compiling the screen definition into its rendered form is ordinary UI build tooling; no intermediate artefact needs to be kept.
- UP-BR-003: Publishing the built screen under its name into the deployable application bundle; temporary build outputs are discarded afterwards.
- UP-BR-004: Generate the screen's field model (a shared typed view-model or schema) from the same definition the screen is built from, so the UI and back end share one contract.

## Decision tables

None.
