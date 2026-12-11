{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "drawing.fill.profiles",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/drawing.fill.profiles.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/drawing.fill.profiles.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/drawing.fill.profiles.json)

List Fill Profiles

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sketch ` | ` string ` | Yes |  |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "sketch": {
      "type": "string"
    }
  },
  "required": [
    "sketch"
  ],
  "title": "ProfileParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` drawing ` | ` string ` | Yes |  |  |
| ` fill_profiles ` | [` Profiles `](#output-json-schema-type-profiles) | Yes |  |  |
| ` sketch ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Referenced types

#### Output JSON Schema type Boundary

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` holes ` | ` array ` of (` array ` of (` string `)) | Yes |  |  |
| ` outer ` | ` array ` of (` string `) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Profiles

` object `

Current certified whole-profile choices; identities are saved instead of indices.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` boundaries ` | ` array ` of ([` Boundary `](#output-json-schema-type-boundary)) | Yes |  |  |
| ` uncertified ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Boundary": {
      "additionalProperties": false,
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "holes": {
          "items": {
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "type": "array"
        },
        "outer": {
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "outer",
        "holes"
      ],
      "type": "object"
    },
    "Profiles": {
      "description": "Current certified whole-profile choices; identities are saved instead of indices.",
      "properties": {
        "boundaries": {
          "items": {
            "$ref": "#/$defs/Boundary"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "uncertified": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "boundaries",
        "uncertified"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "drawing": {
      "type": "string"
    },
    "fill_profiles": {
      "$ref": "#/$defs/Profiles"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "sketch": {
      "type": "string"
    }
  },
  "required": [
    "drawing",
    "sketch",
    "fill_profiles"
  ],
  "title": "ProfileChoices",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sketch: exact sheet-sketch id. Lists certified complete outer-and-hole curve identities and counts uncertified profiles. Incomplete or inexact source conversion refuses. Read-only; ordinary sketch inspection remains available separately.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "inspect",
  "id": "drawing.fill.profiles",
  "label": "List Fill Profiles",
  "panel": "",
  "params": "sketch: exact sheet-sketch id. Lists certified complete outer-and-hole curve identities and counts uncertified profiles. Incomplete or inexact source conversion refuses. Read-only; ordinary sketch inspection remains available separately.",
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
| [0.57.0](../../0.57.0/commands/drawing.fill.profiles.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.fill.profiles.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.fill.profiles.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.fill.profiles.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.fill.profiles.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.fill.profiles.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.fill.profiles.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.fill.profiles.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/drawing.fill.profiles.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
