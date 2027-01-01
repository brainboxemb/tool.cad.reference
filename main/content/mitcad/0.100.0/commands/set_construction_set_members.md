{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_construction_set_members",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_construction_set_members.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_construction_set_members.json)

Construction sets

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_construction_set_members.json)

## Native command JSON Schema

Adds items to a construction set (each leaves the set it was in) and takes others out of it; the items stay in the design. Result: name, members (the count). Its reference: model\_reference \{"command": "set\_construction\_set\_members"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_construction_set_members" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The set |  |
| ` add ` | ` array ` of (` object `) | No | Items to add |  |
| ` remove ` | ` array ` of (` object `) | No | Items to take out |  |


### Structure: ` add `

- ` Array item ` — ` object `: A sketch (planar or 3D) or construction geometry of the set's component (feature: uid or name), or a body of it at the marker (body: uid or name)
    - ` body ` — ` string `: A body's uid (F7.b0) or name
    - ` feature ` — ` string `: A feature's uid (F5) or name

### Structure: ` remove `

- ` Array item ` — ` object `: A sketch (planar or 3D) or construction geometry of the set's component (feature: uid or name), or a body of it at the marker (body: uid or name)
    - ` body ` — ` string `: A body's uid (F7.b0) or name
    - ` feature ` — ` string `: A feature's uid (F5) or name

### Upstream examples (not replay-verified)

```json
[
  {
    "add": [
      {
        "feature": "F3"
      }
    ],
    "cmd": "set_construction_set_members",
    "name": "Guides"
  },
  {
    "cmd": "set_construction_set_members",
    "name": "Guides",
    "remove": [
      {
        "body": "F7.b0"
      }
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds items to a construction set (each leaves the set it was in) and takes others out of it; the items stay in the design. Result: name, members (the count). Its reference: model_reference {\"command\": \"set_construction_set_members\"}.",
  "examples": [
    {
      "add": [
        {
          "feature": "F3"
        }
      ],
      "cmd": "set_construction_set_members",
      "name": "Guides"
    },
    {
      "cmd": "set_construction_set_members",
      "name": "Guides",
      "remove": [
        {
          "body": "F7.b0"
        }
      ]
    }
  ],
  "properties": {
    "add": {
      "description": "Items to add",
      "items": {
        "additionalProperties": false,
        "description": "A sketch (planar or 3D) or construction geometry of the set's component (feature: uid or name), or a body of it at the marker (body: uid or name)",
        "properties": {
          "body": {
            "description": "A body's uid (F7.b0) or name",
            "type": "string"
          },
          "feature": {
            "description": "A feature's uid (F5) or name",
            "type": "string"
          }
        },
        "type": "object"
      },
      "type": "array"
    },
    "cmd": {
      "const": "set_construction_set_members"
    },
    "name": {
      "description": "The set",
      "type": "string"
    },
    "remove": {
      "description": "Items to take out",
      "items": {
        "additionalProperties": false,
        "description": "A sketch (planar or 3D) or construction geometry of the set's component (feature: uid or name), or a body of it at the marker (body: uid or name)",
        "properties": {
          "body": {
            "description": "A body's uid (F7.b0) or name",
            "type": "string"
          },
          "feature": {
            "description": "A feature's uid (F5) or name",
            "type": "string"
          }
        },
        "type": "object"
      },
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "set_construction_set_members",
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
| `set_construction_set_members` | `name`, `add`, `remove` | `add` puts items into the set (each out of the set it was in), `remove` takes items out (a member removed need not be in the design any more); refused: a feature that is not a sketch or construction geometry (`Extrude1 is not a sketch or construction geometry`), an item of another component (`Sketch3 is not in Rail`); undo step `Change Construction Set Guides`; result `name`, `members` (the count) |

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
