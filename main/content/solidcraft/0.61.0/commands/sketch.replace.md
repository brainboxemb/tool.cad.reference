{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "sketch.replace",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/sketch.replace.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/sketch.replace.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/sketch.replace.json)

## Input JSON Schema

Replace the contents of a sketch with a copy of another sketch's, in one undo step. The sketch keeps its plane, its place in the timeline and the features built on it. Its new curves and points get new ids, so a feature that names an old curve or point (such as an extrude side face \`\<Extrude\>:side:l6\`) must be reselected, unless \`keep\_ids\` is true.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` from ` | [` SketchRef `](#input-json-schema-type-sketchref) | Yes | The sketch whose curves, points, constraints, dimensions and texts take its place. |  |
| ` file ` | ` string \| null ` | No | A design file \`from\` is in (default: this design). | default: ` null ` |
| ` keep_ids ` | ` boolean ` | No | Give the new curves and points the ids they have in \`from\` (default: new ids, so nothing that named the old contents finds a new, unrelated curve). Use it to bring an edited copy of the same sketch back, so the features built on its curves still find them. | default: ` false ` |
| ` sketch ` | [` SketchRef `](#input-json-schema-type-sketchref) \| ` null ` | No | The sketch to replace (default: the one being edited). |  |


### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchRef `](#input-json-schema-type-sketchref)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type SketchRef

` number \| string `

A sketch's feature id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "SketchRef": {
      "description": "A sketch's feature id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Replace the contents of a sketch with a copy of another sketch's, in one undo step. The sketch\nkeeps its plane, its place in the timeline and the features built on it. Its new curves and\npoints get new ids, so a feature that names an old curve or point (such as an extrude side\nface `<Extrude>:side:l6`) must be reselected, unless `keep_ids` is true.",
  "properties": {
    "file": {
      "default": null,
      "description": "A design file `from` is in (default: this design).",
      "type": [
        "string",
        "null"
      ]
    },
    "from": {
      "$ref": "#/$defs/SketchRef",
      "description": "The sketch whose curves, points, constraints, dimensions and texts take its place."
    },
    "keep_ids": {
      "default": false,
      "description": "Give the new curves and points the ids they have in `from` (default: new ids, so nothing\nthat named the old contents finds a new, unrelated curve). Use it to bring an edited copy\nof the same sketch back, so the features built on its curves still find them.",
      "type": "boolean"
    },
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchRef"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch to replace (default: the one being edited)."
    }
  },
  "required": [
    "from"
  ],
  "title": "ReplaceParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.replace\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraints ` | ` array ` of (` string `) | Yes | Its new constraints' and dimensions' ids. |  |
| ` curves ` | ` array ` of (` string `) | Yes | The sketch's new curves' ids. |  |
| ` from ` | ` string ` | Yes | The sketch the contents came from. |  |
| ` ids ` | ` object ` | Yes | Each curve and point id of \`from\` with the id its copy has in this sketch. |  |
| ` points ` | ` array ` of (` string `) | Yes | Its new lone points' ids. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` sketch_id ` | ` integer ` | Yes | The replaced sketch's feature id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` file ` | ` string \| null ` | No | The design file it is in, when not this design. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` constraints `

- ` Array item ` — ` string `

### Structure: ` created `

- ` constraints ` — ` array ` of (` string `) (required in this object): Constraint ids, dimensions not among them.
    - ` Array item ` — ` string `
- ` curves ` — ` array ` of (` string `) (required in this object): Curve ids.
    - ` Array item ` — ` string `
- ` dimensions ` — ` array ` of (` string `) (required in this object): Dimension ids.
    - ` Array item ` — ` string `
- ` points ` — ` array ` of (` string `) (required in this object): Point ids.
    - ` Array item ` — ` string `
- ` wires ` — ` array ` of (` string `): The ids of 3D curves, when the command made any.
    - ` Array item ` — ` string `

### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` points `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.replace` returns.",
  "properties": {
    "constraints": {
      "description": "Its new constraints' and dimensions' ids.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "created": {
      "description": "What the command added to its sketch: the ids the sketch has now and did not before.",
      "properties": {
        "constraints": {
          "description": "Constraint ids, dimensions not among them.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "curves": {
          "description": "Curve ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "dimensions": {
          "description": "Dimension ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "points": {
          "description": "Point ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "wires": {
          "description": "The ids of 3D curves, when the command made any.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "points",
        "curves",
        "constraints",
        "dimensions"
      ],
      "type": "object"
    },
    "curves": {
      "description": "The sketch's new curves' ids.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "file": {
      "description": "The design file it is in, when not this design.",
      "type": [
        "string",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "from": {
      "description": "The sketch the contents came from.",
      "type": "string"
    },
    "ids": {
      "additionalProperties": {
        "type": "string"
      },
      "description": "Each curve and point id of `from` with the id its copy has in this sketch.",
      "type": "object"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "points": {
      "description": "Its new lone points' ids.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sketch": {
      "description": "The sketch's solve: `{solved, dof}`."
    },
    "sketch_id": {
      "description": "The replaced sketch's feature id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "sketch_id",
    "from",
    "curves",
    "points",
    "constraints",
    "ids",
    "sketch"
  ],
  "title": "Replaced",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sketch?: the sketch to replace (default: the active sketch); from: the sketch whose contents take its place (id or name); file?: a design file `from` is in (default: this design); keep_ids?: true gives the new curves and points `from`'s ids (default false: new ids, so a feature that names an old curve or point, such as an extrude side face `<Extrude>:side:l6`, must be reselected). The sketch keeps its plane, place in the timeline and the features built on it; its curves, points, constraints, dimensions and texts become a copy of `from`'s, at the same sketch coordinates (one undo step). `ids` maps each of `from`'s curve and point ids to the id it has now
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "sketch",
  "id": "sketch.replace",
  "label": "Replace Sketch",
  "panel": "",
  "params": "sketch?: the sketch to replace (default: the active sketch); from: the sketch whose contents take its place (id or name); file?: a design file `from` is in (default: this design); keep_ids?: true gives the new curves and points `from`'s ids (default false: new ids, so a feature that names an old curve or point, such as an extrude side face `<Extrude>:side:l6`, must be reselected). The sketch keeps its plane, place in the timeline and the features built on it; its curves, points, constraints, dimensions and texts become a copy of `from`'s, at the same sketch coordinates (one undo step). `ids` maps each of `from`'s curve and point ids to the id it has now",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.61.0 (current) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/sketch.replace.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.replace.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.replace.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.replace.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/sketch.replace.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.replace.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/sketch.replace.md) | metadata changed | input: modified, output: modified |
| [0.48.1](../../0.48.1/commands/sketch.replace.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/sketch.replace.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/sketch.replace.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/sketch.replace.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
