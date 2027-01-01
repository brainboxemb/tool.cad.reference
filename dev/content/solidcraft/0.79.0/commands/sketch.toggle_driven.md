{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.toggle_driven",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.toggle_driven.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.toggle_driven.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.toggle_driven.json)

## Input JSON Schema

Make a dimension driven (it measures; with \`name\`, exposes its value as a read-only parameter) or driving again (it gets a parameter holding its current value).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraint ` | [` DimensionId `](#input-json-schema-type-dimensionid) \| ` null ` | Yes | The dimension's constraint id. |  |
| ` driven ` | ` boolean \| null ` | No | \`true\` for driven, \`false\` for driving. Default: the other one from now. | default: ` null ` |
| ` name ` | ` string \| null ` | No | Optional read-only parameter name for a driven dimension (#14426). | default: ` null ` |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch (default: the one being edited). |  |


### Structure: ` constraint `

- ` anyOf 1 ` — [` DimensionId `](#input-json-schema-type-dimensionid)
- ` anyOf 2 ` — ` null `

### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type DimensionId

` string `

A dimension's constraint id in the sketch.


#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "DimensionId": {
      "description": "A dimension's constraint id in the sketch.",
      "type": "string"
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
  "description": "Make a dimension driven (it measures; with `name`, exposes its value as a read-only parameter)\nor driving again (it gets a parameter holding its current value).",
  "properties": {
    "constraint": {
      "anyOf": [
        {
          "$ref": "#/$defs/DimensionId"
        },
        {
          "type": "null"
        }
      ],
      "description": "The dimension's constraint id."
    },
    "driven": {
      "default": null,
      "description": "`true` for driven, `false` for driving. Default: the other one from now.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "name": {
      "default": null,
      "description": "Optional read-only parameter name for a driven dimension (#14426).",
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
    "constraint"
  ],
  "title": "ToggleDrivenParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.toggle\_driven\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraint ` | ` string ` | Yes | The dimension's constraint id (unchanged). |  |
| ` driven ` | ` boolean ` | Yes | Whether it is driven now. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` created ` | ` not specified ` | No | What the command added to its sketch, \`\{points, curves, constraints, dimensions\}\` (lists of ids): the session adds it to the reply of a sketch command, so the handler leaves it out. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param ` | ` string \| null ` | No | The read-only parameter name when a driven dimension was named (#14426). |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.toggle_driven` returns.",
  "properties": {
    "constraint": {
      "description": "The dimension's constraint id (unchanged).",
      "type": "string"
    },
    "created": {
      "description": "What the command added to its sketch, `{points, curves, constraints, dimensions}` (lists\nof ids): the session adds it to the reply of a sketch command, so the handler leaves it out."
    },
    "driven": {
      "description": "Whether it is driven now.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param": {
      "description": "The read-only parameter name when a driven dimension was named (#14426).",
      "type": [
        "string",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sketch": {
      "description": "The sketch's solve: `{solved, dof}`."
    }
  },
  "required": [
    "constraint",
    "driven",
    "sketch"
  ],
  "title": "ToggleDrivenResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
constraint: dimension id, driven?: bool (default toggles), name?: a read-only parameter that holds the value while the dimension is driven; a driving dimension gets a parameter with its current value, named as its read-only parameter was when it had one; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. A blank `name` is ignored. Any other `name` is refused in a sheet sketch, and ignored when the dimension is driving after the call. Otherwise `name` is refused when it is not a valid parameter name or another parameter has it. When a dimension that stays driven already has a read-only parameter, `name` renames that parameter. Making a dimension driving (driven: false, or a toggle of a driven one) works only in the sketch being edited, because its check reads that sketch → constraint, driven, param? (the read-only parameter's name, when the call gives `name` and the dimension is driven after it), sketch
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "dimension",
  "id": "sketch.toggle_driven",
  "label": "Toggle Driven Dimension",
  "panel": "",
  "params": "constraint: dimension id, driven?: bool (default toggles), name?: a read-only parameter that holds the value while the dimension is driven; a driving dimension gets a parameter with its current value, named as its read-only parameter was when it had one; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. A blank `name` is ignored. Any other `name` is refused in a sheet sketch, and ignored when the dimension is driving after the call. Otherwise `name` is refused when it is not a valid parameter name or another parameter has it. When a dimension that stays driven already has a read-only parameter, `name` renames that parameter. Making a dimension driving (driven: false, or a toggle of a driven one) works only in the sketch being edited, because its check reads that sketch → constraint, driven, param? (the read-only parameter's name, when the call gives `name` and the dimension is driven after it), sketch",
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
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | input: modified, output: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
