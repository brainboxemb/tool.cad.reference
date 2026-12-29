{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "motion_studies",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/motion_studies.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/motion_studies.json)

Motion studies and contact sets \> Motion study and contact set commands and queries

## Native reference text

Motion studies and contact sets > Motion study and contact set commands and queries

| Query | Fields | Result |
|---|---|---|
| `motion_studies` | | an array: each study's `name`, `steps`, `keys` (`joint`, `joint_name`, `motion`, `points`; `occurrence` and `occurrence_name` of a key for a flexible occurrence) |

## Motion studies and contact sets

Assemblies' motion studies and contact sets (`core/model/src/motion.rs`
the data, `contact.rs` the contact checks, `document/motion.rs` and
`core/model-api/src/motion.rs` the commands; the schemas in
`core/mcp/src/schemas/joints.rs`). Both are definition state, not
timeline features: saved in the design file (`motion_studies`,
`contact_sets`, left out when there are none), changed by undoable
commands that recompute nothing, deleted with what they name (a study's
keys of a joint that is deleted or loses the motion; a set's occurrences
that are gone), and moved with an occurrence that moves to another
parent. Tests: `core/model-tests/joints/src/motion_tests.rs`,
`tools/cli/tests/motion_contact.json`, `tools/ui-motion-study-test.sh`,
`tools/ui-contact-test.sh`.

## Motion study keys for a flexible occurrence

- The design file keeps it as the key's `occurrence` (left out without
  one). `add_motion_study`, `edit_motion_study`, `set_study_key` and
  `remove_study_key` take it (`set_study_key` without a `value` keys
  where the joint is for the occurrence); `motion_studies` gives it with
  `occurrence_name`, `study_values` and `play_study` give the values of
  such keys under `flexible` (per occurrence uid, joint uid and motion).
