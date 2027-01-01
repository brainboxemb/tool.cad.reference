{
  "referenceBackend": "solidcraft",
  "referenceCategory": "annotation",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "annotation.datum_system.list",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/annotation.datum_system.list.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/annotation.datum_system.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/annotation.datum_system.list.json)

## Input JSON Schema

Which model frames to read for \`annotation.datum\_system.list\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer \| null ` | No | Omit for all components. Zero is the root. | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Which model frames to read for `annotation.datum_system.list`.",
  "properties": {
    "component": {
      "default": null,
      "description": "Omit for all components. Zero is the root.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "title": "DatumSystemListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`annotation.datum\_system.list\` returns. Frames without references use no system.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` systems ` | ` array ` of ([` DatumSystem `](#output-json-schema-type-datumsystem)) | Yes |  |  |
| ` unresolved ` | ` array ` of ([` UnresolvedFrame `](#output-json-schema-type-unresolvedframe)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` systems `

- ` Array item ` — [` DatumSystem `](#output-json-schema-type-datumsystem)

### Structure: ` unresolved `

- ` Array item ` — [` UnresolvedFrame `](#output-json-schema-type-unresolvedframe)

### Referenced types

#### Output JSON Schema type DatumMember

` object ` \| ` object ` \| ` object `

One reference in precedence order, with the modifier on that reference.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` letters ` | ` string ` | Yes |  |  |
| ` material ` | [` MaterialParam `](#output-json-schema-type-materialparam) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type DatumSystem

` object `

Frames sharing exactly this ordered list of datum features and modifiers.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` datums ` | ` array ` of ([` DatumMember `](#output-json-schema-type-datummember)) | Yes |  |  |
| ` frames ` | ` array ` of (` integer `) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type MaterialParam

` "none" ` \| ` "maximum" ` \| ` "least" `

A material modifier, or none.

- ` oneOf 1 ` — ` "none" `: No modifier: the standard's default.
- ` oneOf 2 ` — ` "maximum" `: Maximum material (Ⓜ).
- ` oneOf 3 ` — ` "least" `: Least material (Ⓛ).

#### Output JSON Schema type UnresolvedFrame

` object `

A frame that cannot be assigned to a system without guessing.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` datums ` | ` array ` of ([` DatumMember `](#output-json-schema-type-datummember)) | Yes |  |  |
| ` frame ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "DatumMember": {
      "description": "One reference in precedence order, with the modifier on that reference.",
      "oneOf": [
        {
          "properties": {
            "datum": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "status": {
              "const": "resolved",
              "type": "string"
            }
          },
          "required": [
            "status",
            "datum"
          ],
          "type": "object"
        },
        {
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "status": {
              "const": "missing",
              "type": "string"
            }
          },
          "required": [
            "status"
          ],
          "type": "object"
        },
        {
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "status": {
              "const": "ambiguous",
              "type": "string"
            }
          },
          "required": [
            "status"
          ],
          "type": "object"
        }
      ],
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "letters": {
          "type": "string"
        },
        "material": {
          "$ref": "#/$defs/MaterialParam"
        }
      },
      "required": [
        "letters",
        "material"
      ],
      "type": "object"
    },
    "DatumSystem": {
      "description": "Frames sharing exactly this ordered list of datum features and modifiers.",
      "properties": {
        "component": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "datums": {
          "items": {
            "$ref": "#/$defs/DatumMember"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "frames": {
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "required": [
        "component",
        "datums",
        "frames"
      ],
      "type": "object"
    },
    "MaterialParam": {
      "description": "A material modifier, or none.",
      "oneOf": [
        {
          "const": "none",
          "description": "No modifier: the standard's default.",
          "type": "string"
        },
        {
          "const": "maximum",
          "description": "Maximum material (Ⓜ).",
          "type": "string"
        },
        {
          "const": "least",
          "description": "Least material (Ⓛ).",
          "type": "string"
        }
      ]
    },
    "UnresolvedFrame": {
      "description": "A frame that cannot be assigned to a system without guessing.",
      "properties": {
        "component": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "datums": {
          "items": {
            "$ref": "#/$defs/DatumMember"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "frame": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "component",
        "frame",
        "datums"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `annotation.datum_system.list` returns. Frames without references use no system.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "systems": {
      "items": {
        "$ref": "#/$defs/DatumSystem"
      },
      "type": "array"
    },
    "unresolved": {
      "items": {
        "$ref": "#/$defs/UnresolvedFrame"
      },
      "type": "array"
    }
  },
  "required": [
    "systems",
    "unresolved"
  ],
  "title": "DatumSystemListResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component?: id (default all) → systems: [{component, datums, frames}] in use on the model. Each datum reference gives letters, material (none|maximum|least), status and the datum id when resolved, in the frame's order. unresolved lists each frame with missing or ambiguous letters separately. Read-only.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "annotation.datum_system.list",
  "label": "List Model Datum Systems",
  "panel": "",
  "params": "component?: id (default all) → systems: [{component, datums, frames}] in use on the model. Each datum reference gives letters, material (none|maximum|least), status and the datum id when resolved, in the frame's order. unresolved lists each frame with missing or ambiguous letters separately. Read-only.",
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
| 0.79.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
