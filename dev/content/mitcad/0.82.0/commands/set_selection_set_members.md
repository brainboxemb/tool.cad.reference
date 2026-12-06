{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "set_selection_set_members",
  "type": "reference",
  "url": "/mitcad/0.82.0/commands/set_selection_set_members.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.82.0/commands/set_selection_set_members.json)

Selection sets

[Schema-only JSON](../../../../mitcad/0.82.0/schemas/set_selection_set_members.json)

## Native command JSON Schema

Changes a selection set's members: members replaces them all, then add adds those not in it yet and remove takes those out. Result: name, members (the count). Its reference: model\_reference \{"command": "set\_selection\_set\_members"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_selection_set_members" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The set |  |
| ` add ` | ` array ` of (` object `) | No | Members to add |  |
| ` members ` | ` array ` of (` object `) | No | All its members; left out: those it has |  |
| ` remove ` | ` array ` of (` object `) | No | Members to take out |  |


### Structure: ` add `

- ` Array item ` — ` object `: A body (body: uid or name at the marker) or a feature (feature: uid or name; sketches, construction geometry and joints are features), with occurrence: the path from the root that places it when it is not in the root; or a component placed in the design (occurrence alone)
    - ` body ` — ` string `: A body's uid (F2.b0) or name
    - ` feature ` — ` string `: A feature's uid (F5) or name
    - ` occurrence ` — ` string `: The occurrence path from the root, by uids (O1/O4) or names (Arm:1/Pin:2)

### Structure: ` members `

- ` Array item ` — ` object `: A body (body: uid or name at the marker) or a feature (feature: uid or name; sketches, construction geometry and joints are features), with occurrence: the path from the root that places it when it is not in the root; or a component placed in the design (occurrence alone)
    - ` body ` — ` string `: A body's uid (F2.b0) or name
    - ` feature ` — ` string `: A feature's uid (F5) or name
    - ` occurrence ` — ` string `: The occurrence path from the root, by uids (O1/O4) or names (Arm:1/Pin:2)

### Structure: ` remove `

- ` Array item ` — ` object `: A body (body: uid or name at the marker) or a feature (feature: uid or name; sketches, construction geometry and joints are features), with occurrence: the path from the root that places it when it is not in the root; or a component placed in the design (occurrence alone)
    - ` body ` — ` string `: A body's uid (F2.b0) or name
    - ` feature ` — ` string `: A feature's uid (F5) or name
    - ` occurrence ` — ` string `: The occurrence path from the root, by uids (O1/O4) or names (Arm:1/Pin:2)

### Upstream examples (not replay-verified)

```json
[
  {
    "add": [
      {
        "occurrence": "O1"
      }
    ],
    "cmd": "set_selection_set_members",
    "name": "Favourites"
  },
  {
    "cmd": "set_selection_set_members",
    "name": "Favourites",
    "remove": [
      {
        "body": "F2.b0"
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
  "description": "Changes a selection set's members: members replaces them all, then add adds those not in it yet and remove takes those out. Result: name, members (the count). Its reference: model_reference {\"command\": \"set_selection_set_members\"}.",
  "examples": [
    {
      "add": [
        {
          "occurrence": "O1"
        }
      ],
      "cmd": "set_selection_set_members",
      "name": "Favourites"
    },
    {
      "cmd": "set_selection_set_members",
      "name": "Favourites",
      "remove": [
        {
          "body": "F2.b0"
        }
      ]
    }
  ],
  "properties": {
    "add": {
      "description": "Members to add",
      "items": {
        "additionalProperties": false,
        "description": "A body (body: uid or name at the marker) or a feature (feature: uid or name; sketches, construction geometry and joints are features), with occurrence: the path from the root that places it when it is not in the root; or a component placed in the design (occurrence alone)",
        "properties": {
          "body": {
            "description": "A body's uid (F2.b0) or name",
            "type": "string"
          },
          "feature": {
            "description": "A feature's uid (F5) or name",
            "type": "string"
          },
          "occurrence": {
            "description": "The occurrence path from the root, by uids (O1/O4) or names (Arm:1/Pin:2)",
            "type": "string"
          }
        },
        "type": "object"
      },
      "type": "array"
    },
    "cmd": {
      "const": "set_selection_set_members"
    },
    "members": {
      "description": "All its members; left out: those it has",
      "items": {
        "additionalProperties": false,
        "description": "A body (body: uid or name at the marker) or a feature (feature: uid or name; sketches, construction geometry and joints are features), with occurrence: the path from the root that places it when it is not in the root; or a component placed in the design (occurrence alone)",
        "properties": {
          "body": {
            "description": "A body's uid (F2.b0) or name",
            "type": "string"
          },
          "feature": {
            "description": "A feature's uid (F5) or name",
            "type": "string"
          },
          "occurrence": {
            "description": "The occurrence path from the root, by uids (O1/O4) or names (Arm:1/Pin:2)",
            "type": "string"
          }
        },
        "type": "object"
      },
      "type": "array"
    },
    "name": {
      "description": "The set",
      "type": "string"
    },
    "remove": {
      "description": "Members to take out",
      "items": {
        "additionalProperties": false,
        "description": "A body (body: uid or name at the marker) or a feature (feature: uid or name; sketches, construction geometry and joints are features), with occurrence: the path from the root that places it when it is not in the root; or a component placed in the design (occurrence alone)",
        "properties": {
          "body": {
            "description": "A body's uid (F2.b0) or name",
            "type": "string"
          },
          "feature": {
            "description": "A feature's uid (F5) or name",
            "type": "string"
          },
          "occurrence": {
            "description": "The occurrence path from the root, by uids (O1/O4) or names (Arm:1/Pin:2)",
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
  "title": "set_selection_set_members",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Selection sets

| Command | Fields | Effect |
|---|---|---|
| `set_selection_set_members` | `name`, `members` (all of them; left out: those it has), `add`, `remove` | `members` replaces them, then `add` adds those not in it yet and `remove` takes those out (a member removed need not be in the design any more); undo step `Change Selection Set Favourites`; result `name`, `members` (the count) |

## Selection sets

In the application: the Browser's Selection Sets folder, Create Selection
Set in the row and view menus (app/COMMANDS.md "Selection Sets"). Code:
`core/model/src/document/selection_sets.rs` (`SelectionSet`,
`SetMember`, `Document::add_selection_set`, `set_selection_set_members`,
`rename_selection_set`, `delete_selection_set`,
`DocState::prune_selection_sets`, called after every edit;
`follow_set_members` and `follow_set_paths`, called by the moves),
`core/model-api/src/selection_sets.rs`. Tests: `core.model.assembly`
(`core/model-tests/assembly/src/selection_set_tests.rs`), `app.unit`
(`browser_selection_sets.cpp`), the UI tests
`tools/ui-selection-sets-test.sh`, `app.ui-windows-selection-sets` and
`app.ui-macos-selection-sets`.
