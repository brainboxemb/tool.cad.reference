{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "delete_construction_set",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/delete_construction_set.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/delete_construction_set.json)

Construction sets

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/delete_construction_set.json)

## Native command JSON Schema

Deletes a construction set; its items stay and go back to their usual Browser folders. Its reference: model\_reference \{"command": "delete\_construction\_set"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_construction_set" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The set |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_construction_set",
    "name": "Guides"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes a construction set; its items stay and go back to their usual Browser folders. Its reference: model_reference {\"command\": \"delete_construction_set\"}.",
  "examples": [
    {
      "cmd": "delete_construction_set",
      "name": "Guides"
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_construction_set"
    },
    "name": {
      "description": "The set",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "delete_construction_set",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Construction sets

| Command | Fields | Effect |
|---|---|---|
| `delete_construction_set` | `name` | the set alone, never its items, which go back to their usual Browser folders; undo step `Dissolve Construction Set Guides` |

## Construction sets

In the application: the sets' rows before each component's Bodies folder
in the Browser, New Construction Set on a component's row and in the
Surface tab's Construct group with Deactivate Construction Set
(app/COMMANDS.md "Construction Sets"). Code:
`core/model/src/document/construction_sets.rs` (`ConstructionSet`,
`ConstructionMember`, `construction_kind`, `Document::add_construction_set`,
`activate_construction_set`, `deactivate_construction_set`,
`set_construction_set_members`, `rename_construction_set`,
`delete_construction_set`; `DocState::prune_construction_sets` and
`DocState::gather_into_active_set`, called after every edit),
`core/model-api/src/construction_sets.rs`, `core/model/src/file/v2.rs`
(`construction_sets`). Tests: `core.model.assembly`
(`core/model-tests/assembly/src/construction_set_tests.rs`): a 3D guide
sketch, a construction plane, a sketch and its surface body join the
active set (not the surface feature, not a solid body), each still
editable and recomputed; another set or none takes the new items while
the earlier keep theirs, and another component made active leaves the
set inactive; undo and redo of an item with its membership; the design
file read back, a design without sets writing none; members added and
taken out, the set renamed and deleted, the items staying, without a
recompute. `app.unit` (`browser_construction_sets.cpp`): the Browser's
rows.
