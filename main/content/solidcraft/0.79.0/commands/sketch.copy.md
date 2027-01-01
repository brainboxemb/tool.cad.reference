{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.copy",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.copy.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.copy.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.copy.json)

## Input JSON Schema

Copy sketch curves and points, with the constraints and dimensions among them, to the sketch clipboard. The design is unchanged.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` entities ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Curve or point ids (default: the selected sketch geometry). |  |
| ` sketch ` | [` SketchRef `](#input-json-schema-type-sketchref) \| ` null ` | No | The sketch they are in (default: the one being edited). |  |


### Structure: ` entities `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchRef `](#input-json-schema-type-sketchref)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type SketchRef

` number \| string `

A sketch's feature id (a number) or its name.


#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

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
    },
    "StringList": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "A name, or a list of names."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Copy sketch curves and points, with the constraints and dimensions among them, to the sketch\nclipboard. The design is unchanged.",
  "properties": {
    "entities": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Curve or point ids (default: the selected sketch geometry)."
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
      "description": "The sketch they are in (default: the one being edited)."
    }
  },
  "title": "CopyParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.copy\` and \`sketch.cut\` return: what is on the clipboard.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` center ` | ` array ` of (` number `) | Yes | The centre of what was copied, in sketch coordinates: where \`at\` puts it. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` constraints ` | ` integer ` | Yes | How many constraints and dimensions among them (plus external \`Equal\` constraints to curves in the same sketch) came along. | minimum: ` 0 `; format: ` "uint" ` |
| ` curves ` | ` integer ` | Yes | How many curves, those of copied text included. | minimum: ` 0 `; format: ` "uint" ` |
| ` points ` | ` integer ` | Yes | How many points that belong to no copied curve. | minimum: ` 0 `; format: ` "uint" ` |
| ` texts ` | ` integer ` | Yes | How many texts. | minimum: ` 0 `; format: ` "uint" ` |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` center `

- ` Array item ` — ` number `: format: ` "double" `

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

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.copy` and `sketch.cut` return: what is on the clipboard.",
  "properties": {
    "center": {
      "description": "The centre of what was copied, in sketch coordinates: where `at` puts it.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "constraints": {
      "description": "How many constraints and dimensions among them (plus external `Equal` constraints to\ncurves in the same sketch) came along.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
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
      "description": "How many curves, those of copied text included.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "points": {
      "description": "How many points that belong to no copied curve.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "texts": {
      "description": "How many texts.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "curves",
    "points",
    "texts",
    "constraints",
    "center"
  ],
  "title": "Copied",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
entities?: [curve or point ids] (default: the selected sketch geometry); the constraints and dimensions among them (and `Equal` constraints to other curves in the same sketch) come along; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "copy",
  "id": "sketch.copy",
  "label": "Copy Sketch Entities",
  "panel": "",
  "params": "entities?: [curve or point ids] (default: the selected sketch geometry); the constraints and dimensions among them (and `Equal` constraints to other curves in the same sketch) come along; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works",
  "ribbon": [
    {
      "group": "Modify",
      "in_menu": true,
      "label": "Copy Sketch Entities",
      "tab": "Sketch"
    }
  ],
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | metadata changed | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
