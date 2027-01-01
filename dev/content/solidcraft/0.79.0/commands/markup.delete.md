{
  "referenceBackend": "solidcraft",
  "referenceCategory": "markup",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "markup.delete",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/markup.delete.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/markup.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/markup.delete.json)

## Input JSON Schema

Delete a markup and its pictures.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` markup ` | [` MarkupRef `](#input-json-schema-type-markupref) | Yes | The markup. |  |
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
  "description": "Delete a markup and its pictures.",
  "properties": {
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
    }
  },
  "required": [
    "markup"
  ],
  "title": "MarkupDeleteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The result of \`markup.delete\`: the number that was removed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deleted ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The result of `markup.delete`: the number that was removed.",
  "properties": {
    "deleted": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "required": [
    "deleted"
  ],
  "title": "MarkupDeleted",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
markup: id or guid; set? → deleted: id (its pictures leave the design too)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "markup.delete",
  "label": "Delete Markup",
  "panel": "",
  "params": "markup: id or guid; set? → deleted: id (its pictures leave the design too)",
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
