{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.constraint.fix",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.constraint.fix.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.constraint.fix.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.constraint.fix.json)

## Input JSON Schema

Fix points and curves where they are, or release them (a curve keeps its radius too; the origin and projected geometry are left as they are; a point placed by parameter expressions is released where they come to now, as plain numbers).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` entities ` | [` SketchNames `](#input-json-schema-type-sketchnames) \| ` null ` | No | Points and curves (ids): one, or a list of up to 10000. \`entity\` or \`entities\` must name at least one. |  |
| ` entity ` | ` string \| null ` | No | One point or curve (an id). Goes first among \`entities\`. | default: ` null ` |
| ` fixed ` | ` boolean \| null ` | No | \`true\` fixes them all, \`false\` releases them all. Default: fix them, unless all are fixed already, then release them. | default: ` null ` |
| ` sketch ` | [` SketchKey `](#input-json-schema-type-sketchkey) \| ` null ` | No | The sketch (default: the one being edited). |  |


### Structure: ` entities `

- ` anyOf 1 ` — [` SketchNames `](#input-json-schema-type-sketchnames)
- ` anyOf 2 ` — ` null `

### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchKey `](#input-json-schema-type-sketchkey)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type SketchKey

` integer ` \| ` string `

A sketch's feature id (a whole number, 0 or more) or its name.

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

#### Input JSON Schema type SketchNames

` string ` \| ` array ` of (` string `)

An id, or a list of ids.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "SketchKey": {
      "anyOf": [
        {
          "minimum": 0,
          "type": "integer"
        },
        {
          "type": "string"
        }
      ],
      "description": "A sketch's feature id (a whole number, 0 or more) or its name."
    },
    "SketchNames": {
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
      "description": "An id, or a list of ids."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "entity"
      ]
    },
    {
      "required": [
        "entities"
      ]
    }
  ],
  "description": "Fix points and curves where they are, or release them (a curve keeps its radius too; the\norigin and projected geometry are left as they are; a point placed by parameter expressions\nis released where they come to now, as plain numbers).",
  "properties": {
    "entities": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchNames"
        },
        {
          "type": "null"
        }
      ],
      "description": "Points and curves (ids): one, or a list of up to 10000. `entity` or `entities` must name\nat least one."
    },
    "entity": {
      "default": null,
      "description": "One point or curve (an id). Goes first among `entities`.",
      "type": [
        "string",
        "null"
      ]
    },
    "fixed": {
      "default": null,
      "description": "`true` fixes them all, `false` releases them all. Default: fix them, unless all are\nfixed already, then release them.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchKey"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch (default: the one being edited)."
    }
  },
  "title": "FixParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.constraint.fix\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` result ` | [` FixOutcome `](#output-json-schema-type-fixoutcome) | Yes | What the call did. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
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

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type FixOutcome

` object `

What a Fix call did to the entities.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changed ` | ` integer ` | Yes | How many points and curves changed; those already as asked, the origin and projected geometry are not counted. A point placed by parameter expressions is released as plain numbers at its current place. | minimum: ` 0 `; format: ` "uint" ` |
| ` fixed ` | ` boolean ` | Yes | Whether they are fixed now (\`false\`: released). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | Why nothing changed, when every entity picked is projected (it follows its source). |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "FixOutcome": {
      "description": "What a Fix call did to the entities.",
      "properties": {
        "changed": {
          "description": "How many points and curves changed; those already as asked, the origin and projected\ngeometry are not counted. A point placed by parameter expressions is released as plain\nnumbers at its current place.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fixed": {
          "description": "Whether they are fixed now (`false`: released).",
          "type": "boolean"
        },
        "note": {
          "description": "Why nothing changed, when every entity picked is projected (it follows its source).",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "fixed",
        "changed"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.constraint.fix` returns.",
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
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "result": {
      "$ref": "#/$defs/FixOutcome",
      "description": "What the call did."
    },
    "sketch": {
      "description": "The sketch's solve: `{solved, dof}`."
    }
  },
  "required": [
    "result",
    "sketch"
  ],
  "title": "FixResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
entity: point or curve | entities: [points and curves] (3D points and drawn 3D curves too, not mixed with planar ones); fixed?: bool (default: fix them all unless all are fixed, then unfix); unfixing a point placed by parameter expressions (`sketch.inspect` shows them as its `fixed_by`) frees it where they come to now, as plain numbers; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "c_fix",
  "id": "sketch.constraint.fix",
  "label": "Fix/Unfix",
  "panel": "CONSTRAINTS",
  "params": "entity: point or curve | entities: [points and curves] (3D points and drawn 3D curves too, not mixed with planar ones); fixed?: bool (default: fix them all unless all are fixed, then unfix); unfixing a point placed by parameter expressions (`sketch.inspect` shows them as its `fixed_by`) frees it where they come to now, as plain numbers; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works",
  "ribbon": [
    {
      "group": "Constrain",
      "in_menu": true,
      "label": "Fix/Unfix",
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
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | output: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | metadata changed | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
