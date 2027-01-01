{
  "referenceBackend": "solidcraft",
  "referenceCategory": "markup",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "markup.reply",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/markup.reply.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/markup.reply.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/markup.reply.json)

## Input JSON Schema

Add a message to a markup's thread without closing it.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` markup ` | [` MarkupRef `](#input-json-schema-type-markupref) | Yes | The markup. |  |
| ` text ` | ` string ` | Yes | The message: at most 280 characters from anyone but the markup's maker (a longer one is refused whole), 4,000 from its maker. |  |
| ` by ` | ` string \| null ` | No | Who says it. Default: \`agent\`. | default: ` null ` |
| ` set ` | ` string \| null ` | No | The set's file. Default: the one beside the design's file. | default: ` null ` |


### Referenced types

#### Input JSON Schema type MarkupRef

` integer ` \| ` string `

A markup: its number in the set, or its guid (32 hexadecimal digits).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "MarkupRef": {
      "anyOf": [
        {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        {
          "type": "string"
        }
      ],
      "description": "A markup: its number in the set, or its guid (32 hexadecimal digits)."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Add a message to a markup's thread without closing it.",
  "properties": {
    "by": {
      "default": null,
      "description": "Who says it. Default: `agent`.",
      "type": [
        "string",
        "null"
      ]
    },
    "markup": {
      "$ref": "#/$defs/MarkupRef",
      "description": "The markup."
    },
    "set": {
      "default": null,
      "description": "The set's file. Default: the one beside the design's file.",
      "type": [
        "string",
        "null"
      ]
    },
    "text": {
      "description": "The message: at most 280 characters from anyone but the markup's maker (a longer one is\nrefused whole), 4,000 from its maker.",
      "type": "string"
    }
  },
  "required": [
    "markup",
    "text"
  ],
  "title": "MarkupReplyParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The result of a change to a markup.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` markup ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` status ` | ` string ` | Yes | Its status after the change. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` image ` | ` string \| null ` | No | \`markup.image\`: the picture attached. |  |
| ` removed ` | ` string \| null ` | No | \`markup.image\`: the picture taken off. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The result of a change to a markup.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "image": {
      "description": "`markup.image`: the picture attached.",
      "type": [
        "string",
        "null"
      ]
    },
    "markup": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "removed": {
      "description": "`markup.image`: the picture taken off.",
      "type": [
        "string",
        "null"
      ]
    },
    "status": {
      "description": "Its status after the change.",
      "type": "string"
    }
  },
  "required": [
    "markup",
    "status"
  ],
  "title": "MarkupChanged",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
markup: id or guid; text (at most 280 characters from anyone but its maker); by?; set? → markup, status
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "text",
  "id": "markup.reply",
  "label": "Reply to Markup",
  "panel": "",
  "params": "markup: id or guid; text (at most 280 characters from anyone but its maker); by?; set? → markup, status",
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
