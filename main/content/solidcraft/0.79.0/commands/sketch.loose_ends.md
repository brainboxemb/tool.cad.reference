{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.loose_ends",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.loose_ends.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.loose_ends.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.loose_ends.json)

## Input JSON Schema

The ends of a sketch's profile curves (not construction, projected or text curves) that can make a profile fail.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No |  |  |


### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "SketchTarget": {
      "anyOf": [
        {
          "minimum": 0,
          "type": "integer"
        },
        {
          "type": "string"
        }
      ],
      "description": "The sketch: its feature id or its name (default: the one being edited)."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "The ends of a sketch's profile curves (not construction, projected or text curves) that can\nmake a profile fail.",
  "properties": {
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchTarget"
        },
        {
          "type": "null"
        }
      ]
    }
  },
  "title": "LooseEndsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.loose\_ends\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` open ` | ` array ` of ([` OpenEnd `](#output-json-schema-type-openend)) | Yes | Ends that touch no other profile curve: no profile runs through them. |  |
| ` untied ` | ` array ` of ([` UntiedEnd `](#output-json-schema-type-untiedend)) | Yes | Ends that touch another curve only by position: the profile closes now, but nothing keeps it closed when a dimension changes. |  |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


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

### Structure: ` open `

- ` Array item ` — [` OpenEnd `](#output-json-schema-type-openend)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` untied `

- ` Array item ` — [` UntiedEnd `](#output-json-schema-type-untiedend)

### Referenced types

#### Output JSON Schema type OpenEnd

` object `

An end that touches nothing.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array \| null ` | Yes | Where it is, in sketch coordinates. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` curve ` | ` string \| null ` | Yes | The profile curve it ends. |  |
| ` point ` | ` string \| null ` | Yes | The end's point id. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Touches

` object ` \| ` object `

What an untied end touches.

- ` oneOf 1 ` — ` object `: Another curve's end, by point id.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` point ` — ` string \| null ` (required in this object)
- ` oneOf 2 ` — ` object `: A curve, by id.
    - ` curve ` — ` string \| null ` (required in this object)
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.

#### Output JSON Schema type UntiedEnd

` object `

An end that touches another curve only by position.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array \| null ` | Yes | Where it is, in sketch coordinates. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` curve ` | ` string \| null ` | Yes | The curve it ends. |  |
| ` point ` | ` string \| null ` | Yes | The end's point id. |  |
| ` touches ` | [` Touches `](#output-json-schema-type-touches) | Yes | What it touches: another curve's end, or a curve. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "OpenEnd": {
      "description": "An end that touches nothing.",
      "properties": {
        "at": {
          "description": "Where it is, in sketch coordinates.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": [
            "array",
            "null"
          ]
        },
        "curve": {
          "description": "The profile curve it ends.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "point": {
          "description": "The end's point id.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "point",
        "curve",
        "at"
      ],
      "type": "object"
    },
    "Touches": {
      "description": "What an untied end touches.",
      "oneOf": [
        {
          "additionalProperties": false,
          "description": "Another curve's end, by point id.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "point": {
              "type": [
                "string",
                "null"
              ]
            }
          },
          "required": [
            "point"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A curve, by id.",
          "properties": {
            "curve": {
              "type": [
                "string",
                "null"
              ]
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            }
          },
          "required": [
            "curve"
          ],
          "type": "object"
        }
      ]
    },
    "UntiedEnd": {
      "description": "An end that touches another curve only by position.",
      "properties": {
        "at": {
          "description": "Where it is, in sketch coordinates.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": [
            "array",
            "null"
          ]
        },
        "curve": {
          "description": "The curve it ends.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "point": {
          "description": "The end's point id.",
          "type": [
            "string",
            "null"
          ]
        },
        "touches": {
          "$ref": "#/$defs/Touches",
          "description": "What it touches: another curve's end, or a curve."
        }
      },
      "required": [
        "point",
        "curve",
        "at",
        "touches"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.loose_ends` returns.",
  "properties": {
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
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "open": {
      "description": "Ends that touch no other profile curve: no profile runs through them.",
      "items": {
        "$ref": "#/$defs/OpenEnd"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "untied": {
      "description": "Ends that touch another curve only by position: the profile closes now, but nothing keeps\nit closed when a dimension changes.",
      "items": {
        "$ref": "#/$defs/UntiedEnd"
      },
      "type": "array"
    }
  },
  "required": [
    "open",
    "untied"
  ],
  "title": "LooseEnds",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
Returns the ends of profile curves (not construction, projected or text) that can make a profile fail. open: [{point, curve, at}] ends that touch no other profile curve (no profile runs through them); untied: [{point, curve, at, touches: {point}|{curve}}] ends that touch another curve only by position (the profile closes now, but nothing keeps it closed when a dimension changes); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "c_coincident",
  "id": "sketch.loose_ends",
  "label": "Loose Ends",
  "panel": "",
  "params": "Returns the ends of profile curves (not construction, projected or text) that can make a profile fail. open: [{point, curve, at}] ends that touch no other profile curve (no profile runs through them); untied: [{point, curve, at, touches: {point}|{curve}}] ends that touch another curve only by position (the profile closes now, but nothing keeps it closed when a dimension changes); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works",
  "ribbon": [],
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
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
