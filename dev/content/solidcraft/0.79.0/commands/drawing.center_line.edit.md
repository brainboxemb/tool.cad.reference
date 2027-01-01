{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.center_line.edit",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.center_line.edit.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.center_line.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.center_line.edit.json)

Edit Center Line

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` line ` | [` DrawingCentreLineId `](#input-json-schema-type-drawingcentrelineid) | Yes |  |  |
| ` overshoot_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` end ` | [` DrawingCentreLineEnd `](#input-json-schema-type-drawingcentrelineend) \| ` null ` | No | The one end to set, as a drag on it does; with none, both. |  |


### Structure: ` end `

- ` anyOf 1 ` — [` DrawingCentreLineEnd `](#input-json-schema-type-drawingcentrelineend)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type DrawingCentreLineEnd

` string `

A centre line's end: past point a or past point b; enum: ` ["a", "b"] `


#### Input JSON Schema type DrawingCentreLineId

` string `

Centre line id, in lowercase Crockford base32; pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingCentreLineEnd": {
      "description": "A centre line's end: past point a or past point b",
      "enum": [
        "a",
        "b"
      ],
      "type": "string"
    },
    "DrawingCentreLineId": {
      "description": "Centre line id, in lowercase Crockford base32",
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
          "$ref": "#/$defs/DrawingCentreLineEnd"
        },
        {
          "type": "null"
        }
      ],
      "description": "The one end to set, as a drag on it does; with none, both."
    },
    "line": {
      "$ref": "#/$defs/DrawingCentreLineId"
    },
    "overshoot_mm": {
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "line",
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
| ` line ` | ` string ` | Yes |  |  |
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
    "line": {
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
    "line",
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
line: id; overshoot_mm: extension on paper at each end; end?: one end only, a or b, as a drag on it sets it. One undo step if changed.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "edit",
  "id": "drawing.center_line.edit",
  "label": "Edit Center Line",
  "panel": "",
  "params": "line: id; overshoot_mm: extension on paper at each end; end?: one end only, a or b, as a drag on it sets it. One undo step if changed.",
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
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
