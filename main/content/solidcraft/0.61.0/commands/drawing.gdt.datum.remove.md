{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "drawing.gdt.datum.remove",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/drawing.gdt.datum.remove.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/drawing.gdt.datum.remove.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/drawing.gdt.datum.remove.json)

Remove Datum Feature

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
| ` changed ` | ` array ` of (` string `) | Yes |  |  |
| ` id ` | ` string ` | Yes | The frame or datum feature changed or removed. |  |
| ` dry_run ` | ` boolean ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` needs_attention ` | ` array ` of (` string `) | No | Frames that now need attention because of the change: a datum letter they name is gone, or the standard refuses their grammar. |  |


### Structure: ` changed `

- ` Array item ` — ` string `

### Structure: ` needs_attention `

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
    "dry_run": {
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "description": "The frame or datum feature changed or removed.",
      "type": "string"
    },
    "needs_attention": {
      "description": "Frames that now need attention because of the change: a datum letter they name is gone, or\nthe standard refuses their grammar.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "id",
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
datum: id → removed, and needs_attention: the frames that name its letters, which stay and need attention. One undo step.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "delete",
  "id": "drawing.gdt.datum.remove",
  "label": "Remove Datum Feature",
  "panel": "",
  "params": "datum: id → removed, and needs_attention: the frames that name its letters, which stay and need attention. One undo step.",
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
| [0.57.0](../../0.57.0/commands/drawing.gdt.datum.remove.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.gdt.datum.remove.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
