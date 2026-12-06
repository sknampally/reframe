# Requirements: Build a screen map (UP-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Programs not in a business function · Unassigned-Programs · runs as scheduled job · risk low

## Introduction

Builds a named screen definition so that the online screens and the programs behind them work from one shared definition of each screen's layout and fields. It serves the team that builds and releases the application. It must never let the screen a user sees and the field layout a program reads drift apart.

**User story:** As a system builder, I want the screen-map build job to assemble, link-edit and generate the copybook for a named map, so that the online screens and the programs that use them share one map definition.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C01-N-01**: The system shall build each screen from a single named screen definition, so that the displayed screen and the field layout the programs use always come from the same source. (restates UP-REQ-F-001, UP-REQ-F-002, UP-REQ-F-003, UP-REQ-F-004)

## Requirements

### Requirement 1: UP-REQ-F-001 (design note)

**Business need (UP-C01-N-01):** The system shall build each screen from a single named screen definition, so that the displayed screen and the field layout the programs use always come from the same source.

**As built today:** The system shall run the map build procedure (BUILDBMS) once for the map named 'CICSMAP' under the high-level qualifier 'AWS.M2', so that its copy, assemble, link-edit and copybook steps all act on that one map member, where 'CICSMAP' is a placeholder to be replaced with the real map name.

#### Acceptance criteria

1. The system shall run the map build procedure (BUILDBMS) once for the map named 'CICSMAP' under the high-level qualifier 'AWS.M2', so that its copy, assemble, link-edit and copybook steps all act on that one map member, where 'CICSMAP' is a placeholder to be replaced with the real map name. (rules UP-BR-001)
2. GIVEN map name (MAPNAME): CICSMAP; high-level qualifier (HLQ): AWS.M2 WHEN the sample screen-map build job (BMSCMP) processes these inputs THEN The build reads AWS.M2.CARDDEMO.BMS(CICSMAP) and writes AWS.M2.CARDDEMO.LOADLIB(CICSMAP) and AWS.M2.CARDDEMO.CPY(CICSMAP). (UP-C01-AC-01; UP-BR-001)

### Requirement 2: UP-REQ-F-002 (design note)

**Business need (UP-C01-N-01):** The system shall build each screen from a single named screen definition, so that the displayed screen and the field layout the programs use always come from the same source.

**As built today:** The system shall assemble the copied map source in physical-map mode (SYSPARM(MAP),DECK,NOLOAD) with the CICS, system and language-environment macro libraries, writing a temporary 80-byte object deck that is passed to the link-edit step.

#### Acceptance criteria

1. The system shall assemble the copied map source in physical-map mode (SYSPARM(MAP),DECK,NOLOAD) with the CICS, system and language-environment macro libraries, writing a temporary 80-byte object deck that is passed to the link-edit step. (rules UP-BR-002)
2. GIVEN map name: CICSMAP WHEN the screen-map build procedure (BUILDBMS) processes these inputs THEN The map source copied from AWS.M2.CARDDEMO.BMS(CICSMAP) is assembled into a temporary object deck for the link-edit step. (UP-C01-AC-02; UP-BR-002)

### Requirement 3: UP-REQ-F-003 (design note)

**Business need (UP-C01-N-01):** The system shall build each screen from a single named screen definition, so that the displayed screen and the field layout the programs use always come from the same source.

**As built today:** The system shall link-edit the assembled map object with options 'LIST,LET,XREF' into the load library as a member of the map's name, and delete the temporary object afterwards.

#### Acceptance criteria

1. The system shall link-edit the assembled map object with options 'LIST,LET,XREF' into the load library as a member of the map's name, and delete the temporary object afterwards. (rules UP-BR-003)
2. GIVEN map name: CICSMAP; high-level qualifier: AWS.M2 WHEN the screen-map build procedure (BUILDBMS) processes these inputs THEN The map is stored as AWS.M2.CARDDEMO.LOADLIB(CICSMAP) and the temporary object deck is deleted. (UP-C01-AC-03; UP-BR-003)

### Requirement 4: UP-REQ-F-004 (design note)

**Business need (UP-C01-N-01):** The system shall build each screen from a single named screen definition, so that the displayed screen and the field layout the programs use always come from the same source.

**As built today:** The system shall assemble the copied map source a second time in copybook mode (SYSPARM(DSECT),DECK,NOLOAD) with the CICS, system and language-environment macro libraries, writing the listing to the listing library member and the generated 80-byte copybook to the copybook library member of the map's name, held exclusively during the step.

#### Acceptance criteria

1. The system shall assemble the copied map source a second time in copybook mode (SYSPARM(DSECT),DECK,NOLOAD) with the CICS, system and language-environment macro libraries, writing the listing to the listing library member and the generated 80-byte copybook to the copybook library member of the map's name, held exclusively during the step. (rules UP-BR-004)
2. GIVEN map name: CICSMAP; high-level qualifier: AWS.M2 WHEN the screen-map build procedure (BUILDBMS) processes these inputs THEN The copybook is written to AWS.M2.CARDDEMO.CPY(CICSMAP) and the listing to AWS.M2.CARDDEMO.LST(CICSMAP); no load module is produced by this step. (UP-C01-AC-04; UP-BR-004)
