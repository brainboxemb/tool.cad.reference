{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.manual_weld.inspect",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.manual_weld.inspect.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.manual_weld.inspect.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.manual_weld.inspect.json)

Inspect Manual Weld Symbol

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
| ` drawn_to ` | ` string ` | Yes | The convention the sheet draws it in now, from the drawing's drafting profile: \`iso2553\_2019\_a\`, \`iso2553\_2019\_b\` or \`aws\_a2\_4\_2020\`. |  |
| ` record ` | ` any ` | Yes |  |  |
| ` status ` | ` string ` | Yes | Its reference's status: ok, lost, ambiguous, suppressed or failed. |  |
| ` view ` | ` string ` | Yes |  |  |
| ` weld ` | ` string ` | Yes |  |  |
| ` attention ` | ` array ` of (` string `) | No | Why it needs attention, each in a sentence: its reference or a refused symbol. |  |
| ` dry_run ` | ` boolean ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` text ` | ` string \| null ` | No | Semantic summary of the weld symbol, when valid. |  |


### Structure: ` attention `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "attention": {
      "description": "Why it needs attention, each in a sentence: its reference or a refused symbol.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "drawn_to": {
      "description": "The convention the sheet draws it in now, from the drawing's drafting profile:\n`iso2553_2019_a`, `iso2553_2019_b` or `aws_a2_4_2020`.",
      "type": "string"
    },
    "dry_run": {
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "record": true,
    "status": {
      "description": "Its reference's status: ok, lost, ambiguous, suppressed or failed.",
      "type": "string"
    },
    "text": {
      "description": "Semantic summary of the weld symbol, when valid.",
      "type": [
        "string",
        "null"
      ]
    },
    "view": {
      "type": "string"
    },
    "weld": {
      "type": "string"
    }
  },
  "required": [
    "weld",
    "view",
    "record",
    "drawn_to",
    "status"
  ],
  "title": "ManualWeldResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
weld: id → {weld, view, record, drawn_to: the convention the drawing's profile draws it in now, text?, status, attention, dry_run}. Read-only.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "inspect",
  "id": "drawing.manual_weld.inspect",
  "label": "Inspect Manual Weld Symbol",
  "panel": "",
  "params": "weld: id → {weld, view, record, drawn_to: the convention the drawing's profile draws it in now, text?, status, attention, dry_run}. Read-only.",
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
