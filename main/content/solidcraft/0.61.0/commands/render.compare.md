{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "render.compare",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/render.compare.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/render.compare.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/render.compare.json)

Compare Images

## Input JSON Schema

- ` anyOf 1 ` — [` CompareOff `](#input-json-schema-type-compareoff)
- ` anyOf 2 ` — [` ComparePair `](#input-json-schema-type-comparepair)

### Referenced types

#### Input JSON Schema type CompareOff

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` off ` | ` boolean ` | Yes | Must be true. Leave comparison without changing retained results. |  |


#### Input JSON Schema type ComparePair

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` left ` | [` CompareSide `](#input-json-schema-type-compareside) | Yes |  |  |
| ` right ` | [` CompareSide `](#input-json-schema-type-compareside) | Yes |  |  |


#### Input JSON Schema type CompareSide

[` LiveSide `](#input-json-schema-type-liveside) \| ` integer `

A live product view or a retained result's zero-based index (oldest first).

- ` anyOf 1 ` — [` LiveSide `](#input-json-schema-type-liveside)
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `; maximum: ` 7 `; format: ` "uint32" `

#### Input JSON Schema type LiveSide

` string `

enum: ` ["live"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "CompareOff": {
      "additionalProperties": false,
      "properties": {
        "off": {
          "description": "Must be true. Leave comparison without changing retained results.",
          "type": "boolean"
        }
      },
      "required": [
        "off"
      ],
      "type": "object"
    },
    "ComparePair": {
      "additionalProperties": false,
      "properties": {
        "left": {
          "$ref": "#/$defs/CompareSide"
        },
        "right": {
          "$ref": "#/$defs/CompareSide"
        }
      },
      "required": [
        "left",
        "right"
      ],
      "type": "object"
    },
    "CompareSide": {
      "anyOf": [
        {
          "$ref": "#/$defs/LiveSide"
        },
        {
          "format": "uint32",
          "maximum": 7,
          "minimum": 0,
          "type": "integer"
        }
      ],
      "description": "A live product view or a retained result's zero-based index (oldest first)."
    },
    "LiveSide": {
      "enum": [
        "live"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "$ref": "#/$defs/CompareOff"
    },
    {
      "$ref": "#/$defs/ComparePair"
    }
  ],
  "title": "CompareParams"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

- ` anyOf 1 ` — [` CompareOff `](#output-json-schema-type-compareoff)
- ` anyOf 2 ` — [` ComparePair `](#output-json-schema-type-comparepair)

### Referenced types

#### Output JSON Schema type CompareOff

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` off ` | ` boolean ` | Yes | Must be true. Leave comparison without changing retained results. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ComparePair

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` left ` | [` CompareSide `](#output-json-schema-type-compareside) | Yes |  |  |
| ` right ` | [` CompareSide `](#output-json-schema-type-compareside) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type CompareSide

[` LiveSide `](#output-json-schema-type-liveside) \| ` integer `

A live product view or a retained result's zero-based index (oldest first).

- ` anyOf 1 ` — [` LiveSide `](#output-json-schema-type-liveside)
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `; maximum: ` 7 `; format: ` "uint32" `

#### Output JSON Schema type LiveSide

` string `

enum: ` ["live"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "CompareOff": {
      "additionalProperties": false,
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "off": {
          "description": "Must be true. Leave comparison without changing retained results.",
          "type": "boolean"
        }
      },
      "required": [
        "off"
      ],
      "type": "object"
    },
    "ComparePair": {
      "additionalProperties": false,
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "left": {
          "$ref": "#/$defs/CompareSide"
        },
        "right": {
          "$ref": "#/$defs/CompareSide"
        }
      },
      "required": [
        "left",
        "right"
      ],
      "type": "object"
    },
    "CompareSide": {
      "anyOf": [
        {
          "$ref": "#/$defs/LiveSide"
        },
        {
          "format": "uint32",
          "maximum": 7,
          "minimum": 0,
          "type": "integer"
        }
      ],
      "description": "A live product view or a retained result's zero-based index (oldest first)."
    },
    "LiveSide": {
      "enum": [
        "live"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "$ref": "#/$defs/CompareOff"
    },
    {
      "$ref": "#/$defs/ComparePair"
    }
  ],
  "title": "CompareParams"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
left, right: live or retained result index 0..7 (oldest first), distinct and retained; OR off:true. Validated per-document comparison view request; headless echo, no rendering or design/history change.
```

```json
{
  "disabled_reason": "no completed render results are retained",
  "enabled": false,
  "icon": "compare",
  "id": "render.compare",
  "label": "Compare Images",
  "panel": "RESULT",
  "params": "left, right: live or retained result index 0..7 (oldest first), distinct and retained; OR off:true. Validated per-document comparison view request; headless echo, no rendering or design/history change.",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "RENDER"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/render.compare.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.compare.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.compare.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.compare.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.compare.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.compare.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.compare.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.compare.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.compare.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.compare.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.compare.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
