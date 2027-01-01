{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.center_circle.edit",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.center_circle.edit.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.center_circle.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.center_circle.edit.json)

Edit Center Circle

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` circle ` | [` DrawingCentreCircleId `](#input-json-schema-type-drawingcentrecircleid) | Yes |  |  |
| ` from_centre ` | ` boolean \| null ` | No | Whether the radial lines start at the circle's centre. Left out: as it is. | default: ` null ` |
| ` overshoot_mm ` | ` number \| null ` | No | Left out: as it is. | default: ` null `; format: ` "double" ` |


### Referenced types

#### Input JSON Schema type DrawingCentreCircleId

` string `

Centre circle id, in lowercase Crockford base32; pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingCentreCircleId": {
      "description": "Centre circle id, in lowercase Crockford base32",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "circle": {
      "$ref": "#/$defs/DrawingCentreCircleId"
    },
    "from_centre": {
      "default": null,
      "description": "Whether the radial lines start at the circle's centre. Left out: as it is.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "overshoot_mm": {
      "default": null,
      "description": "Left out: as it is.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "circle"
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
| ` circle ` | ` string ` | Yes |  |  |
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
    "circle": {
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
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
    "circle",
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
circle: id; overshoot_mm: how far each radial line runs past its hole on paper; from_centre: whether each radial line starts at the circle's centre. Give one or both; what is left out stays. One undo step if changed.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "edit",
  "id": "drawing.center_circle.edit",
  "label": "Edit Center Circle",
  "panel": "",
  "params": "circle: id; overshoot_mm: how far each radial line runs past its hole on paper; from_centre: whether each radial line starts at the circle's centre. Give one or both; what is left out stays. One undo step if changed.",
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
| 0.79.0 (current) | metadata changed | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
