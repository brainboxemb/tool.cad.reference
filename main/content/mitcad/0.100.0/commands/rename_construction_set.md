{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "rename_construction_set",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/rename_construction_set.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/rename_construction_set.json)

Construction sets

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/rename_construction_set.json)

## Native command JSON Schema

Renames a construction set; a name another set has is refused. Result: name. Its reference: model\_reference \{"command": "rename\_construction\_set"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "rename_construction_set" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The set |  |
| ` new_name ` | ` string ` | Yes | Its new name |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "rename_construction_set",
    "name": "ConstructionSet1",
    "new_name": "Guides"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renames a construction set; a name another set has is refused. Result: name. Its reference: model_reference {\"command\": \"rename_construction_set\"}.",
  "examples": [
    {
      "cmd": "rename_construction_set",
      "name": "ConstructionSet1",
      "new_name": "Guides"
    }
  ],
  "properties": {
    "cmd": {
      "const": "rename_construction_set"
    },
    "name": {
      "description": "The set",
      "type": "string"
    },
    "new_name": {
      "description": "Its new name",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name",
    "new_name"
  ],
  "title": "rename_construction_set",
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
| `rename_construction_set` | `name`, `new_name` | undo step `Rename Construction Set ConstructionSet1`; refused: an empty name, a name another set has |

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
