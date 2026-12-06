# Feature specification: Load the initial user security files

**Feature:** USPM-C12 · User Security Profile Management · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (USPM-C12)

As an operations administrator, I want batch jobs that build the user security files from seed users, so that the system starts with known administrators and regular users who can sign on.

Seeds CardDemo with a known set of users so that it can be used from day one: five administrators (ADMIN001–ADMIN005) and five regular users (USER0001–USER0005). Operations runs it when setting up an environment. It must leave exactly the seed users in place, and never a half-loaded set.

**Acceptance scenarios:**

1. **Given** job: DUSRSECJ run, **when** the user security provisioning job processes these inputs, **then** The staging file holds 10 records, from 'ADMIN001MARGARET GOLD' to 'USER0005LEE TING'. (USPM-C12-AC-01)
2. **Given** user ID: ADMIN003, **when** the user security provisioning job processes these inputs, **then** The password stored is 'PASSWORDA'. (USPM-C12-AC-02)
3. **Given** user ID: USER0002, **when** the user security provisioning job processes these inputs, **then** The password stored is 'PASSWORDU'. (USPM-C12-AC-03)
4. **Given** copy step outcome: abends, **when** the user security provisioning job processes these inputs, **then** AWS.M2.CARDDEMO.USRSEC.PS is deleted and is not cataloged. (USPM-C12-AC-04)
5. **Given** user security master: holds earlier users, **when** the user security setup job processes these inputs, **then** It is deleted and recreated empty before the load. (USPM-C12-AC-05)
6. **Given** user ID: ADMIN001; password entered: PASSWORD, **when** the user security setup job processes these inputs, **then** After the load, ADMIN001 can sign on as an administrator. (USPM-C12-AC-06)
7. **Given** seed line: ADMIN001MARGARET GOLD PASSWORDA, **when** the User Security Credential Load processes these inputs, **then** User ADMIN001, Margaret Gold, password 'PASSWORD', user type 'A' (administrator). (USPM-C12-AC-07)
8. **Given** seed line: USER0002AJITH KUMAR PASSWORDU, **when** the User Security Credential Load processes these inputs, **then** User USER0002, Ajith Kumar, password 'PASSWORD', user type 'U' (regular user). (USPM-C12-AC-08)
9. **Given** staging file from a previous run: exists, **when** the User Security Credential Load processes these inputs, **then** It is deleted and rebuilt with the 10 seed users. (USPM-C12-AC-09)
10. **Given** staging file: 10 seed users, **when** the User Security Credential Load processes these inputs, **then** The entry-sequenced user security file holds the same 10 users in the same order. (USPM-C12-AC-10)
11. **Given** staging file: 10 seed users, ADMIN001 first, **when** the User Security Data Seeding processes these inputs, **then** The relative-record file holds ADMIN001 as record 1 through USER0005 as record 10. (USPM-C12-AC-11)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C12-N-01**: The system shall be able to start with ten known users ready to sign on: administrators ADMIN001 to ADMIN005 (user type 'A') and regular users USER0001 to USER0005 (user type 'U'), each with a first and last name. (restates USPM-REQ-F-088, USPM-REQ-F-092)
- **USPM-C12-N-02**: The system shall give each seed user the initial password its load defines: 'PASSWORDA' for administrators and 'PASSWORDU' for regular users in the provisioning load, and 'PASSWORD' for every seed user in the credential load. (restates USPM-REQ-N-007, USPM-REQ-F-092)
- **USPM-C12-N-03**: Seeding shall replace the users that sign-on checks with exactly the seed set, starting from an empty set and keyed by User ID, and a failed load shall leave no partial seed data behind. (restates USPM-REQ-F-089, USPM-REQ-F-090, USPM-REQ-F-091, USPM-REQ-F-092)
- **USPM-C12-N-04**: Every other store of user data that is seeded shall receive the same seed users in seed order, numbered 1 to 10 where numbered. (restates USPM-REQ-F-093, USPM-REQ-F-094)

## Requirements

### Functional requirements

- **USPM-REQ-F-088** (design note): The system shall be able to start with ten known users ready to sign on: administrators ADMIN001 to ADMIN005 (user type 'A') and regular users USER0001 to USER0005 (user type 'U'), each with a first and last name. *As built today:* The user security provisioning job shall create a new user security staging file (AWS.M2.CARDDEMO.USRSEC.PS) of fixed 80-byte records, loaded with ten seed users: administrators ADMIN001 to ADMIN005 and regular users USER0001 to USER0005, each with first and last name. Rules: USPM-BR-102.
- **USPM-REQ-N-007** (business rule): The system shall give each seed user the initial password its load defines: 'PASSWORDA' for administrators and 'PASSWORDU' for regular users in the provisioning load, and 'PASSWORD' for every seed user in the credential load. *As built today:* The user security provisioning job shall give every seed administrator the password 'PASSWORDA' and every seed regular user the password 'PASSWORDU', stored as plain text in the staging file. Rules: USPM-BR-103.
- **USPM-REQ-F-089** (error handling): Seeding shall replace the users that sign-on checks with exactly the seed set, starting from an empty set and keyed by User ID, and a failed load shall leave no partial seed data behind. *As built today:* When the staging-file copy step ends normally, the user security provisioning job shall catalog the new file, and when the step fails, shall delete it. Rules: USPM-BR-104.
- **USPM-REQ-F-090** (design note): Seeding shall replace the users that sign-on checks with exactly the seed set, starting from an empty set and keyed by User ID, and a failed load shall leave no partial seed data behind. *As built today:* The user security setup job shall delete and redefine the user security master (AWS.M2.CARDDEMO.USRSEC.VSAM.KSDS) as an empty keyed file of 80-byte records keyed on the 8-character user ID. Rules: USPM-BR-105.
- **USPM-REQ-F-091** (business rule): Seeding shall replace the users that sign-on checks with exactly the seed set, starting from an empty set and keyed by User ID, and a failed load shall leave no partial seed data behind. *As built today:* The user security setup job shall copy every staging record into the user security master, which the sign-on screen reads to check a user's ID and password and to set their user type. Rules: USPM-BR-106.
- **USPM-REQ-F-092** (business rule): The system shall be able to start with ten known users ready to sign on: administrators ADMIN001 to ADMIN005 (user type 'A') and regular users USER0001 to USER0005 (user type 'U'), each with a first and last name. The system shall give each seed user the initial password its load defines: 'PASSWORDA' for administrators and 'PASSWORDU' for regular users in the provisioning load, and 'PASSWORD' for every seed user in the credential load. Seeding shall replace the users that sign-on checks with exactly the seed set, starting from an empty set and keyed by User ID, and a failed load shall leave no partial seed data behind. *As built today:* The User Security Credential Load shall first delete any staging file left by an earlier run, create a new user security staging file (AWS.M2.CARDDEMO.ESDSRRDS.PS) of fixed 80-byte records holding five administrators (ADMIN001-ADMIN005, user type 'A') and five regular users (USER0001-USER0005, user type 'U'), each with first name, last name and the password 'PASSWORD', and catalog it when the copy succeeds or delete it when the step fails. Rules: USPM-BR-107, USPM-BR-108.
- **USPM-REQ-F-093** (historical artifact): Every other store of user data that is seeded shall receive the same seed users in seed order, numbered 1 to 10 where numbered. *As built today:* The User Security Credential Load shall copy all records of the user security staging file (AWS.M2.CARDDEMO.ESDSRRDS.PS) into the entry-sequenced user security file (AWS.M2.CARDDEMO.USRSEC.VSAM.ESDS), redefined empty just before, whatever the return codes of the earlier steps. Rules: USPM-BR-109.
- **USPM-REQ-F-094** (historical artifact): Every other store of user data that is seeded shall receive the same seed users in seed order, numbered 1 to 10 where numbered. *As built today:* The User Security Data Seeding shall copy all records of the user security staging file (AWS.M2.CARDDEMO.ESDSRRDS.PS) into the relative-record user security file (AWS.M2.CARDDEMO.USRSEC.VSAM.RRDS), redefined empty just before, numbering the records 1 to 10 in file order, whatever the return codes of the earlier steps. Rules: USPM-BR-110.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| USPM-BR-102 | Create user security staging file from seed data | design note | THE user security provisioning job SHALL create a new user security staging file (AWS.M2.CARDDEMO.USRSEC.PS) of fixed 80-byte records, loaded with ten seed users: administrators ADMIN001 to ADMIN005 and regular users USER0001 to USER0005, each with first and last name. | medium | app/jcl/DUSRSECJ.jcl:32-52, app/jcl/DUSRSECJ.jcl:1-2 |
| USPM-BR-103 | Create user security staging file from seed data | business rule | THE user security provisioning job SHALL give every seed administrator the password 'PASSWORDA' and every seed regular user the password 'PASSWORDU', stored as plain text in the staging file. | medium | app/jcl/DUSRSECJ.jcl:32-52, app/jcl/DUSRSECJ.jcl:1-2 |
| USPM-BR-104 | Create user security staging file from seed data | error handling | WHEN the staging-file copy step ends normally, THE user security provisioning job SHALL catalog the new file, and WHEN the step fails, SHALL delete it. | medium | app/jcl/DUSRSECJ.jcl:32-52, app/jcl/DUSRSECJ.jcl:1-2 |
| USPM-BR-105 | Load user security master from staging file | design note | THE user security setup job SHALL delete and redefine the user security master (AWS.M2.CARDDEMO.USRSEC.VSAM.KSDS) as an empty keyed file of 80-byte records keyed on the 8-character user ID. | medium | app/jcl/DUSRSECJ.jcl:58-73, app/jcl/DUSRSECJ.jcl:80-87, app/csd/CARDDEMO.CSD:88-89, app/cbl/COSGN00C.cbl:212-227 |
| USPM-BR-106 | Load user security master from staging file | business rule | THE user security setup job SHALL copy every staging record into the user security master, which the sign-on screen reads to check a user's ID and password and to set their user type. | medium | app/jcl/DUSRSECJ.jcl:58-73, app/jcl/DUSRSECJ.jcl:80-87, app/csd/CARDDEMO.CSD:88-89, app/cbl/COSGN00C.cbl:212-227 |
| USPM-BR-107 | Create user security staging file from seed data | business rule | THE User Security Credential Load SHALL create a new user security staging file (AWS.M2.CARDDEMO.ESDSRRDS.PS) of fixed 80-byte records. It holds five administrators (ADMIN001-ADMIN005, user type 'A') and five regular users (USER0001-USER0005, user type 'U'), each with first name, last name and the password 'PASSWORD'. | medium | app/jcl/ESDSRRDS.jcl:24-27, app/jcl/ESDSRRDS.jcl:33-53, app/cpy/CSUSR01Y.cpy:17-23 |
| USPM-BR-108 | Create user security staging file from seed data | design note | THE User Security Credential Load SHALL first delete any staging file left by an earlier run. It SHALL catalog the new staging file when the copy succeeds and delete it when the step fails. | medium | app/jcl/ESDSRRDS.jcl:24-27, app/jcl/ESDSRRDS.jcl:33-53, app/cpy/CSUSR01Y.cpy:17-23 |
| USPM-BR-109 | Load user security file from staging | historical artifact | THE User Security Credential Load SHALL copy all records of the user security staging file (AWS.M2.CARDDEMO.ESDSRRDS.PS) into the entry-sequenced user security file (AWS.M2.CARDDEMO.USRSEC.VSAM.ESDS), which the job redefines empty just before. The copy runs whatever the return codes of the earlier steps. | medium | app/jcl/ESDSRRDS.jcl:59-73, app/jcl/ESDSRRDS.jcl:79-86 |
| USPM-BR-110 | Load user security file from staging | historical artifact | THE User Security Data Seeding SHALL copy all records of the user security staging file (AWS.M2.CARDDEMO.ESDSRRDS.PS) into the relative-record user security file (AWS.M2.CARDDEMO.USRSEC.VSAM.RRDS), which the job redefines empty just before. The records are numbered 1 to 10 in file order, and the copy runs whatever the return codes of the earlier steps. | medium | app/jcl/ESDSRRDS.jcl:93-107, app/jcl/ESDSRRDS.jcl:113-120 |

### Key entities

None found in the source.

### Needs clarification

- SME-243: Should the user security load be stopped if creating the user security staging file fails? (Batch operations team) On USPM-BR-104, USPM-BR-106.
- SME-244: While the user security store is being loaded, must the new load block sign-on reads and other updates? (Batch operations team) On USPM-BR-104, USPM-BR-106.
- SME-245: When the user security store already holds records with the same user IDs, should the load replace them, reject them, or fail? (Batch operations team) On USPM-BR-104, USPM-BR-106.
- SME-246: The seed user accounts share default passwords stored as plain values (PASSWORDA for all administrators, PASSWORDU for all regular users). Should these seed accounts and passwords be carried into the new system as they are, or be limited to non-production environments? (Security team) On USPM-BR-109, USPM-BR-104, USPM-BR-106, USPM-BR-110, USPM-BR-108.
- SME-247: The ESDSRRDS job's step descriptions disagree about the target file. Should it load the entry-sequenced user security file, the relative-record user security file, or both? (Application data owner) On USPM-BR-109, USPM-BR-110, USPM-BR-108.
- DEF-106: Confirm this is deliberate: The seed users get well-known default passwords stored in clear text, and nothing in the job forces them to be changed. (Subject-matter expert) On USPM-BR-104.
- DEF-109: Confirm this is deliberate: All ten seed users, including the administrators, get the same clear-text password 'PASSWORD', written directly in the job. (Subject-matter expert) On USPM-BR-108.

### Decision table gaps

None.
