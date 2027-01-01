{
  "referenceBackend": "solidcraft",
  "referenceCategory": "bend_note",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "bend_note.list",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/bend_note.list.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/bend_note.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/bend_note.list.json)

## Input JSON Schema

List the design's bend notes (takes nothing).


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List the design's bend notes (takes nothing).",
  "title": "BendNoteListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The result of \`bend\_note.list\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` notes ` | ` array ` of ([` BendNoteItem `](#output-json-schema-type-bendnoteitem)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` notes `

- ` Array item ` — [` BendNoteItem `](#output-json-schema-type-bendnoteitem)

### Referenced types

#### Output JSON Schema type BendNoteItem

` object `

One bend note as \`bend\_note.list\` gives it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` component ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` face ` | ` string ` | Yes | The bend's inner face, by persistent name. |  |
| ` hidden ` | ` boolean ` | Yes |  |  |
| ` id ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` status ` | ` string ` | Yes | ok, lost, ambiguous, suppressed, failed or unmeasurable. |  |
| ` anchor ` | ` array \| null ` | No | Where it points: the middle of the bend on its face, \`\[x, y, z\]\` mm; left out unless ok. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` at ` | ` array \| null ` | No | The label's offset, left out at the default place. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` plane ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` text ` | ` string \| null ` | No | The bend's note, read from the bend now (\`B1 UP 90° R1\`, its radius in the design's length unit, none written); left out unless ok. |  |
| ` why ` | ` string \| null ` | No | Why, when it isn't ok. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BendNoteItem": {
      "description": "One bend note as `bend_note.list` gives it.",
      "properties": {
        "anchor": {
          "description": "Where it points: the middle of the bend on its face, `[x, y, z]` mm; left out unless ok.",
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
        "at": {
          "description": "The label's offset, left out at the default place.",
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
        "body": {
          "type": "string"
        },
        "component": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "face": {
          "description": "The bend's inner face, by persistent name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "hidden": {
          "type": "boolean"
        },
        "id": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "plane": {
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "status": {
          "description": "ok, lost, ambiguous, suppressed, failed or unmeasurable.",
          "type": "string"
        },
        "text": {
          "description": "The bend's note, read from the bend now (`B1 UP 90° R1`, its radius in the design's length\nunit, none written); left out unless ok.",
          "type": [
            "string",
            "null"
          ]
        },
        "why": {
          "description": "Why, when it isn't ok.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "id",
        "component",
        "body",
        "face",
        "status",
        "hidden"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The result of `bend_note.list`.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "notes": {
      "items": {
        "$ref": "#/$defs/BendNoteItem"
      },
      "type": "array"
    }
  },
  "required": [
    "notes"
  ],
  "title": "BendNotesList",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ notes: [{id, component, body, face, status: ok|lost|ambiguous|suppressed|failed|unmeasurable, why?, text? (read from the bend now, its radius in the design's length unit), anchor?: [x,y,z], at?, plane?, hidden}]
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "bend_note.list",
  "label": "List Bend Notes",
  "panel": "",
  "params": "→ notes: [{id, component, body, face, status: ok|lost|ambiguous|suppressed|failed|unmeasurable, why?, text? (read from the bend now, its radius in the design's length unit), anchor?: [x,y,z], at?, plane?, hidden}]",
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
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
