{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.center_mark.edit",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.center_mark.edit.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.center_mark.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.center_mark.edit.json)

Edit Center Mark

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` mark ` | [` DrawingCentreMarkId `](#input-json-schema-type-drawingcentremarkid) | Yes |  |  |
| ` overshoot_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` end ` | [` DrawingCentreMarkArm `](#input-json-schema-type-drawingcentremarkarm) \| ` null ` | No | The one arm to set, as a drag on its end does; with none, every arm. |  |


### Structure: ` end `

- ` anyOf 1 ` — [` DrawingCentreMarkArm `](#input-json-schema-type-drawingcentremarkarm)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type DrawingCentreMarkArm

` string `

A centre mark's arm, out from its centre along its own axes (the sheet's, or its edge's); enum: ` ["+x", "+y", "-x", "-y"] `


#### Input JSON Schema type DrawingCentreMarkId

` string `

Centre mark id, in lowercase Crockford base32; pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingCentreMarkArm": {
      "description": "A centre mark's arm, out from its centre along its own axes (the sheet's, or its edge's)",
      "enum": [
        "+x",
        "+y",
        "-x",
        "-y"
      ],
      "type": "string"
    },
    "DrawingCentreMarkId": {
      "description": "Centre mark id, in lowercase Crockford base32",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "end": {
      "anyOf": [
        {
          "$ref": "#/$defs/DrawingCentreMarkArm"
        },
        {
          "type": "null"
        }
      ],
      "description": "The one arm to set, as a drag on its end does; with none, every arm."
    },
    "mark": {
      "$ref": "#/$defs/DrawingCentreMarkId"
    },
    "overshoot_mm": {
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "mark",
    "overshoot_mm"
  ],
  "title": "EditParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changed ` | ` array ` of (` string `) | Yes |  |  |
| ` mark ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` changed `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "changed": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "mark": {
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "mark",
    "changed"
  ],
  "title": "ChangeResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
mark: id; overshoot_mm: extension on paper at each end; end?: one arm only, +x, +y, -x or -y along the mark's own axes (the sheet's, or its edge's when it lies along one), as a drag on its end sets it. One undo step if changed.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "edit",
  "id": "drawing.center_mark.edit",
  "label": "Edit Center Mark",
  "panel": "",
  "params": "mark: id; overshoot_mm: extension on paper at each end; end?: one arm only, +x, +y, -x or -y along the mark's own axes (the sheet's, or its edge's when it lies along one), as a drag on its end sets it. One undo step if changed.",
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
| 0.75.0 | metadata changed | input: modified |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
