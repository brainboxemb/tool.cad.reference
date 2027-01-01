{
  "referenceBackend": "solidcraft",
  "referenceCategory": "weld",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "weld.symbol.look",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/weld.symbol.look.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/weld.symbol.look.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/weld.symbol.look.json)

## Input JSON Schema

Set how weld symbols look in the 3D view (W79): one weld's own look, or with no id the design's default, which every symbol takes where its own leaves a part unset.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer \| null ` | No | One weld, by the identity weld.create returned; left out: the design's default. | minimum: ` 0 `; format: ` "uint64" ` |
| ` look ` | [` SymbolLookSchema `](#input-json-schema-type-symbollookschema) \| ` null ` | No | The whole look, replacing the one there; left out or empty: back to the default. | default: ` null ` |


### Structure: ` look `

- ` anyOf 1 ` — [` SymbolLookSchema `](#input-json-schema-type-symbollookschema)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type SymbolFont

` string ` \| ` object `



- ` oneOf 1 ` — ` string `: enum: ` ["proportional", "monospace"] `
- ` oneOf 2 ` — ` object `: An installed font by its family name; a computer without it draws the proportional one.
    - ` named ` — ` string ` (required in this object)

#### Input JSON Schema type SymbolLookSchema

` object `

How a weld symbol looks in the 3D view (W79); a part left out takes the design's default, then the view's own.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` colour ` | ` array \| null ` | No | sRGB, each 0 to 255. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` font ` | [` SymbolFont `](#input-json-schema-type-symbolfont) \| ` null ` | No |  |  |
| ` font_size ` | ` number \| null ` | No | The lettering's height, screen points, 4 to 72; the whole symbol scales with it. | format: ` "double" ` |
| ` line_width ` | ` number \| null ` | No | Every line's width, screen points, 0.1 to 10. | format: ` "double" ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "SymbolFont": {
      "oneOf": [
        {
          "enum": [
            "proportional",
            "monospace"
          ],
          "type": "string"
        },
        {
          "additionalProperties": false,
          "description": "An installed font by its family name; a computer without it draws the proportional one.",
          "properties": {
            "named": {
              "type": "string"
            }
          },
          "required": [
            "named"
          ],
          "type": "object"
        }
      ]
    },
    "SymbolLookSchema": {
      "additionalProperties": false,
      "description": "How a weld symbol looks in the 3D view (W79); a part left out takes the design's default, then\nthe view's own.",
      "properties": {
        "colour": {
          "description": "sRGB, each 0 to 255.",
          "items": {
            "format": "uint8",
            "maximum": 255,
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "font": {
          "anyOf": [
            {
              "$ref": "#/$defs/SymbolFont"
            },
            {
              "type": "null"
            }
          ]
        },
        "font_size": {
          "description": "The lettering's height, screen points, 4 to 72; the whole symbol scales with it.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "line_width": {
          "description": "Every line's width, screen points, 0.1 to 10.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Set how weld symbols look in the 3D view (W79): one weld's own look, or with no id the design's\ndefault, which every symbol takes where its own leaves a part unset.",
  "properties": {
    "id": {
      "description": "One weld, by the identity weld.create returned; left out: the design's default.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "look": {
      "anyOf": [
        {
          "$ref": "#/$defs/SymbolLookSchema"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "The whole look, replacing the one there; left out or empty: back to the default."
    }
  },
  "title": "WeldSymbolLookParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The look now set; left out: the default.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` id ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` look ` | [` SymbolLookSchema `](#output-json-schema-type-symbollookschema) \| ` null ` | No |  |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` look `

- ` anyOf 1 ` — [` SymbolLookSchema `](#output-json-schema-type-symbollookschema)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type SymbolFont

` string ` \| ` object `



- ` oneOf 1 ` — ` string `: enum: ` ["proportional", "monospace"] `
- ` oneOf 2 ` — ` object `: An installed font by its family name; a computer without it draws the proportional one.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` named ` — ` string ` (required in this object)

#### Output JSON Schema type SymbolLookSchema

` object `

How a weld symbol looks in the 3D view (W79); a part left out takes the design's default, then the view's own.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` colour ` | ` array \| null ` | No | sRGB, each 0 to 255. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` font ` | [` SymbolFont `](#output-json-schema-type-symbolfont) \| ` null ` | No |  |  |
| ` font_size ` | ` number \| null ` | No | The lettering's height, screen points, 4 to 72; the whole symbol scales with it. | format: ` "double" ` |
| ` line_width ` | ` number \| null ` | No | Every line's width, screen points, 0.1 to 10. | format: ` "double" ` |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "SymbolFont": {
      "oneOf": [
        {
          "enum": [
            "proportional",
            "monospace"
          ],
          "type": "string"
        },
        {
          "additionalProperties": false,
          "description": "An installed font by its family name; a computer without it draws the proportional one.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "named": {
              "type": "string"
            }
          },
          "required": [
            "named"
          ],
          "type": "object"
        }
      ]
    },
    "SymbolLookSchema": {
      "additionalProperties": false,
      "description": "How a weld symbol looks in the 3D view (W79); a part left out takes the design's default, then\nthe view's own.",
      "properties": {
        "colour": {
          "description": "sRGB, each 0 to 255.",
          "items": {
            "format": "uint8",
            "maximum": 255,
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "font": {
          "anyOf": [
            {
              "$ref": "#/$defs/SymbolFont"
            },
            {
              "type": "null"
            }
          ]
        },
        "font_size": {
          "description": "The lettering's height, screen points, 4 to 72; the whole symbol scales with it.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "line_width": {
          "description": "Every line's width, screen points, 0.1 to 10.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The look now set; left out: the default.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "look": {
      "anyOf": [
        {
          "$ref": "#/$defs/SymbolLookSchema"
        },
        {
          "type": "null"
        }
      ]
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "title": "WeldSymbolLooked",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
id?: weld graphic identity (left out: the design's default look, which every symbol takes where its own leaves a part unset); look?: {colour?: [r,g,b] 0..255, line_width?: screen points 0.1..10, font?: proportional|monospace|{named: an installed font's family name}, font_size?: screen points 4..72, scales the whole symbol}, replacing the look there; left out or {}: back to the default → id?, look?
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "weld",
  "id": "weld.symbol.look",
  "label": "Weld Symbol Look",
  "panel": "",
  "params": "id?: weld graphic identity (left out: the design's default look, which every symbol takes where its own leaves a part unset); look?: {colour?: [r,g,b] 0..255, line_width?: screen points 0.1..10, font?: proportional|monospace|{named: an installed font's family name}, font_size?: screen points 4..72, scales the whole symbol}, replacing the look there; left out or {}: back to the default → id?, look?",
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
