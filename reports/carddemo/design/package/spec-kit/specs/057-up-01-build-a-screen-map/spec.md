# Feature specification: Build a screen map

**Feature:** UP-C01 · Unassigned-Programs · Programs not in a business function

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (UP-C01)

As a system builder, I want the screen-map build job to assemble, link-edit and generate the copybook for a named map, so that the online screens and the programs that use them share one map definition.

Builds a named screen definition so that the online screens and the programs behind them work from one shared definition of each screen's layout and fields. It serves the team that builds and releases the application. It must never let the screen a user sees and the field layout a program reads drift apart.

**Acceptance scenarios:**

1. **Given** map name (MAPNAME): CICSMAP; high-level qualifier (HLQ): AWS.M2, **when** the sample screen-map build job (BMSCMP) processes these inputs, **then** The build reads AWS.M2.CARDDEMO.BMS(CICSMAP) and writes AWS.M2.CARDDEMO.LOADLIB(CICSMAP) and AWS.M2.CARDDEMO.CPY(CICSMAP). (UP-C01-AC-01)
2. **Given** map name: CICSMAP, **when** the screen-map build procedure (BUILDBMS) processes these inputs, **then** The map source copied from AWS.M2.CARDDEMO.BMS(CICSMAP) is assembled into a temporary object deck for the link-edit step. (UP-C01-AC-02)
3. **Given** map name: CICSMAP; high-level qualifier: AWS.M2, **when** the screen-map build procedure (BUILDBMS) processes these inputs, **then** The map is stored as AWS.M2.CARDDEMO.LOADLIB(CICSMAP) and the temporary object deck is deleted. (UP-C01-AC-03)
4. **Given** map name: CICSMAP; high-level qualifier: AWS.M2, **when** the screen-map build procedure (BUILDBMS) processes these inputs, **then** The copybook is written to AWS.M2.CARDDEMO.CPY(CICSMAP) and the listing to AWS.M2.CARDDEMO.LST(CICSMAP); no load module is produced by this step. (UP-C01-AC-04)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C01-N-01**: The system shall build each screen from a single named screen definition, so that the displayed screen and the field layout the programs use always come from the same source. (restates UP-REQ-F-001, UP-REQ-F-002, UP-REQ-F-003, UP-REQ-F-004)

## Requirements

### Functional requirements

- **UP-REQ-F-001** (design note): The system shall build each screen from a single named screen definition, so that the displayed screen and the field layout the programs use always come from the same source. *As built today:* The system shall run the map build procedure (BUILDBMS) once for the map named 'CICSMAP' under the high-level qualifier 'AWS.M2', so that its copy, assemble, link-edit and copybook steps all act on that one map member, where 'CICSMAP' is a placeholder to be replaced with the real map name. Rules: UP-BR-001.
- **UP-REQ-F-002** (design note): The system shall build each screen from a single named screen definition, so that the displayed screen and the field layout the programs use always come from the same source. *As built today:* The system shall assemble the copied map source in physical-map mode (SYSPARM(MAP),DECK,NOLOAD) with the CICS, system and language-environment macro libraries, writing a temporary 80-byte object deck that is passed to the link-edit step. Rules: UP-BR-002.
- **UP-REQ-F-003** (design note): The system shall build each screen from a single named screen definition, so that the displayed screen and the field layout the programs use always come from the same source. *As built today:* The system shall link-edit the assembled map object with options 'LIST,LET,XREF' into the load library as a member of the map's name, and delete the temporary object afterwards. Rules: UP-BR-003.
- **UP-REQ-F-004** (design note): The system shall build each screen from a single named screen definition, so that the displayed screen and the field layout the programs use always come from the same source. *As built today:* The system shall assemble the copied map source a second time in copybook mode (SYSPARM(DSECT),DECK,NOLOAD) with the CICS, system and language-environment macro libraries, writing the listing to the listing library member and the generated 80-byte copybook to the copybook library member of the map's name, held exclusively during the step. Rules: UP-BR-004.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-001 | Build the CICSMAP screen map | design note | THE sample screen-map build job (BMSCMP) SHALL run the map build procedure (BUILDBMS) once, for the map named 'CICSMAP' under the high-level qualifier 'AWS.M2', so that its copy, assemble, link-edit and copybook steps all act on that one map member; 'CICSMAP' is a placeholder the job's comments say to replace with the real map name. | medium | samples/jcl/BMSCMP.jcl:4-6, samples/jcl/BMSCMP.jcl:32, samples/jcl/BMSCMP.jcl:37-38, samples/proc/BUILDBMS.prc:23-29 |
| UP-BR-002 | Assemble the physical map object deck | design note | THE screen-map build procedure (BUILDBMS) SHALL assemble the copied map source in physical-map mode (SYSPARM(MAP),DECK,NOLOAD) with the CICS, system and language-environment macro libraries, writing a temporary 80-byte object deck that is passed to the link-edit step. | medium | samples/proc/BUILDBMS.prc:36-43, samples/proc/BUILDBMS.prc:49-62 |
| UP-BR-003 | Link-edit the map into the load library | design note | THE screen-map build procedure (BUILDBMS) SHALL link-edit the assembled map object (with options 'LIST,LET,XREF') into the load library as a member of the map's name, and delete the temporary object afterwards. | medium | samples/proc/BUILDBMS.prc:26, samples/proc/BUILDBMS.prc:68-72 |
| UP-BR-004 | Generate the map definition copybook | design note | THE screen-map build procedure (BUILDBMS) SHALL assemble the copied map source a second time in copybook mode (SYSPARM(DSECT),DECK,NOLOAD) with the CICS, system and language-environment macro libraries, writing the listing to the listing library member and the generated 80-byte copybook to the copybook library member of the map's name, held exclusively during the step. | medium | samples/proc/BUILDBMS.prc:27-29, samples/proc/BUILDBMS.prc:78-92 |

### Key entities

None found in the source.

### Needs clarification

- DEF-150: Confirm this is deliberate: As shipped, the job builds a map named 'CICSMAP', and no map of that name exists in the source, so the job only works after someone edits in a real map name. (Subject-matter expert) On UP-BR-001.

### Decision table gaps

None.
