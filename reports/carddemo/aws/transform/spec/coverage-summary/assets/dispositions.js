// Generated from the report's disposition table.
window.DISPOSITIONS = [
 {
  "key": "traced",
  "label": "Traced",
  "tip": "Linked to a documented requirement, with citations to the exact source lines.",
  "analysis": true,
  "groupHeading": "Requirements",
  "groupsOpenQuestions": false,
  "expandLines": false,
  "switcherShare": true,
  "switcherCount": false
 },
 {
  "key": "cited_open_question",
  "label": "Cited as open question",
  "tip": "A requirement was drafted but couldn't be confirmed against its source rule, so it's listed as an open question for review. Other open questions cover unclear behavior and don't affect disposition.",
  "analysis": true,
  "groupHeading": "Open questions",
  "groupsOpenQuestions": true,
  "expandLines": false,
  "switcherShare": false,
  "switcherCount": false
 },
 {
  "key": "technical",
  "label": "Technical",
  "tip": "Boilerplate, not-applicable, unreachable, or non-code (comment / blank / declaration) logic not modeled as a business rule.",
  "analysis": true,
  "groupHeading": "",
  "groupsOpenQuestions": false,
  "expandLines": false,
  "switcherShare": false,
  "switcherCount": false
 },
 {
  "key": "unresolved",
  "label": "Unresolved",
  "tip": "A gap: expected but not resolved to any disposition.",
  "analysis": true,
  "groupHeading": "",
  "groupsOpenQuestions": false,
  "expandLines": true,
  "switcherShare": false,
  "switcherCount": true
 },
 {
  "key": "unsupported",
  "label": "Unsupported",
  "tip": "Program type or language not yet supported by AWS Transform; excluded from analysis.",
  "analysis": false,
  "groupHeading": "",
  "groupsOpenQuestions": false,
  "expandLines": false,
  "switcherShare": false,
  "switcherCount": false
 },
 {
  "key": "out_of_scope",
  "label": "Out of scope",
  "tip": "Belongs to another business function: one not selected for this run, so it was not analyzed here, or, on a program page, one whose own page traces it.",
  "analysis": false,
  "groupHeading": "",
  "groupsOpenQuestions": false,
  "expandLines": false,
  "switcherShare": false,
  "switcherCount": false
 }
];
