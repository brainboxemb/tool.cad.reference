{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.constraint.pierce",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.constraint.pierce.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.constraint.pierce.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.constraint.pierce.json)

## Input JSON Schema

Hold a point of the sketch being edited where a curve of an earlier sketch crosses this sketch's plane (a Pierce constraint). The point follows the curve when that sketch changes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curve ` | ` object ` | Yes | The pierced curve: \`\{sketch, curve\}\`, an earlier sketch (its id or name) and the id of one of its curves. |  |
| ` point ` | ` string ` | Yes | The point of this sketch (its id, or \`\<curve\>.start\` / \`.end\` / \`.center\`). |  |
| ` if_redundant ` | ` string \| null ` | No | \`refuse\` (any case) refuses the constraint when the others already determine it. Anything else keeps it, shown dimmed as redundant. Read only then. | default: ` null ` |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch (default: the one being edited). |  |


### Structure: ` curve `

- ` curve ` — ` string ` (required in this object)
- ` sketch ` — ` integer ` \| ` string ` (required in this object)
    - ` anyOf 1 ` — ` integer `: minimum: ` 0 `
    - ` anyOf 2 ` — ` string `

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
  "description": "Hold a point of the sketch being edited where a curve of an earlier sketch crosses this\nsketch's plane (a Pierce constraint). The point follows the curve when that sketch changes.",
  "properties": {
    "curve": {
      "additionalProperties": false,
      "description": "The pierced curve: `{sketch, curve}`, an earlier sketch (its id or name) and the id of one\nof its curves.",
      "properties": {
        "curve": {
          "type": "string"
        },
        "sketch": {
          "anyOf": [
            {
              "minimum": 0,
              "type": "integer"
            },
            {
              "type": "string"
            }
          ]
        }
      },
      "required": [
        "sketch",
        "curve"
      ],
      "type": "object"
    },
    "if_redundant": {
      "default": null,
      "description": "`refuse` (any case) refuses the constraint when the others already determine it. Anything\nelse keeps it, shown dimmed as redundant. Read only then.",
      "type": [
        "string",
        "null"
      ]
    },
    "point": {
      "description": "The point of this sketch (its id, or `<curve>.start` / `.end` / `.center`).",
      "type": "string"
    },
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchTarget"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch (default: the one being edited)."
    }
  },
  "required": [
    "point",
    "curve"
  ],
  "title": "PierceParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.constraint.parallel\`, \`perpendicular\`, \`collinear\`, \`concentric\` and \`midpoint\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraint ` | ` string ` | Yes | The new constraint's id. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` determined_by ` | ` array \| null ` | No | With \`redundant\`: the constraints that determine it, as "id (Name)". |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` redundant ` | ` boolean \| null ` | No | \`true\` when other constraints already determined it: it is kept, shown as redundant (not when \`if\_redundant\` is \`refuse\`, which refuses the call instead). Absent otherwise. |  |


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

### Structure: ` determined_by `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.constraint.parallel`, `perpendicular`, `collinear`,\n`concentric` and `midpoint` return.",
  "properties": {
    "constraint": {
      "description": "The new constraint's id.",
      "type": "string"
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
    "determined_by": {
      "description": "With `redundant`: the constraints that determine it, as \"id (Name)\".",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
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
    "redundant": {
      "description": "`true` when other constraints already determined it: it is kept, shown as redundant (not\nwhen `if_redundant` is `refuse`, which refuses the call instead). Absent otherwise.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "sketch": {
      "description": "The sketch's solve: `{solved, dof}`."
    }
  },
  "required": [
    "constraint",
    "sketch"
  ],
  "title": "ConstraintResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
point: a point of this sketch; curve: {sketch, curve}, a curve of an earlier sketch (its id or name, and the curve's id) that crosses this sketch's plane: the point is held where it crosses (the first crossing along the curve) and follows the curve when that sketch changes; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "c_pierce",
  "id": "sketch.constraint.pierce",
  "label": "Pierce",
  "panel": "",
  "params": "point: a point of this sketch; curve: {sketch, curve}, a curve of an earlier sketch (its id or name, and the curve's id) that crosses this sketch's plane: the point is held where it crosses (the first crossing along the curve) and follows the curve when that sketch changes; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works",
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
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
