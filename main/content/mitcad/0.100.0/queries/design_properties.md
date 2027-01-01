{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "design_properties",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/design_properties.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/design_properties.json)

Properties \> Design properties

## Native reference text

Properties > Design properties

| Query | Fields | Result |
|---|---|---|
| `design_properties` | | `set` (`Summary`), `summary`: `title`, `subject`, `author`, `keywords`, `comments` (empty where not set), `component_name`: `name` (the root component's; empty while it has the default name), `formula` (the one it follows, null for a name typed), `file_name` (the design's file without its extension, null while it has none), `statistics`: `created`, `last_saved`, `last_saved_by`, `last_saved_with` (null where not known), `open_seconds`, `active_seconds` (the totals up to the last save; 0 where the file has none); `session_counted`: `open_seconds`, `active_seconds` (what of the session open now those totals hold) |

### Properties > Linked designs' properties

Code: `core/model/src/document/linked_properties.rs`
(`design_properties`, `follow_source_properties`,
`take_linked_properties`), the link paths in `components.rs`,
`link_updates.rs` and `edit_in_place.rs`,
`core/model-base/src/properties.rs` (`Source::Linked`). Tests:
`core/model-tests/links/src/linked_properties_4504_tests.rs`, the unit
tests of `linked_properties.rs`, and `tools/ui-property-sets-test.sh`.
