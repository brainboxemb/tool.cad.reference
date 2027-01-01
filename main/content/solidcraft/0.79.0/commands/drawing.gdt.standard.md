{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.gdt.standard",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.gdt.standard.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.gdt.standard.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.gdt.standard.json)

Set GD&T Standard

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` standard ` | [` GdtStandard `](#input-json-schema-type-gdtstandard) | Yes |  |  |


### Referenced types

#### Input JSON Schema type GdtStandard

` string `

iso: ISO 1101:2017 with ISO 5459:2024; asme: ASME Y14.5-2018; enum: ` ["iso", "asme"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "GdtStandard": {
      "description": "iso: ISO 1101:2017 with ISO 5459:2024; asme: ASME Y14.5-2018",
      "enum": [
        "iso",
        "asme"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "standard": {
      "$ref": "#/$defs/GdtStandard"
    }
  },
  "required": [
    "standard"
  ],
  "title": "StandardParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changed ` | ` boolean ` | Yes |  |  |
| ` standard ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` needs_attention ` | ` array ` of (` string `) | No |  |  |


### Structure: ` needs_attention `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "changed": {
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "needs_attention": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "standard": {
      "type": "string"
    }
  },
  "required": [
    "standard",
    "changed"
  ],
  "title": "StandardResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
standard: iso|asme → the drawing's GD&T standard, saved with it, and needs_attention: frames it refuses (concentricity and symmetry are ISO only). Unset, a drawing on an ISO 216 A-size first sheet reads as ISO, any other as ASME; once it has a dimension, a frame or a datum it keeps the one it reads in when its paper changes. One undo step if changed.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "edit",
  "id": "drawing.gdt.standard",
  "label": "Set GD&T Standard",
  "panel": "",
  "params": "standard: iso|asme → the drawing's GD&T standard, saved with it, and needs_attention: frames it refuses (concentricity and symmetry are ISO only). Unset, a drawing on an ISO 216 A-size first sheet reads as ISO, any other as ASME; once it has a dimension, a frame or a datum it keeps the one it reads in when its paper changes. One undo step if changed.",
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
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
