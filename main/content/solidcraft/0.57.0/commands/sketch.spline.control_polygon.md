{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "sketch.spline.control_polygon",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/sketch.spline.control_polygon.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/sketch.spline.control_polygon.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/sketch.spline.control_polygon.json)

## Input JSON Schema

Expose an editable control point spline’s polygon as construction segments.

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
  "description": "Expose an editable control point spline’s polygon as construction segments.",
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
  "title": "SplineControlPolygonParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What the creation commands return: what they made and the sketch's solve.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraints ` | ` array ` of (` string `) | Yes | The ids of the constraints made. |  |
| ` curves ` | ` array ` of (` string `) | Yes | The ids of the curves made. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` created ` | ` not specified ` | No | What it added: \`\{points, curves, constraints, dimensions\}\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` constraints `

- ` Array item ` — ` string `

### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What the creation commands return: what they made and the sketch's solve.",
  "properties": {
    "constraints": {
      "description": "The ids of the constraints made.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "created": {
      "description": "What it added: `{points, curves, constraints, dimensions}`."
    },
    "curves": {
      "description": "The ids of the curves made.",
      "items": {
        "type": "string"
      },
      "type": "array"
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
    "curves",
    "constraints",
    "sketch"
  ],
  "title": "DrawResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
curve: an editable control point spline id. Add finite construction segments between its own control points for sketch constraints and dimensions. Returns the segment ids in order.
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "spline_cv",
  "id": "sketch.spline.control_polygon",
  "label": "Add Control Polygon",
  "panel": "",
  "params": "curve: an editable control point spline id. Add finite construction segments between its own control points for sketch constraints and dimensions. Returns the segment ids in order.",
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
| [0.61.0](../../0.61.0/commands/sketch.spline.control_polygon.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.spline.control_polygon.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.spline.control_polygon.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.spline.control_polygon.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/sketch.spline.control_polygon.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.spline.control_polygon.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
