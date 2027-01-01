{
  "referenceBackend": "solidcraft",
  "referenceCategory": "markup",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "markup.image",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/markup.image.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/markup.image.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/markup.image.json)

## Input JSON Schema

Attach a picture to a markup, or take one off. Give exactly one of \`file\` and \`remove\`. A picture is a PNG or a JPEG (by its first bytes), at most 16 MiB, at most 8 a markup. Its bytes go in the design, an entry of their own; the set names the entry.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` markup ` | [` MarkupRef `](#input-json-schema-type-markupref) | Yes | The markup. |  |
| ` by ` | ` string \| null ` | No | Who attaches it. Default: \`agent\`. | default: ` null ` |
| ` file ` | ` string \| null ` | No | A picture file to attach. | default: ` null ` |
| ` name ` | ` string \| null ` | No | The name the picture is shown with. Default: the file's name. | default: ` null ` |
| ` remove ` | ` string \| null ` | No | A picture's entry (\`\<guid\>.png\` or \`.jpg\`, as \`markup.list\` gives it) to take off. | default: ` null ` |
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
  "description": "Attach a picture to a markup, or take one off. Give exactly one of `file` and `remove`. A\npicture is a PNG or a JPEG (by its first bytes), at most 16 MiB, at most 8 a markup. Its bytes\ngo in the design, an entry of their own; the set names the entry.",
  "properties": {
    "by": {
      "default": null,
      "description": "Who attaches it. Default: `agent`.",
      "type": [
        "string",
        "null"
      ]
    },
    "file": {
      "default": null,
      "description": "A picture file to attach.",
      "type": [
        "string",
        "null"
      ]
    },
    "markup": {
      "$ref": "#/$defs/MarkupRef",
      "description": "The markup."
    },
    "name": {
      "default": null,
      "description": "The name the picture is shown with. Default: the file's name.",
      "type": [
        "string",
        "null"
      ]
    },
    "remove": {
      "default": null,
      "description": "A picture's entry (`<guid>.png` or `.jpg`, as `markup.list` gives it) to take off.",
      "type": [
        "string",
        "null"
      ]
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
  "title": "MarkupImageParams",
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
markup: id or guid; file?: a PNG or JPEG path (+ name?) | remove?: a picture's entry; by?; set? → markup, status, image?
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "render_image",
  "id": "markup.image",
  "label": "Markup Picture",
  "panel": "",
  "params": "markup: id or guid; file?: a PNG or JPEG path (+ name?) | remove?: a picture's entry; by?; set? → markup, status, image?",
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
