{
  "referenceBackend": "solidcraft",
  "referenceCategory": "note",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "note.update",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/note.update.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/note.update.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/note.update.json)

## Input JSON Schema

Change a note's text, anchor, color, or hidden flag.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` note ` | ` integer ` | Yes | The note's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` anchor ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | The new anchor point: \`\[x, y, z\]\` (mm). |  |
| ` color ` | [` NoteColorParam `](#input-json-schema-type-notecolorparam) \| ` null ` | No | The colour its callout is filled with; \`default\` takes it away. |  |
| ` hidden ` | ` boolean \| null ` | No | Show or hide the note. | default: ` null ` |
| ` text ` | ` string \| null ` | No | The new text (may span lines). | default: ` null ` |


### Structure: ` anchor `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` null `

### Structure: ` color `

- ` anyOf 1 ` — [` NoteColorParam `](#input-json-schema-type-notecolorparam)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type NoteColorParam

` string ` \| ` "default" `

The colours a note's callout can be filled with.

- ` oneOf 1 ` — ` string `: enum: ` ["red", "orange", "yellow", "green", "blue", "purple"] `
- ` oneOf 2 ` — ` "default" `: No colour of its own.

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "NoteColorParam": {
      "description": "The colours a note's callout can be filled with.",
      "oneOf": [
        {
          "enum": [
            "red",
            "orange",
            "yellow",
            "green",
            "blue",
            "purple"
          ],
          "type": "string"
        },
        {
          "const": "default",
          "description": "No colour of its own.",
          "type": "string"
        }
      ]
    },
    "Point3": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "y": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "z": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y",
            "z"
          ],
          "type": "object"
        }
      ],
      "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Change a note's text, anchor, color, or hidden flag.",
  "properties": {
    "anchor": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "type": "null"
        }
      ],
      "description": "The new anchor point: `[x, y, z]` (mm)."
    },
    "color": {
      "anyOf": [
        {
          "$ref": "#/$defs/NoteColorParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "The colour its callout is filled with; `default` takes it away."
    },
    "hidden": {
      "default": null,
      "description": "Show or hide the note.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "note": {
      "description": "The note's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "text": {
      "default": null,
      "description": "The new text (may span lines).",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "note"
  ],
  "title": "NoteUpdateParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The result of \`note.add\` and \`note.update\`: the note's id.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` note ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The result of `note.add` and `note.update`: the note's id.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "note": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "note"
  ],
  "title": "NoteId",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
note: id; text?: the new text; anchor?: [x,y,z] (move the anchor); hidden?: bool (show or hide); color?: red, orange, yellow, green, blue, purple, or default (no color) → note: id
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "note.update",
  "label": "Edit Note",
  "panel": "",
  "params": "note: id; text?: the new text; anchor?: [x,y,z] (move the anchor); hidden?: bool (show or hide); color?: red, orange, yellow, green, blue, purple, or default (no color) → note: id",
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
| 0.77.0 | metadata changed | input: modified |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
