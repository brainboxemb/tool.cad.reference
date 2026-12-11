{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "sketch.spline.reverse",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/sketch.spline.reverse.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/sketch.spline.reverse.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/sketch.spline.reverse.json)

## Input JSON Schema

Reverse a spline's direction: its last point becomes its first, and the curve runs the other way along the same path. Its points, and the constraints on them and on the curve, stay. Takes fit point, control point and closed splines; refused for a projected spline and for one an offset uses or makes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curve ` | ` string ` | Yes | The spline's curve id. |  |
| ` sketch ` | [` SketchRef `](#input-json-schema-type-sketchref) | No | The sketch (default: the one being edited). |  |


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
  "description": "Reverse a spline's direction: its last point becomes its first, and the curve runs the other\nway along the same path. Its points, and the constraints on them and on the curve, stay. Takes\nfit point, control point and closed splines; refused for a projected spline and for one an\noffset uses or makes.",
  "properties": {
    "curve": {
      "description": "The spline's curve id.",
      "type": "string"
    },
    "sketch": {
      "$ref": "#/$defs/SketchRef",
      "description": "The sketch (default: the one being edited)."
    }
  },
  "required": [
    "curve"
  ],
  "title": "SplineReverseParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.spline.reverse\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curve ` | ` string ` | Yes | The spline's curve id (unchanged). |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.spline.reverse` returns.",
  "properties": {
    "curve": {
      "description": "The spline's curve id (unchanged).",
      "type": "string"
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
  "title": "SplineReverseResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
curve: spline id (fit point, control point or closed): its last point becomes its first and the curve runs the other way along the same path; its points and the constraints on them stay. Refused for a projected spline and for one an offset uses or makes. Returns curve
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "spline",
  "id": "sketch.spline.reverse",
  "label": "Reverse Spline Direction",
  "panel": "",
  "params": "curve: spline id (fit point, control point or closed): its last point becomes its first and the curve runs the other way along the same path; its points and the constraints on them stay. Refused for a projected spline and for one an offset uses or makes. Returns curve",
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
| [0.61.0](../../0.61.0/commands/sketch.spline.reverse.md) | unchanged | output: modified |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.spline.reverse.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.spline.reverse.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.spline.reverse.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/sketch.spline.reverse.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.spline.reverse.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/sketch.spline.reverse.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/sketch.spline.reverse.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/sketch.spline.reverse.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/sketch.spline.reverse.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/sketch.spline.reverse.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
