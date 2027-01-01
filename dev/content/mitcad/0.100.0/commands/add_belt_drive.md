{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_belt_drive",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_belt_drive.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_belt_drive.json)

Placement by picked geometry \> Belt Drive

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_belt_drive.json)

## Native command JSON Schema

Adds two pulleys in one undo step; when either is refused, neither. Result: uids, names. Its reference: model\_reference \{"command": "add\_belt\_drive"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_belt_drive" ` | Yes |  |  |
| ` first ` | ` object ` | Yes | A pulley definition as add\_feature's def takes it, without type (model\_reference \{"feature": "pulley"\}), usually with its at placement |  |
| ` second ` | ` object ` | Yes | A pulley definition as add\_feature's def takes it, without type (model\_reference \{"feature": "pulley"\}), usually with its at placement |  |
| ` component ` | ` string ` | No | The component (uid or name) it goes into; the active component when left out |  |
| ` mesh_angle ` | ` number \| string ` | No | Not for pulleys (refused): a crown gear pair's field, shared with add\_gear\_pair: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` names ` | ` array ` of (` string `) | No | The two features' names \[first, second\] | minItems: ` 2 `; maxItems: ` 2 ` |


### Structure: ` names `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "add_belt_drive",
    "first": {
      "belt_width": 6,
      "kind": "toothed",
      "operation": "new_body",
      "profile": "gt2_2mm",
      "teeth": 20
    },
    "second": {
      "belt_width": 6,
      "center": [
        60,
        0
      ],
      "kind": "toothed",
      "operation": "new_body",
      "profile": "gt2_2mm",
      "teeth": 40
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds two pulleys in one undo step; when either is refused, neither. Result: uids, names. Its reference: model_reference {\"command\": \"add_belt_drive\"}.",
  "examples": [
    {
      "cmd": "add_belt_drive",
      "first": {
        "belt_width": 6,
        "kind": "toothed",
        "operation": "new_body",
        "profile": "gt2_2mm",
        "teeth": 20
      },
      "second": {
        "belt_width": 6,
        "center": [
          60,
          0
        ],
        "kind": "toothed",
        "operation": "new_body",
        "profile": "gt2_2mm",
        "teeth": 40
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "add_belt_drive"
    },
    "component": {
      "description": "The component (uid or name) it goes into; the active component when left out",
      "type": "string"
    },
    "first": {
      "description": "A pulley definition as add_feature's def takes it, without type (model_reference {\"feature\": \"pulley\"}), usually with its at placement",
      "type": "object"
    },
    "mesh_angle": {
      "description": "Not for pulleys (refused): a crown gear pair's field, shared with add_gear_pair: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "names": {
      "description": "The two features' names [first, second]",
      "items": {
        "type": "string"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "second": {
      "description": "A pulley definition as add_feature's def takes it, without type (model_reference {\"feature\": \"pulley\"}), usually with its at placement",
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "first",
    "second"
  ],
  "title": "add_belt_drive",
  "type": "object",
  "x-mitcad-restrictions": [
    "mesh_angle is refused: a belt drive's pulleys take no mesh angle.",
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Placement by picked geometry > Belt Drive

| Command | Fields | Result |
|---|---|---|
| `add_belt_drive` | `first`, `second` (pulley definitions without `type`, each with its placement and a candidate's fields), optional `component`, `names` | `uids`, `names`: both pulleys added in one undo step (`Add Belt Drive`), computed once; when either is refused nothing of the pair is made and the undo and redo steps stay as they were |

# Holes, threads and machine elements

Each feature type, command and query of this topic has one entry here:

- commands: `link_gears` ([gear](#gear)), `add_gear_pair` ([Gear
  Pair](#gear-pair)), `add_belt_drive` ([Belt Drive](#belt-drive)),
  `add_gear_drive` and `edit_gear_drive` ([Gear Drive](#gear-drive)).
