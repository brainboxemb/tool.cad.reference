{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.glyphs",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.glyphs.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.glyphs.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.glyphs.json)

## Input JSON Schema

List every constraint of a sketch with where its glyph is drawn (sketch coordinates), what it is and whether it fails or is redundant, with the sketch's freedom. Changes nothing.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch (default: the one being edited). |  |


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
  "description": "List every constraint of a sketch with where its glyph is drawn (sketch coordinates), what it\nis and whether it fails or is redundant, with the sketch's freedom. Changes nothing.",
  "properties": {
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
  "title": "GlyphsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.glyphs\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` conflicts ` | ` array ` of (` string `) | Yes | The ids of the constraints that fail. |  |
| ` dof ` | ` integer ` | Yes | The degrees of freedom left. | minimum: ` 0 `; format: ` "uint" ` |
| ` fully_constrained ` | ` boolean ` | Yes | Whether nothing is left free. |  |
| ` glyphs ` | ` array ` of ([` Glyph `](#output-json-schema-type-glyph)) | Yes | Its constraints, in order. |  |
| ` planar_dof ` | ` integer ` | Yes | The planar sketch's own degrees of freedom, its drawn 3D curves' left out (#10608) and its infinite lines' points sliding along them counted (#28843). | minimum: ` 0 `; format: ` "uint" ` |
| ` sketch ` | ` integer ` | Yes | The sketch's feature id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` conflicts `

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

### Structure: ` glyphs `

- ` Array item ` — [` Glyph `](#output-json-schema-type-glyph)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type Glyph

` object `

One constraint of \`sketch.glyphs\`, with where its glyph goes.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array \| null ` | Yes | Where to draw the glyph, \[x, y\] in sketch coordinates; \`null\` when it has no place. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` dimension ` | ` boolean ` | Yes | Whether it is a dimension. |  |
| ` driven ` | ` boolean ` | Yes | Whether it is driven (it measures; it does not constrain). |  |
| ` failing ` | ` boolean ` | Yes | Whether it is one of the constraints the solver could not satisfy. |  |
| ` id ` | ` string ` | Yes | The constraint's id. |  |
| ` name ` | ` string ` | Yes | Its kind, such as \`Horizontal\` or \`Radius\`. |  |
| ` param ` | ` string \| null ` | Yes | The parameter a driving dimension takes its value from; \`null\` for none. |  |
| ` redundant ` | ` boolean ` | Yes | Whether the others imply it (it removes no freedom) though it holds: shown dimmed. |  |
| ` value ` | ` number \| null ` | Yes | A dimension's value (mm, or radians for an angle); \`null\` for another constraint. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Glyph": {
      "description": "One constraint of `sketch.glyphs`, with where its glyph goes.",
      "properties": {
        "at": {
          "description": "Where to draw the glyph, [x, y] in sketch coordinates; `null` when it has no place.",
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
        "dimension": {
          "description": "Whether it is a dimension.",
          "type": "boolean"
        },
        "driven": {
          "description": "Whether it is driven (it measures; it does not constrain).",
          "type": "boolean"
        },
        "failing": {
          "description": "Whether it is one of the constraints the solver could not satisfy.",
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "The constraint's id.",
          "type": "string"
        },
        "name": {
          "description": "Its kind, such as `Horizontal` or `Radius`.",
          "type": "string"
        },
        "param": {
          "description": "The parameter a driving dimension takes its value from; `null` for none.",
          "type": [
            "string",
            "null"
          ]
        },
        "redundant": {
          "description": "Whether the others imply it (it removes no freedom) though it holds: shown dimmed.",
          "type": "boolean"
        },
        "value": {
          "description": "A dimension's value (mm, or radians for an angle); `null` for another constraint.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "id",
        "name",
        "dimension",
        "driven",
        "value",
        "param",
        "at",
        "failing",
        "redundant"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.glyphs` returns.",
  "properties": {
    "conflicts": {
      "description": "The ids of the constraints that fail.",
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
    "dof": {
      "description": "The degrees of freedom left.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "fully_constrained": {
      "description": "Whether nothing is left free.",
      "type": "boolean"
    },
    "glyphs": {
      "description": "Its constraints, in order.",
      "items": {
        "$ref": "#/$defs/Glyph"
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
    "planar_dof": {
      "description": "The planar sketch's own degrees of freedom, its drawn 3D curves' left out (#10608) and\nits infinite lines' points sliding along them counted (#28843).",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "sketch": {
      "description": "The sketch's feature id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "sketch",
    "glyphs",
    "dof",
    "planar_dof",
    "fully_constrained",
    "conflicts"
  ],
  "title": "GlyphsResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
Returns every constraint with where to draw its glyph (sketch coordinates); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "eye",
  "id": "sketch.glyphs",
  "label": "Constraint Glyphs",
  "panel": "",
  "params": "Returns every constraint with where to draw its glyph (sketch coordinates); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works",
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
| 0.45.0 | unchanged | output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
