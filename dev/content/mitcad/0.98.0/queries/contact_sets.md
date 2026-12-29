{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "contact_sets",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/contact_sets.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/contact_sets.json)

Motion studies and contact sets \> Motion study and contact set commands and queries

## Native reference text

Motion studies and contact sets > Motion study and contact set commands and queries

| Query | Fields | Result |
|---|---|---|
| `contact_sets` | | an array: each set's `name`, `occurrences` (`path`, `name`), `suppressed` |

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
