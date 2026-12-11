{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "drawing.center_mark.edit",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/drawing.center_mark.edit.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/drawing.center_mark.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/drawing.center_mark.edit.json)

Edit Center Mark

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` mark ` | [` DrawingCentreMarkId `](#input-json-schema-type-drawingcentremarkid) | Yes |  |  |
| ` overshoot_mm ` | ` number ` | Yes |  | format: ` "double" ` |


### Referenced types

#### Input JSON Schema type DrawingCentreMarkId

` string `

Centre mark id, in lowercase Crockford base32; pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingCentreMarkId": {
      "description": "Centre mark id, in lowercase Crockford base32",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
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
mark: id; overshoot_mm: extension on paper at each end. One undo step if changed.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "edit",
  "id": "drawing.center_mark.edit",
  "label": "Edit Center Mark",
  "panel": "",
  "params": "mark: id; overshoot_mm: extension on paper at each end. One undo step if changed.",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/drawing.center_mark.edit.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.center_mark.edit.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.center_mark.edit.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.center_mark.edit.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.center_mark.edit.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.center_mark.edit.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
