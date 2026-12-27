{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.74.0",
  "title": "drawing.gdt.frame.inspect",
  "type": "reference",
  "url": "/solidcraft/0.74.0/commands/drawing.gdt.frame.inspect.html"
}

[Registry JSON](../../../../solidcraft/0.74.0/commands/drawing.gdt.frame.inspect.json) · [Exact engine.describe JSON](../../../../solidcraft/0.74.0/describe/drawing.gdt.frame.inspect.json)

Inspect Feature Control Frame

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` frame ` | [` DrawingFeatureFrameId `](#input-json-schema-type-drawingfeatureframeid) | Yes |  |  |


### Referenced types

#### Input JSON Schema type DrawingFeatureFrameId

` string `

feature control frame id, in lowercase Crockford base32; pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingFeatureFrameId": {
      "description": "feature control frame id, in lowercase Crockford base32",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "frame": {
      "$ref": "#/$defs/DrawingFeatureFrameId"
    }
  },
  "required": [
    "frame"
  ],
  "title": "FrameParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` frame ` | ` string ` | Yes |  |  |
| ` record ` | ` any ` | Yes |  |  |
| ` standard ` | ` string ` | Yes |  |  |
| ` status ` | ` string ` | Yes | Its reference's status: ok, lost, ambiguous, suppressed or failed; unmeasurable for an axis whose hole or boss is no longer whole. |  |
| ` view ` | ` string ` | Yes |  |  |
| ` attention ` | ` array ` of (` string `) | No | Why it needs attention, each in a sentence: its reference, a datum letter no datum feature has, or a grammar its standard or pick refuses. |  |
| ` dry_run ` | ` boolean ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` text ` | ` string \| null ` | No | \`⌖ \| ⌀0.1Ⓜ \| A \| B\`, when its grammar stands. |  |


### Structure: ` attention `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "attention": {
      "description": "Why it needs attention, each in a sentence: its reference, a datum letter no datum feature\nhas, or a grammar its standard or pick refuses.",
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
    "frame": {
      "type": "string"
    },
    "record": true,
    "standard": {
      "type": "string"
    },
    "status": {
      "description": "Its reference's status: ok, lost, ambiguous, suppressed or failed; unmeasurable for an\naxis whose hole or boss is no longer whole.",
      "type": "string"
    },
    "text": {
      "description": "`⌖ | ⌀0.1Ⓜ | A | B`, when its grammar stands.",
      "type": [
        "string",
        "null"
      ]
    },
    "view": {
      "type": "string"
    }
  },
  "required": [
    "frame",
    "view",
    "record",
    "standard",
    "status"
  ],
  "title": "FrameResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
frame: id → the saved record, its text, its reference's status and why it needs attention (a datum letter no datum feature has, a grammar the standard or pick refuses, a lost reference).
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "inspect",
  "id": "drawing.gdt.frame.inspect",
  "label": "Inspect Feature Control Frame",
  "panel": "",
  "params": "frame: id → the saved record, its text, its reference's status and why it needs attention (a datum letter no datum feature has, a grammar the standard or pick refuses, a lost reference).",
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
| 0.74.0 (current) | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
