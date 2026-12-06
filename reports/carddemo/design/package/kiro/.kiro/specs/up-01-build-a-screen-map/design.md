# Design: Build a screen map (UP-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Builds a named screen definition so that the online screens and the programs behind them work from one shared definition of each screen's layout and fields. It serves the team that builds and releases the application. It must never let the screen a user sees and the field layout a program reads drift apart.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-001 | Build the CICSMAP screen map | design note | THE sample screen-map build job (BMSCMP) SHALL run the map build procedure (BUILDBMS) once, for the map named 'CICSMAP' under the high-level qualifier 'AWS.M2', so that its copy, assemble, link-edit and copybook steps all act on that one map member; 'CICSMAP' is a placeholder the job's comments say to replace with the real map name. | medium | samples/jcl/BMSCMP.jcl:4-6, samples/jcl/BMSCMP.jcl:32, samples/jcl/BMSCMP.jcl:37-38, samples/proc/BUILDBMS.prc:23-29 |
| UP-BR-002 | Assemble the physical map object deck | design note | THE screen-map build procedure (BUILDBMS) SHALL assemble the copied map source in physical-map mode (SYSPARM(MAP),DECK,NOLOAD) with the CICS, system and language-environment macro libraries, writing a temporary 80-byte object deck that is passed to the link-edit step. | medium | samples/proc/BUILDBMS.prc:36-43, samples/proc/BUILDBMS.prc:49-62 |
| UP-BR-003 | Link-edit the map into the load library | design note | THE screen-map build procedure (BUILDBMS) SHALL link-edit the assembled map object (with options 'LIST,LET,XREF') into the load library as a member of the map's name, and delete the temporary object afterwards. | medium | samples/proc/BUILDBMS.prc:26, samples/proc/BUILDBMS.prc:68-72 |
| UP-BR-004 | Generate the map definition copybook | design note | THE screen-map build procedure (BUILDBMS) SHALL assemble the copied map source a second time in copybook mode (SYSPARM(DSECT),DECK,NOLOAD) with the CICS, system and language-environment macro libraries, writing the listing to the listing library member and the generated 80-byte copybook to the copybook library member of the map's name, held exclusively during the step. | medium | samples/proc/BUILDBMS.prc:27-29, samples/proc/BUILDBMS.prc:78-92 |

### Worked examples

- UP-BR-001: map name (MAPNAME) = CICSMAP; high-level qualifier (HLQ) = AWS.M2 → The build reads AWS.M2.CARDDEMO.BMS(CICSMAP) and writes AWS.M2.CARDDEMO.LOADLIB(CICSMAP) and AWS.M2.CARDDEMO.CPY(CICSMAP).
- UP-BR-002: map name = CICSMAP → The map source copied from AWS.M2.CARDDEMO.BMS(CICSMAP) is assembled into a temporary object deck for the link-edit step.
- UP-BR-003: map name = CICSMAP; high-level qualifier = AWS.M2 → The map is stored as AWS.M2.CARDDEMO.LOADLIB(CICSMAP) and the temporary object deck is deleted.
- UP-BR-004: map name = CICSMAP; high-level qualifier = AWS.M2 → The copybook is written to AWS.M2.CARDDEMO.CPY(CICSMAP) and the listing to AWS.M2.CARDDEMO.LST(CICSMAP); no load module is produced by this step.

## Decision tables

None.

## Design notes

- UP-BR-001: A build step parameterised by screen name (the legacy sample uses the placeholder 'CICSMAP'); in the new application this is part of the front-end build pipeline, run per screen, not a scheduled business job.
- UP-BR-002: Compiling the screen definition into its rendered form is ordinary UI build tooling; no intermediate artefact needs to be kept.
- UP-BR-003: Publishing the built screen under its name into the deployable application bundle; temporary build outputs are discarded afterwards.
- UP-BR-004: Generate the screen's field model (a shared typed view-model or schema) from the same definition the screen is built from, so the UI and back end share one contract.

## Open questions

- DEF-150: Confirm this is deliberate: As shipped, the job builds a map named 'CICSMAP', and no map of that name exists in the source, so the job only works after someone edits in a real map name. (Subject-matter expert) On UP-BR-001.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (4 in all).