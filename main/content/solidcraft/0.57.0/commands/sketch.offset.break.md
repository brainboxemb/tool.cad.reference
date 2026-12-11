{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "sketch.offset.break",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/sketch.offset.break.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/sketch.offset.break.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/sketch.offset.break.json)

## Input JSON Schema

Break the association of an offset: its curves stay as ordinary geometry, with their points free to edit, and the dimension that drove them goes. Downstream features that used the offset's boundary keep that exact boundary. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curve ` | ` string ` | Yes | A curve the offset made, by id. |  |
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
  "description": "Break the association of an offset: its curves stay as ordinary geometry, with their points\nfree to edit, and the dimension that drove them goes. Downstream features that used the\noffset's boundary keep that exact boundary. One undo step.",
  "properties": {
    "curve": {
      "description": "A curve the offset made, by id.",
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
    "curve"
  ],
  "title": "OffsetBreakParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.offset.break\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curve ` | ` string ` | Yes | The curve that was named. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` curves ` | ` array \| null ` | No | Every curve that stopped being an offset output, when the association had several. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.offset.break` returns.",
  "properties": {
    "curve": {
      "description": "The curve that was named.",
      "type": "string"
    },
    "curves": {
      "description": "Every curve that stopped being an offset output, when the association had several.",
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
    "sketch": {
      "description": "The sketch's solve: `{solved, dof}`."
    }
  },
  "required": [
    "curve",
    "sketch"
  ],
  "title": "OffsetBreakResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
curve: derived offset curve id (retains geometry and makes its points editable)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "sketch_break",
  "id": "sketch.offset.break",
  "label": "Break Offset Association",
  "panel": "",
  "params": "curve: derived offset curve id (retains geometry and makes its points editable)",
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
| [0.61.0](../../0.61.0/commands/sketch.offset.break.md) | unchanged | output: modified |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.offset.break.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.offset.break.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.offset.break.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/sketch.offset.break.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.offset.break.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/sketch.offset.break.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/sketch.offset.break.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/sketch.offset.break.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/sketch.offset.break.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/sketch.offset.break.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
