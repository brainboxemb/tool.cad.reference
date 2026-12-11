{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "sketch.constraint.along_axis",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/sketch.constraint.along_axis.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/sketch.constraint.along_axis.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/sketch.constraint.along_axis.json)

## Input JSON Schema

Make drawn 3D lines parallel to an axis.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axis ` | [` AxisName `](#input-json-schema-type-axisname) | Yes | The axis of the sketch's 3D space (its component's, for a sketch in a component). |  |
| ` line ` | ` string \| null ` | No | A drawn 3D line's id. | default: ` null ` |
| ` lines ` | ` array \| null ` | No | Several drawn 3D lines' ids, each made parallel to the axis. | default: ` null ` |
| ` sketch ` | [` SketchRef `](#input-json-schema-type-sketchref) | No | The sketch (default: the one being edited). |  |


### Structure: ` lines `

- ` Array item ` — ` string `

### Referenced types

#### Input JSON Schema type AxisName

` string `

x, y or z, in any case. pattern: ` "^[XxYyZz]$" `


#### Input JSON Schema type SketchRef

` number \| string `

A sketch's feature id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "AxisName": {
      "description": "x, y or z, in any case.",
      "pattern": "^[XxYyZz]$",
      "type": "string"
    },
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
  "description": "Make drawn 3D lines parallel to an axis.",
  "properties": {
    "axis": {
      "$ref": "#/$defs/AxisName",
      "description": "The axis of the sketch's 3D space (its component's, for a sketch in a component)."
    },
    "line": {
      "default": null,
      "description": "A drawn 3D line's id.",
      "type": [
        "string",
        "null"
      ]
    },
    "lines": {
      "default": null,
      "description": "Several drawn 3D lines' ids, each made parallel to the axis.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "sketch": {
      "$ref": "#/$defs/SketchRef",
      "description": "The sketch (default: the one being edited)."
    }
  },
  "required": [
    "axis"
  ],
  "title": "AlongAxisParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.constraint.along\_axis\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraints ` | ` array ` of (` string `) | Yes | The constraint ids, one per line (an existing one when the line already had it). |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` constraints `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.constraint.along_axis` returns.",
  "properties": {
    "constraints": {
      "description": "The constraint ids, one per line (an existing one when the line already had it).",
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
    "constraints",
    "sketch"
  ],
  "title": "AlongAxisResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
line: a drawn 3D line's id | lines: [ids]; axis: x|y|z (the axes of the sketch's 3D space: its component's, for a sketch in a component); sketch?: id|name. Holds each line parallel to the axis; refused when that conflicts with the sketch's other 3D constraints. Returns one constraint id per line
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "c_hv",
  "id": "sketch.constraint.along_axis",
  "label": "Along Axis",
  "panel": "",
  "params": "line: a drawn 3D line's id | lines: [ids]; axis: x|y|z (the axes of the sketch's 3D space: its component's, for a sketch in a component); sketch?: id|name. Holds each line parallel to the axis; refused when that conflicts with the sketch's other 3D constraints. Returns one constraint id per line",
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
| [0.61.0](../../0.61.0/commands/sketch.constraint.along_axis.md) | unchanged | output: modified |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.constraint.along_axis.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.constraint.along_axis.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.constraint.along_axis.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/sketch.constraint.along_axis.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.constraint.along_axis.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/sketch.constraint.along_axis.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/sketch.constraint.along_axis.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/sketch.constraint.along_axis.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
