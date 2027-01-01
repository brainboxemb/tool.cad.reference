{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.constrainer",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.constrainer.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.constrainer.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.constrainer.json)

## Input JSON Schema

Apply the constraint one or two sketch entities nearly have already: horizontal or vertical for one line; for two, coincident, point on curve, collinear, parallel, perpendicular, equal, concentric or tangent, whichever the geometry is closest to.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` entities ` | [` NameList `](#input-json-schema-type-namelist) \| ` null ` | Yes | One or two sketch entity ids (curves or points): one line, or two entities. |  |
| ` if_redundant ` | ` string \| null ` | No | \`refuse\` (any case) refuses the constraint when the others already determine it. Anything else keeps it, shown dimmed as redundant. Read only then. | default: ` null ` |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch (default: the one being edited). |  |


### Structure: ` entities `

- ` anyOf 1 ` — [` NameList `](#input-json-schema-type-namelist)
- ` anyOf 2 ` — ` null `

### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type NameList

` string ` \| ` array ` of (` string `)

A name, or a list of names (at most 10000).

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "NameList": {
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
      "description": "A name, or a list of names (at most 10000)."
    },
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
  "description": "Apply the constraint one or two sketch entities nearly have already: horizontal or vertical\nfor one line; for two, coincident, point on curve, collinear, parallel, perpendicular, equal,\nconcentric or tangent, whichever the geometry is closest to.",
  "properties": {
    "entities": {
      "anyOf": [
        {
          "$ref": "#/$defs/NameList"
        },
        {
          "type": "null"
        }
      ],
      "description": "One or two sketch entity ids (curves or points): one line, or two entities."
    },
    "if_redundant": {
      "default": null,
      "description": "`refuse` (any case) refuses the constraint when the others already determine it. Anything\nelse keeps it, shown dimmed as redundant. Read only then.",
      "type": [
        "string",
        "null"
      ]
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
    "entities"
  ],
  "title": "ConstrainerParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.constrainer\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraint ` | ` string ` | Yes | The new constraint's id. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` type ` | ` string ` | Yes | The kind of constraint applied, such as \`Horizontal\` or \`Tangent\`. |  |
| ` created ` | ` not specified ` | No | What the command added to its sketch, \`\{points, curves, constraints, dimensions\}\` (lists of ids): the session adds it to the reply of a sketch command, so the handler leaves it out. |  |
| ` determined_by ` | ` array \| null ` | No | The constraints that already determine it, as "id (Name)" (present only when redundant). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` redundant ` | ` boolean ` | No | \`true\` when the other constraints already determine it (present only then). |  |


### Structure: ` determined_by `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.constrainer` returns.",
  "properties": {
    "constraint": {
      "description": "The new constraint's id.",
      "type": "string"
    },
    "created": {
      "description": "What the command added to its sketch, `{points, curves, constraints, dimensions}` (lists\nof ids): the session adds it to the reply of a sketch command, so the handler leaves it out."
    },
    "determined_by": {
      "description": "The constraints that already determine it, as \"id (Name)\" (present only when redundant).",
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
      "description": "`true` when the other constraints already determine it (present only then).",
      "type": "boolean"
    },
    "sketch": {
      "description": "The sketch's solve: `{solved, dof}`."
    },
    "type": {
      "description": "The kind of constraint applied, such as `Horizontal` or `Tangent`.",
      "type": "string"
    }
  },
  "required": [
    "constraint",
    "sketch",
    "type"
  ],
  "title": "ConstrainerResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
entities: [one or two sketch entity ids]: applies the constraint the geometry nearly has (horizontal/vertical, parallel, perpendicular, collinear, coincident, concentric, equal, tangent); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "constrainer",
  "id": "sketch.constrainer",
  "label": "Sketch Constrainer",
  "panel": "CREATE",
  "params": "entities: [one or two sketch entity ids]: applies the constraint the geometry nearly has (horizontal/vertical, parallel, perpendicular, collinear, coincident, concentric, equal, tangent); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works",
  "ribbon": [
    {
      "group": "Constrain",
      "in_menu": true,
      "label": "Sketch Constrainer",
      "tab": "Sketch"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SKETCH"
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
| 0.61.0 | unchanged | unchanged |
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
