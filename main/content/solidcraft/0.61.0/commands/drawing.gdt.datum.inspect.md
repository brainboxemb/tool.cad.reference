{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "drawing.gdt.datum.inspect",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/drawing.gdt.datum.inspect.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/drawing.gdt.datum.inspect.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/drawing.gdt.datum.inspect.json)

Inspect Datum Feature

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` datum ` | [` DrawingDatumFeatureId `](#input-json-schema-type-drawingdatumfeatureid) | Yes |  |  |


### Referenced types

#### Input JSON Schema type DrawingDatumFeatureId

` string `

datum feature id, in lowercase Crockford base32; pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingDatumFeatureId": {
      "description": "datum feature id, in lowercase Crockford base32",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "datum": {
      "$ref": "#/$defs/DrawingDatumFeatureId"
    }
  },
  "required": [
    "datum"
  ],
  "title": "DatumParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` datum ` | ` string ` | Yes |  |  |
| ` letters ` | ` string ` | Yes |  |  |
| ` record ` | ` any ` | Yes |  |  |
| ` status ` | ` string ` | Yes |  |  |
| ` view ` | ` string ` | Yes |  |  |
| ` attention ` | ` array ` of (` string `) | No |  |  |
| ` dry_run ` | ` boolean ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` frames ` | ` array ` of (` string `) | No | The frames that name its letters. |  |


### Structure: ` attention `

- ` Array item ` — ` string `

### Structure: ` frames `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "attention": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "datum": {
      "type": "string"
    },
    "dry_run": {
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "frames": {
      "description": "The frames that name its letters.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "letters": {
      "type": "string"
    },
    "record": true,
    "status": {
      "type": "string"
    },
    "view": {
      "type": "string"
    }
  },
  "required": [
    "datum",
    "view",
    "record",
    "letters",
    "status"
  ],
  "title": "DatumResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
datum: id → the saved record, its reference's status, the frames that name its letters.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "inspect",
  "id": "drawing.gdt.datum.inspect",
  "label": "Inspect Datum Feature",
  "panel": "",
  "params": "datum: id → the saved record, its reference's status, the frames that name its letters.",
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
| [0.57.0](../../0.57.0/commands/drawing.gdt.datum.inspect.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.gdt.datum.inspect.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
