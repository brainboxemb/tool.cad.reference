{
  "referenceBackend": "solidcraft",
  "referenceCategory": "note",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "note.add",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/note.add.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/note.add.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/note.add.json)

## Input JSON Schema

Anchor a new note to a point in model space.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` text ` | ` string ` | Yes | The note's text (may span lines). |  |
| ` anchor ` | [` Point3 `](#input-json-schema-type-point3) | No | The point the note is anchored to: \`\[x, y, z\]\` (mm). Without it the note lands where the selection points (the picked point, a body, a construction point or a sketch point), or at the origin when nothing is selected. |  |
| ` color ` | [` NoteColorParam `](#input-json-schema-type-notecolorparam) \| ` null ` | No | The colour its callout is filled with (default: none of its own). |  |
| ` component ` | ` integer \| null ` | No | The component it belongs to (default: the plane's, else 0, the root). | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |
| ` hidden ` | ` boolean ` | No | Save the note hidden: kept with the design but not drawn. | default: ` false ` |
| ` plane ` | ` integer \| null ` | No | The annotation plane it lies on (RFC 0025): listed under the plane, hidden with it and removed with it. | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |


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
  "description": "Anchor a new note to a point in model space.",
  "properties": {
    "anchor": {
      "$ref": "#/$defs/Point3",
      "description": "The point the note is anchored to: `[x, y, z]` (mm). Without it the note lands where\nthe selection points (the picked point, a body, a construction point or a sketch point),\nor at the origin when nothing is selected."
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
      "description": "The colour its callout is filled with (default: none of its own)."
    },
    "component": {
      "default": null,
      "description": "The component it belongs to (default: the plane's, else 0, the root).",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "hidden": {
      "default": false,
      "description": "Save the note hidden: kept with the design but not drawn.",
      "type": "boolean"
    },
    "plane": {
      "default": null,
      "description": "The annotation plane it lies on (RFC 0025): listed under the plane, hidden with it and\nremoved with it.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "text": {
      "description": "The note's text (may span lines).",
      "type": "string"
    }
  },
  "required": [
    "text"
  ],
  "title": "NoteAddParams",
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
anchor?: [x,y,z] (the point in model space, mm; without it, where the selection points, or the origin); text: the note (may span lines); hidden?: bool (saved but not drawn); color?: red, orange, yellow, green, blue or purple (the callout's fill; default: none); plane?: an annotation plane's id (the note lies on it: listed under it, hidden with it, removed with it); component?: id (default: the plane's, else 0, the root) → note: id
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "drawing_note",
  "id": "note.add",
  "label": "Add Note",
  "panel": "INSPECT",
  "params": "anchor?: [x,y,z] (the point in model space, mm; without it, where the selection points, or the origin); text: the note (may span lines); hidden?: bool (saved but not drawn); color?: red, orange, yellow, green, blue or purple (the callout's fill; default: none); plane?: an annotation plane's id (the note lies on it: listed under it, hidden with it, removed with it); component?: id (default: the plane's, else 0, the root) → note: id",
  "ribbon": [
    {
      "group": "Measure",
      "in_menu": false,
      "label": "Note",
      "tab": "Inspect"
    },
    {
      "group": "Notes",
      "in_menu": false,
      "label": "Note",
      "tab": "Annotate"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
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
| 0.61.0 | metadata changed | input: modified |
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
