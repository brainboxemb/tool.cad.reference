{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "motion_studies",
  "type": "reference",
  "url": "/mitcad/0.79.0/queries/motion_studies.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.79.0/queries/motion_studies.json)

Motion studies and contact sets

## Native reference text

Motion studies and contact sets

| Query | Fields | Result |
|---|---|---|
| `motion_studies` | | each study's `name`, `steps`, `keys` (`joint`, `joint_name`, `motion`, `points`) |

## Motion studies and contact sets

Assemblies' motion studies and contact sets (mitcad#454; `core/model/src/motion.rs`
the data, `contact.rs` the contact checks, `document/motion.rs` and
`api/motion.rs` the commands). Both are definition state, not timeline
features: saved in the design file (`motion_studies`, `contact_sets`, left
out when there are none), changed by undoable commands that recompute
nothing, deleted with what they name (a study's keys of a joint that is
deleted or no longer has the motion; a set's occurrences that are gone),
and moved with an occurrence that moves to another parent. Tests:
`core/model-tests/joints/src/motion_tests.rs`, `tools/cli/tests/motion_contact.json`,
`tools/ui-motion-study-test.sh`, `tools/ui-contact-test.sh`.
