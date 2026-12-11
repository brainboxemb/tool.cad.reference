{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "drawing.gdt.frame.remove",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/drawing.gdt.frame.remove.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/drawing.gdt.frame.remove.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/drawing.gdt.frame.remove.json)

Remove Feature Control Frame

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
frame: id → removed. One undo step.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "delete",
  "id": "drawing.gdt.frame.remove",
  "label": "Remove Feature Control Frame",
  "panel": "",
  "params": "frame: id → removed. One undo step.",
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
| [0.57.0](../../0.57.0/commands/drawing.gdt.frame.remove.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.gdt.frame.remove.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
