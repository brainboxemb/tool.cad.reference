{
  "referenceBackend": "solidcraft",
  "referenceCategory": "bend_note",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "bend_note.place",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/bend_note.place.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/bend_note.place.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/bend_note.place.json)

## Input JSON Schema

Move a bend note's label. What is left out stays as it is.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | The note's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` at ` | ` array \| null ` | No | The label's offset from the bend, \`\[x, y, z\]\` mm in the design's frame. | default: ` null `; minItems: ` 3 `; maxItems: ` 3 ` |
| ` reset ` | ` boolean \| null ` | No | True: back to the default place first. | default: ` null ` |


### Structure: ` at `

- ` Array item ` — ` number `: format: ` "double" `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Move a bend note's label. What is left out stays as it is.",
  "properties": {
    "at": {
      "default": null,
      "description": "The label's offset from the bend, `[x, y, z]` mm in the design's frame.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": [
        "array",
        "null"
      ]
    },
    "id": {
      "description": "The note's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "reset": {
      "default": null,
      "description": "True: back to the default place first.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "id"
  ],
  "title": "BendNotePlaceParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The result of \`bend\_note.place\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` at ` | ` array \| null ` | No | The offset, left out at the default place. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` at `

- ` Array item ` — ` number `: format: ` "double" `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The result of `bend_note.place`.",
  "properties": {
    "at": {
      "description": "The offset, left out at the default place.",
      "items": {
        "format": "double",
        "type": "number"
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
    "id": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "id"
  ],
  "title": "BendNotePlaced",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
id: bend note id; at?: [x,y,z] mm, the label's offset from the bend in the design's frame; reset?: bool, back to the default place first → id, at?
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "move",
  "id": "bend_note.place",
  "label": "Move Bend Note",
  "panel": "",
  "params": "id: bend note id; at?: [x,y,z] mm, the label's offset from the bend in the design's frame; reset?: bool, back to the default place first → id, at?",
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
