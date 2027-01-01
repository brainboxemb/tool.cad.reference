{
  "referenceBackend": "solidcraft",
  "referenceCategory": "annotation",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "annotation.standard",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/annotation.standard.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/annotation.standard.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/annotation.standard.json)

## Input JSON Schema

What \`annotation.standard\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` standard ` | [` GdtStandard `](#input-json-schema-type-gdtstandard) | Yes |  |  |
| ` component ` | ` integer ` | No |  | default: ` 0 `; minimum: ` 0 `; format: ` "uint64" ` |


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
  "description": "What `annotation.standard` takes.",
  "properties": {
    "component": {
      "default": 0,
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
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

What \`annotation.standard\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changed ` | ` boolean ` | Yes |  |  |
| ` component ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` needs_attention ` | ` array ` of (` integer `) | Yes | Frames the new standard refuses (concentricity and symmetry are ISO only): kept, and they need attention. |  |
| ` standard ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` needs_attention `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `annotation.standard` returns.",
  "properties": {
    "changed": {
      "type": "boolean"
    },
    "component": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "needs_attention": {
      "description": "Frames the new standard refuses (concentricity and symmetry are ISO only): kept, and they\nneed attention.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "standard": {
      "type": "string"
    }
  },
  "required": [
    "component",
    "standard",
    "changed",
    "needs_attention"
  ],
  "title": "StandardResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component?: id (default 0); standard: iso|asme → the component's GD&T standard, and needs_attention: frames it now refuses. Unset, a design in inches or feet reads as ASME and any other as ISO. One undo step if changed.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "annotation.standard",
  "label": "Set Annotation Standard",
  "panel": "",
  "params": "component?: id (default 0); standard: iso|asme → the component's GD&T standard, and needs_attention: frames it now refuses. Unset, a design in inches or feet reads as ASME and any other as ISO. One undo step if changed.",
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
| 0.61.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
