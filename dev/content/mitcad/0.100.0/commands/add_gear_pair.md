{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_gear_pair",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_gear_pair.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_gear_pair.json)

Placement by picked geometry \> Gear Pair

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_gear_pair.json)

## Native command JSON Schema

Adds two gears in one undo step, the second meshing with the first; when either is refused, neither. Result: uids, names. Its reference: model\_reference \{"command": "add\_gear\_pair"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_gear_pair" ` | Yes |  |  |
| ` first ` | ` object ` | Yes | A gear definition as add\_feature's def takes it, without type (model\_reference \{"feature": "gear"\}), usually with its at placement |  |
| ` second ` | ` object ` | Yes | A gear definition as add\_feature's def takes it, without type (model\_reference \{"feature": "gear"\}), usually with its at placement |  |
| ` component ` | ` string ` | No | The component (uid or name) it goes into; the active component when left out |  |
| ` mesh_angle ` | ` number \| string ` | No | A crown gear pair's (the first a crown gear): the direction of its pinion along the crown's radius, the gear\_pair candidate's mesh\_angle: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` names ` | ` array ` of (` string `) | No | The two features' names \[first, second\] | minItems: ` 2 `; maxItems: ` 2 ` |


### Structure: ` names `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "add_gear_pair",
    "first": {
      "face_width": 8,
      "kind": "spur",
      "module": 1,
      "operation": "new_body",
      "teeth": 20
    },
    "names": [
      "Pinion",
      "Wheel"
    ],
    "second": {
      "face_width": 8,
      "kind": "spur",
      "module": 1,
      "operation": "new_body",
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
  "description": "Adds two gears in one undo step, the second meshing with the first; when either is refused, neither. Result: uids, names. Its reference: model_reference {\"command\": \"add_gear_pair\"}.",
  "examples": [
    {
      "cmd": "add_gear_pair",
      "first": {
        "face_width": 8,
        "kind": "spur",
        "module": 1,
        "operation": "new_body",
        "teeth": 20
      },
      "names": [
        "Pinion",
        "Wheel"
      ],
      "second": {
        "face_width": 8,
        "kind": "spur",
        "module": 1,
        "operation": "new_body",
        "teeth": 40
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "add_gear_pair"
    },
    "component": {
      "description": "The component (uid or name) it goes into; the active component when left out",
      "type": "string"
    },
    "first": {
      "description": "A gear definition as add_feature's def takes it, without type (model_reference {\"feature\": \"gear\"}), usually with its at placement",
      "type": "object"
    },
    "mesh_angle": {
      "description": "A crown gear pair's (the first a crown gear): the direction of its pinion along the crown's radius, the gear_pair candidate's mesh_angle: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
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
      "description": "A gear definition as add_feature's def takes it, without type (model_reference {\"feature\": \"gear\"}), usually with its at placement",
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "first",
    "second"
  ],
  "title": "add_gear_pair",
  "type": "object",
  "x-mitcad-restrictions": [
    "The second gear must not have a mesh_with of its own: it gets the first's.",
    "mesh_angle only when the first is a crown gear; its pinion then has no at of its own.",
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Placement by picked geometry > Gear Pair

| Command | Fields | Result |
|---|---|---|
| `add_gear_pair` | `first`, `second` (gear definitions as `add_feature`'s `def` takes them, without `type`, usually each with its `at` and a candidate's fields; the first may sit on a shaft of another component's occurrence by its `seat` with the `link`), optional `component`, `names` (`[first, second]`), `mesh_angle` (a crown gear's pinion, without `at`, placed by the mesh in that direction from the crown, `mesh_with.angle`; refused when the first is not a crown gear) | `uids`, `names`: both gears added in one undo step (`Add Gear Pair`), computed once, or, when either is refused, neither, the undo and redo steps staying as they were; the second gets `mesh_with: {"gear": <the first>}`, which turns it to engage (it must not have a `mesh_with` of its own, and since a gear on a `seat` is not placed by a mesh too, it is placed by `at` on geometry of its own component) |

# Holes, threads and machine elements

Each feature type, command and query of this topic has one entry here:

- commands: `link_gears` ([gear](#gear)), `add_gear_pair` ([Gear
  Pair](#gear-pair)), `add_belt_drive` ([Belt Drive](#belt-drive)),
  `add_gear_drive` and `edit_gear_drive` ([Gear Drive](#gear-drive)).
