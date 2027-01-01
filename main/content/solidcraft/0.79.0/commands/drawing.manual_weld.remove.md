{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.manual_weld.remove",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.manual_weld.remove.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.manual_weld.remove.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.manual_weld.remove.json)

Remove Manual Weld Symbol

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` weld ` | [` DrawingManualWeldAnnotationId `](#input-json-schema-type-drawingmanualweldannotationid) | Yes |  |  |


### Referenced types

#### Input JSON Schema type DrawingManualWeldAnnotationId

` string `

weld annotation id, in lowercase Crockford base32; pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingManualWeldAnnotationId": {
      "description": "weld annotation id, in lowercase Crockford base32",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "weld": {
      "$ref": "#/$defs/DrawingManualWeldAnnotationId"
    }
  },
  "required": [
    "weld"
  ],
  "title": "ManualWeldParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changed ` | ` array ` of (` string `) | Yes |  |  |
| ` id ` | ` string ` | Yes | The weld annotation changed or removed. |  |
| ` attention ` | ` array ` of (` string `) | No | Why it needs attention (for example \`system\_b\` saved under an \`asme\_y14\_5\` profile). |  |
| ` dry_run ` | ` boolean ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` attention `

- ` Array item ` — ` string `

### Structure: ` changed `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "attention": {
      "description": "Why it needs attention (for example `system_b` saved under an `asme_y14_5` profile).",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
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
      "description": "The weld annotation changed or removed.",
      "type": "string"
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
weld: id → removed. One undo step.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "delete",
  "id": "drawing.manual_weld.remove",
  "label": "Remove Manual Weld Symbol",
  "panel": "",
  "params": "weld: id → removed. One undo step.",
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
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
