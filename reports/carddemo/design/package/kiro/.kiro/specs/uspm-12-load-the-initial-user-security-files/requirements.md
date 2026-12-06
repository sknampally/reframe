# Requirements: Load the initial user security files (USPM-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · User Security Profile Management · runs as scheduled job · risk high

## Introduction

Seeds CardDemo with a known set of users so that it can be used from day one: five administrators (ADMIN001–ADMIN005) and five regular users (USER0001–USER0005). Operations runs it when setting up an environment. It must leave exactly the seed users in place, and never a half-loaded set.

**User story:** As an operations administrator, I want batch jobs that build the user security files from seed users, so that the system starts with known administrators and regular users who can sign on.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C12-N-01**: The system shall be able to start with ten known users ready to sign on: administrators ADMIN001 to ADMIN005 (user type 'A') and regular users USER0001 to USER0005 (user type 'U'), each with a first and last name. (restates USPM-REQ-F-088, USPM-REQ-F-092)
- **USPM-C12-N-02**: The system shall give each seed user the initial password its load defines: 'PASSWORDA' for administrators and 'PASSWORDU' for regular users in the provisioning load, and 'PASSWORD' for every seed user in the credential load. (restates USPM-REQ-N-007, USPM-REQ-F-092)
- **USPM-C12-N-03**: Seeding shall replace the users that sign-on checks with exactly the seed set, starting from an empty set and keyed by User ID, and a failed load shall leave no partial seed data behind. (restates USPM-REQ-F-089, USPM-REQ-F-090, USPM-REQ-F-091, USPM-REQ-F-092)
- **USPM-C12-N-04**: Every other store of user data that is seeded shall receive the same seed users in seed order, numbered 1 to 10 where numbered. (restates USPM-REQ-F-093, USPM-REQ-F-094)

## Requirements

### Requirement 1: USPM-REQ-F-088 (design note)

**Business need (USPM-C12-N-01):** The system shall be able to start with ten known users ready to sign on: administrators ADMIN001 to ADMIN005 (user type 'A') and regular users USER0001 to USER0005 (user type 'U'), each with a first and last name.

**As built today:** The user security provisioning job shall create a new user security staging file (AWS.M2.CARDDEMO.USRSEC.PS) of fixed 80-byte records, loaded with ten seed users: administrators ADMIN001 to ADMIN005 and regular users USER0001 to USER0005, each with first and last name.

#### Acceptance criteria

1. The user security provisioning job shall create a new user security staging file (AWS.M2.CARDDEMO.USRSEC.PS) of fixed 80-byte records, loaded with ten seed users: administrators ADMIN001 to ADMIN005 and regular users USER0001 to USER0005, each with first and last name. (rules USPM-BR-102)
2. GIVEN job: DUSRSECJ run WHEN the user security provisioning job processes these inputs THEN The staging file holds 10 records, from 'ADMIN001MARGARET GOLD' to 'USER0005LEE TING'. (USPM-C12-AC-01; USPM-BR-102)

### Requirement 2: USPM-REQ-N-007 (business rule)

**Business need (USPM-C12-N-02):** The system shall give each seed user the initial password its load defines: 'PASSWORDA' for administrators and 'PASSWORDU' for regular users in the provisioning load, and 'PASSWORD' for every seed user in the credential load.

**As built today:** The user security provisioning job shall give every seed administrator the password 'PASSWORDA' and every seed regular user the password 'PASSWORDU', stored as plain text in the staging file.

#### Acceptance criteria

1. The user security provisioning job shall give every seed administrator the password 'PASSWORDA' and every seed regular user the password 'PASSWORDU', stored as plain text in the staging file. (rules USPM-BR-103)
2. GIVEN user ID: ADMIN003 WHEN the user security provisioning job processes these inputs THEN The password stored is 'PASSWORDA'. (USPM-C12-AC-02; USPM-BR-103)
3. GIVEN user ID: USER0002 WHEN the user security provisioning job processes these inputs THEN The password stored is 'PASSWORDU'. (USPM-C12-AC-03; USPM-BR-103)

### Requirement 3: USPM-REQ-F-089 (error handling)

**Business need (USPM-C12-N-03):** Seeding shall replace the users that sign-on checks with exactly the seed set, starting from an empty set and keyed by User ID, and a failed load shall leave no partial seed data behind.

**As built today:** When the staging-file copy step ends normally, the user security provisioning job shall catalog the new file, and when the step fails, shall delete it.

#### Acceptance criteria

1. When the staging-file copy step ends normally, the user security provisioning job shall catalog the new file, and when the step fails, shall delete it. (rules USPM-BR-104)
2. GIVEN copy step outcome: abends WHEN the user security provisioning job processes these inputs THEN AWS.M2.CARDDEMO.USRSEC.PS is deleted and is not cataloged. (USPM-C12-AC-04; USPM-BR-104)

### Requirement 4: USPM-REQ-F-090 (design note)

**Business need (USPM-C12-N-03):** Seeding shall replace the users that sign-on checks with exactly the seed set, starting from an empty set and keyed by User ID, and a failed load shall leave no partial seed data behind.

**As built today:** The user security setup job shall delete and redefine the user security master (AWS.M2.CARDDEMO.USRSEC.VSAM.KSDS) as an empty keyed file of 80-byte records keyed on the 8-character user ID.

#### Acceptance criteria

1. The user security setup job shall delete and redefine the user security master (AWS.M2.CARDDEMO.USRSEC.VSAM.KSDS) as an empty keyed file of 80-byte records keyed on the 8-character user ID. (rules USPM-BR-105)
2. GIVEN user security master: holds earlier users WHEN the user security setup job processes these inputs THEN It is deleted and recreated empty before the load. (USPM-C12-AC-05; USPM-BR-105)

### Requirement 5: USPM-REQ-F-091 (business rule)

**Business need (USPM-C12-N-03):** Seeding shall replace the users that sign-on checks with exactly the seed set, starting from an empty set and keyed by User ID, and a failed load shall leave no partial seed data behind.

**As built today:** The user security setup job shall copy every staging record into the user security master, which the sign-on screen reads to check a user's ID and password and to set their user type.

#### Acceptance criteria

1. The user security setup job shall copy every staging record into the user security master, which the sign-on screen reads to check a user's ID and password and to set their user type. (rules USPM-BR-106)
2. GIVEN user ID: ADMIN001; password entered: PASSWORD WHEN the user security setup job processes these inputs THEN After the load, ADMIN001 can sign on as an administrator. (USPM-C12-AC-06; USPM-BR-106)

### Requirement 6: USPM-REQ-F-092 (business rule)

**Business need (USPM-C12-N-01, USPM-C12-N-02, USPM-C12-N-03):** The system shall be able to start with ten known users ready to sign on: administrators ADMIN001 to ADMIN005 (user type 'A') and regular users USER0001 to USER0005 (user type 'U'), each with a first and last name. The system shall give each seed user the initial password its load defines: 'PASSWORDA' for administrators and 'PASSWORDU' for regular users in the provisioning load, and 'PASSWORD' for every seed user in the credential load. Seeding shall replace the users that sign-on checks with exactly the seed set, starting from an empty set and keyed by User ID, and a failed load shall leave no partial seed data behind.

**As built today:** The User Security Credential Load shall first delete any staging file left by an earlier run, create a new user security staging file (AWS.M2.CARDDEMO.ESDSRRDS.PS) of fixed 80-byte records holding five administrators (ADMIN001-ADMIN005, user type 'A') and five regular users (USER0001-USER0005, user type 'U'), each with first name, last name and the password 'PASSWORD', and catalog it when the copy succeeds or delete it when the step fails.

#### Acceptance criteria

1. The User Security Credential Load shall first delete any staging file left by an earlier run, create a new user security staging file (AWS.M2.CARDDEMO.ESDSRRDS.PS) of fixed 80-byte records holding five administrators (ADMIN001-ADMIN005, user type 'A') and five regular users (USER0001-USER0005, user type 'U'), each with first name, last name and the password 'PASSWORD', and catalog it when the copy succeeds or delete it when the step fails. (rules USPM-BR-107, USPM-BR-108)
2. GIVEN seed line: ADMIN001MARGARET GOLD PASSWORDA WHEN the User Security Credential Load processes these inputs THEN User ADMIN001, Margaret Gold, password 'PASSWORD', user type 'A' (administrator). (USPM-C12-AC-07; USPM-BR-107)
3. GIVEN seed line: USER0002AJITH KUMAR PASSWORDU WHEN the User Security Credential Load processes these inputs THEN User USER0002, Ajith Kumar, password 'PASSWORD', user type 'U' (regular user). (USPM-C12-AC-08; USPM-BR-107)
4. GIVEN staging file from a previous run: exists WHEN the User Security Credential Load processes these inputs THEN It is deleted and rebuilt with the 10 seed users. (USPM-C12-AC-09; USPM-BR-108)

### Requirement 7: USPM-REQ-F-093 (historical artifact)

**Business need (USPM-C12-N-04):** Every other store of user data that is seeded shall receive the same seed users in seed order, numbered 1 to 10 where numbered.

**As built today:** The User Security Credential Load shall copy all records of the user security staging file (AWS.M2.CARDDEMO.ESDSRRDS.PS) into the entry-sequenced user security file (AWS.M2.CARDDEMO.USRSEC.VSAM.ESDS), redefined empty just before, whatever the return codes of the earlier steps.

#### Acceptance criteria

1. The User Security Credential Load shall copy all records of the user security staging file (AWS.M2.CARDDEMO.ESDSRRDS.PS) into the entry-sequenced user security file (AWS.M2.CARDDEMO.USRSEC.VSAM.ESDS), redefined empty just before, whatever the return codes of the earlier steps. (rules USPM-BR-109)
2. GIVEN staging file: 10 seed users WHEN the User Security Credential Load processes these inputs THEN The entry-sequenced user security file holds the same 10 users in the same order. (USPM-C12-AC-10; USPM-BR-109)

### Requirement 8: USPM-REQ-F-094 (historical artifact)

**Business need (USPM-C12-N-04):** Every other store of user data that is seeded shall receive the same seed users in seed order, numbered 1 to 10 where numbered.

**As built today:** The User Security Data Seeding shall copy all records of the user security staging file (AWS.M2.CARDDEMO.ESDSRRDS.PS) into the relative-record user security file (AWS.M2.CARDDEMO.USRSEC.VSAM.RRDS), redefined empty just before, numbering the records 1 to 10 in file order, whatever the return codes of the earlier steps.

#### Acceptance criteria

1. The User Security Data Seeding shall copy all records of the user security staging file (AWS.M2.CARDDEMO.ESDSRRDS.PS) into the relative-record user security file (AWS.M2.CARDDEMO.USRSEC.VSAM.RRDS), redefined empty just before, numbering the records 1 to 10 in file order, whatever the return codes of the earlier steps. (rules USPM-BR-110)
2. GIVEN staging file: 10 seed users, ADMIN001 first WHEN the User Security Data Seeding processes these inputs THEN The relative-record file holds ADMIN001 as record 1 through USER0005 as record 10. (USPM-C12-AC-11; USPM-BR-110)
