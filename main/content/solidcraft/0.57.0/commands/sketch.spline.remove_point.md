{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "sketch.spline.remove_point",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/sketch.spline.remove_point.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/sketch.spline.remove_point.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/sketch.spline.remove_point.json)

## Input JSON Schema

Take one point out of a spline: it runs through (or over) its other points only, and the point goes with the constraints on it unless another curve uses it. Takes fit point, control point and closed splines; refused for a closed spline's closing point, for an end joined to other geometry or held by a constraint, when fewer than 2 points would be left (3 on a closed spline), and for a projected, offset or patterned spline.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curve ` | ` string ` | Yes | The spline's curve id. |  |
| ` point ` | ` string ` | Yes | One of the spline's points: a point id, or the curve's \`start\` or \`end\` (\`s1.end\`). |  |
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
  "description": "Take one point out of a spline: it runs through (or over) its other points only, and the point\ngoes with the constraints on it unless another curve uses it. Takes fit point, control point\nand closed splines; refused for a closed spline's closing point, for an end joined to other\ngeometry or held by a constraint, when fewer than 2 points would be left (3 on a closed\nspline), and for a projected, offset or patterned spline.",
  "properties": {
    "curve": {
      "description": "The spline's curve id.",
      "type": "string"
    },
    "point": {
      "description": "One of the spline's points: a point id, or the curve's `start` or `end` (`s1.end`).",
      "type": "string"
    },
    "sketch": {
      "$ref": "#/$defs/SketchRef",
      "description": "The sketch (default: the one being edited)."
    }
  },
  "required": [
    "curve",
    "point"
  ],
  "title": "SplineRemovePointParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.spline.remove\_point\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curve ` | ` string ` | Yes | The spline's curve id (unchanged). |  |
| ` deleted ` | ` boolean ` | Yes | Whether the point went too; \`false\` when another curve still uses it. |  |
| ` point ` | ` string ` | Yes | The id the point had. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.spline.remove_point` returns.",
  "properties": {
    "curve": {
      "description": "The spline's curve id (unchanged).",
      "type": "string"
    },
    "deleted": {
      "description": "Whether the point went too; `false` when another curve still uses it.",
      "type": "boolean"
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
    "point": {
      "description": "The id the point had.",
      "type": "string"
    },
    "sketch": {
      "description": "The sketch's solve: `{solved, dof}`."
    }
  },
  "required": [
    "curve",
    "point",
    "deleted",
    "sketch"
  ],
  "title": "SplineRemovePointResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
curve: spline id, point: one of its points (a point id, or the curve's start or end such as s1.end): the spline runs through (or over) its other points only, and the point goes with the constraints on it unless another curve uses it. Fit point, control point and closed splines. Refused for a closed spline's closing point, for an end joined to other geometry or held by a constraint, when fewer than 2 points would be left (3 on a closed spline), and for a projected, offset or patterned spline. Returns curve, point: the point's id, deleted: whether the point went too
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "spline",
  "id": "sketch.spline.remove_point",
  "label": "Remove Spline Point",
  "panel": "",
  "params": "curve: spline id, point: one of its points (a point id, or the curve's start or end such as s1.end): the spline runs through (or over) its other points only, and the point goes with the constraints on it unless another curve uses it. Fit point, control point and closed splines. Refused for a closed spline's closing point, for an end joined to other geometry or held by a constraint, when fewer than 2 points would be left (3 on a closed spline), and for a projected, offset or patterned spline. Returns curve, point: the point's id, deleted: whether the point went too",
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
| [0.61.0](../../0.61.0/commands/sketch.spline.remove_point.md) | unchanged | output: modified |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.spline.remove_point.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.spline.remove_point.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.spline.remove_point.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/sketch.spline.remove_point.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.spline.remove_point.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/sketch.spline.remove_point.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/sketch.spline.remove_point.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/sketch.spline.remove_point.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/sketch.spline.remove_point.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/sketch.spline.remove_point.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
