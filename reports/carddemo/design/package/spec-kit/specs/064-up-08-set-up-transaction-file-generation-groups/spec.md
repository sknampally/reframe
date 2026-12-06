# Feature specification: Set up transaction file generation groups

**Feature:** UP-C08 · Unassigned-Programs · Programs not in a business function

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (UP-C08)

As a system administrator, I want the transaction file generation groups defined with a fixed number of kept generations, so that transaction files, backups and reports keep a limited history.

Sets up limited history for the transaction files: daily transactions, transaction backups, combined transactions, transaction reports and system transactions each keep their five most recent versions. It is for system administrators keeping storage and history under control. It must never keep more than five versions of each, and running the setup again must not fail because it was done before.

**Acceptance scenarios:**

1. **Given** generations of AWS.M2.CARDDEMO.TRANSACT.DALY already held: 5; new generation created: yes, **when** the generation-group setup job (DEFGDGB) processes these inputs, **then** The oldest generation is removed and its data erased, leaving the 5 newest. (UP-C08-AC-01)
2. **Given** generations of AWS.M2.CARDDEMO.TRANSACT.BKUP already held: 5; new backup generation created: yes, **when** the generation-group setup job (DEFGDGB) processes these inputs, **then** The oldest backup generation is removed and its data erased, leaving the 5 newest. (UP-C08-AC-02)
3. **Given** generations of AWS.M2.CARDDEMO.TRANSACT.COMBINED already held: 5; new generation created: yes, **when** the generation-group setup job (DEFGDGB) processes these inputs, **then** The oldest generation is removed and its data erased, leaving the 5 newest. (UP-C08-AC-03)
4. **Given** generations of AWS.M2.CARDDEMO.TRANREPT already held: 5; new report generation created: yes, **when** the generation-group setup job (DEFGDGB) processes these inputs, **then** The oldest report generation is removed and its data erased, leaving the 5 newest. (UP-C08-AC-04)
5. **Given** generations of AWS.M2.CARDDEMO.SYSTRAN already held: 5; new generation created: yes, **when** the generation-group setup job (DEFGDGB) processes these inputs, **then** The oldest generation is removed and its data erased, leaving the 5 newest. (UP-C08-AC-05)
6. **Given** AWS.M2.CARDDEMO.TRANSACT.DALY: already defined, **when** the generation-group setup job processes these inputs, **then** The define ends with code 12, the job's return code is set back to 0 and the next group is defined. (UP-C08-AC-06)
7. **Given** AWS.M2.CARDDEMO.TRANSACT.BKUP: already defined, **when** the generation-group setup job processes these inputs, **then** The define ends with code 12, the job's return code is set back to 0 and the next group is defined. (UP-C08-AC-07)
8. **Given** AWS.M2.CARDDEMO.TRANREPT: already defined, **when** the generation-group setup job processes these inputs, **then** The define ends with code 12, the job's return code is set back to 0 and the next group is defined. (UP-C08-AC-08)
9. **Given** AWS.M2.CARDDEMO.SYSTRAN: already defined, **when** the generation-group setup job processes these inputs, **then** The define ends with code 12, the job's return code is set back to 0 and the next group is defined. (UP-C08-AC-09)
10. **Given** AWS.M2.CARDDEMO.TRANSACT.COMBINED: already defined, **when** the generation-group setup job processes these inputs, **then** The define ends with code 12 and the job's return code is set back to 0. (UP-C08-AC-10)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C08-N-01**: The system shall keep only the five most recent versions of each of the daily transaction file, transaction backup, combined transaction file, transaction report and system transaction file, removing the oldest when a sixth is created. (restates UP-REQ-F-042, UP-REQ-F-043, UP-REQ-F-044, UP-REQ-F-045, UP-REQ-F-046)
- **UP-C08-N-02**: The system shall allow the history setup to be run again safely, treating an already existing history as success and going on with the rest of the setup. (restates UP-REQ-F-047, UP-REQ-F-048)

## Requirements

### Functional requirements

- **UP-REQ-F-042** (design note): The system shall keep only the five most recent versions of each of the daily transaction file, transaction backup, combined transaction file, transaction report and system transaction file, removing the oldest when a sixth is created. *As built today:* The system shall define the daily transaction file group 'AWS.M2.CARDDEMO.TRANSACT.DALY' to keep at most 5 generations, erasing (SCRATCH) the oldest generation when a new one would exceed that limit. Rules: UP-BR-045.
- **UP-REQ-F-043** (design note): The system shall keep only the five most recent versions of each of the daily transaction file, transaction backup, combined transaction file, transaction report and system transaction file, removing the oldest when a sixth is created. *As built today:* The system shall define the transaction backup group 'AWS.M2.CARDDEMO.TRANSACT.BKUP' to keep at most 5 generations, erasing (SCRATCH) the oldest generation when a new one would exceed that limit. Rules: UP-BR-046.
- **UP-REQ-F-044** (design note): The system shall keep only the five most recent versions of each of the daily transaction file, transaction backup, combined transaction file, transaction report and system transaction file, removing the oldest when a sixth is created. *As built today:* The system shall define the combined transaction file group 'AWS.M2.CARDDEMO.TRANSACT.COMBINED' to keep at most 5 generations, erasing (SCRATCH) the oldest generation when a new one would exceed that limit. Rules: UP-BR-047.
- **UP-REQ-F-045** (design note): The system shall keep only the five most recent versions of each of the daily transaction file, transaction backup, combined transaction file, transaction report and system transaction file, removing the oldest when a sixth is created. *As built today:* The system shall define the transaction report group 'AWS.M2.CARDDEMO.TRANREPT' to keep at most 5 generations, erasing (SCRATCH) the oldest generation when a new one would exceed that limit. Rules: UP-BR-048.
- **UP-REQ-F-046** (design note): The system shall keep only the five most recent versions of each of the daily transaction file, transaction backup, combined transaction file, transaction report and system transaction file, removing the oldest when a sixth is created. *As built today:* The system shall define the system transaction file group 'AWS.M2.CARDDEMO.SYSTRAN' to keep at most 5 generations, erasing (SCRATCH) the oldest generation when a new one would exceed that limit. Rules: UP-BR-049.
- **UP-REQ-F-047** (error handling): The system shall allow the history setup to be run again safely, treating an already existing history as success and going on with the rest of the setup. *As built today:* If defining the daily transaction, transaction backup, transaction report or system transaction file group ends with condition code 12 (for example because the group already exists), then the system shall reset the job's highest return code to 0 and go on to the next definition. Rules: UP-BR-050, UP-BR-051, UP-BR-052, UP-BR-053.
- **UP-REQ-F-048** (error handling): The system shall allow the history setup to be run again safely, treating an already existing history as success and going on with the rest of the setup. *As built today:* If defining the combined transaction file group ends with condition code 12 (for example because the group already exists), then the system shall reset the job's highest return code to 0. Rules: UP-BR-054.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-045 | Retain five transaction backup generations | design note | THE generation-group setup job (DEFGDGB) SHALL define the daily transaction file group 'AWS.M2.CARDDEMO.TRANSACT.DALY' to keep at most 5 generations, erasing (SCRATCH) the oldest generation when a new one would exceed that limit. | medium | app/jcl/DEFGDGB.jcl:21-23, app/jcl/DEFGDGB.jcl:30-35 |
| UP-BR-046 | Retain five transaction backup generations | design note | THE generation-group setup job (DEFGDGB) SHALL define the transaction backup group 'AWS.M2.CARDDEMO.TRANSACT.BKUP' to keep at most 5 generations, erasing (SCRATCH) the oldest generation when a new one would exceed that limit. | medium | app/jcl/DEFGDGB.jcl:21-29 |
| UP-BR-047 | Retain five transaction backup generations | design note | THE generation-group setup job (DEFGDGB) SHALL define the combined transaction file group 'AWS.M2.CARDDEMO.TRANSACT.COMBINED' to keep at most 5 generations, erasing (SCRATCH) the oldest generation when a new one would exceed that limit. | medium | app/jcl/DEFGDGB.jcl:21-23, app/jcl/DEFGDGB.jcl:54-59 |
| UP-BR-048 | Retain five transaction backup generations | design note | THE generation-group setup job (DEFGDGB) SHALL define the transaction report group 'AWS.M2.CARDDEMO.TRANREPT' to keep at most 5 generations, erasing (SCRATCH) the oldest generation when a new one would exceed that limit. | medium | app/jcl/DEFGDGB.jcl:21-23, app/jcl/DEFGDGB.jcl:36-41 |
| UP-BR-049 | Retain five transaction backup generations | design note | THE generation-group setup job (DEFGDGB) SHALL define the system transaction file group 'AWS.M2.CARDDEMO.SYSTRAN' to keep at most 5 generations, erasing (SCRATCH) the oldest generation when a new one would exceed that limit. | medium | app/jcl/DEFGDGB.jcl:21-23, app/jcl/DEFGDGB.jcl:48-53 |
| UP-BR-050 | Retain five transaction backup generations | error handling | WHEN defining the daily transaction file group ends with condition code 12 (for example because the group already exists), THE generation-group setup job SHALL reset the job's highest return code to 0 and go on to the next definition. | medium | app/jcl/DEFGDGB.jcl:21-23, app/jcl/DEFGDGB.jcl:30-35 |
| UP-BR-051 | Retain five transaction backup generations | error handling | WHEN defining the transaction backup group ends with condition code 12 (for example because the group already exists), THE generation-group setup job SHALL reset the job's highest return code to 0 and go on to the next definition. | medium | app/jcl/DEFGDGB.jcl:21-29 |
| UP-BR-052 | Retain five transaction backup generations | error handling | WHEN defining the transaction report group ends with condition code 12 (for example because the group already exists), THE generation-group setup job SHALL reset the job's highest return code to 0 and go on to the next definition. | medium | app/jcl/DEFGDGB.jcl:21-23, app/jcl/DEFGDGB.jcl:36-41 |
| UP-BR-053 | Retain five transaction backup generations | error handling | WHEN defining the system transaction file group ends with condition code 12 (for example because the group already exists), THE generation-group setup job SHALL reset the job's highest return code to 0 and go on to the next definition. | medium | app/jcl/DEFGDGB.jcl:21-23, app/jcl/DEFGDGB.jcl:48-53 |
| UP-BR-054 | Retain five transaction backup generations | error handling | WHEN defining the combined transaction file group ends with condition code 12 (for example because the group already exists), THE generation-group setup job SHALL reset the job's highest return code to 0. | medium | app/jcl/DEFGDGB.jcl:21-23, app/jcl/DEFGDGB.jcl:54-59 |

### Key entities

None found in the source.

### Needs clarification

- SME-275: The transaction report history (AWS.M2.CARDDEMO.TRANREPT) is defined in two places with different limits. The REPTFILE job keeps 10 editions and does not delete old ones. The DEFGDGB setup job and the current catalog keep 5 editions and delete old ones. Which limit applies, should old editions be deleted, and is REPTFILE still used at all? (Batch operations) On UP-BR-052.
- DEF-153: Confirm this is deliberate: After each define, a condition code of 12 is reset to a job return code of 0 (SET MAXCC=0), so any define that fails with code 12 for a reason other than the group already existing is also reported as success, and the reset clears any earlier failure in the same step. (Subject-matter expert) On UP-BR-051.
- : {'code': 'SME-275', 'rules': ['Unassigned-Programs/id-86c075384c'], 'status': 'open', 'text': 'The transaction report history (AWS.M2.CARDDEMO.TRANREPT) is defined in two places with different limits. The REPTFILE job keeps 10 editions and does not delete old ones. The DEFGDGB setup job and the current catalog keep 5 editions and delete old ones. Which limit applies, should old editions be deleted, and is REPTFILE still used at all?', 'unit': 'aws:Unassigned-Programs/id-86c075384c'}

### Decision table gaps

- Generation group definition outcome: No rule says what the job does when a group definition fails with a condition code other than 12.
