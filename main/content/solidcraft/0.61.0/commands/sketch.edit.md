{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "sketch.edit",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/sketch.edit.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/sketch.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/sketch.edit.json)

Edit Sketch

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sketch ` | [` IdOrName `](#input-json-schema-type-idorname) | Yes |  |  |
| ` restore_marker ` | [` EditMarker `](#input-json-schema-type-editmarker) \| ` null ` | No | A position (or null, the end of the timeline): temporarily roll to this sketch and restore that position when the edit ends. Left out, a sketch with features after it is rolled to and the current position restored, so those features rebuild once, when the edit ends (#14010). \`false\` leaves the timeline in place, rebuilding them after every sketch command. |  |
| ` view ` | ` integer \| null ` | No | Open Model view to edit in; defaults to the focused or most recent Model view. | default: ` null `; minimum: ` 1 `; maximum: ` 9007199254740992 `; format: ` "uint64" ` |


### Structure: ` restore_marker `

- ` anyOf 1 ` — [` EditMarker `](#input-json-schema-type-editmarker)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type EditMarker

` integer ` \| ` null ` \| ` false `

A timeline position to restore when the edit ends (null: the end), or false to leave the timeline in place.

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` null `
- ` anyOf 3 ` — ` false `

#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "EditMarker": {
      "anyOf": [
        {
          "minimum": 0,
          "type": "integer"
        },
        {
          "type": "null"
        },
        {
          "const": false
        }
      ],
      "description": "A timeline position to restore when the edit ends (null: the end), or false to leave the timeline in place."
    },
    "IdOrName": {
      "description": "A feature's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "restore_marker": {
      "anyOf": [
        {
          "$ref": "#/$defs/EditMarker"
        },
        {
          "type": "null"
        }
      ],
      "description": "A position (or null, the end of the timeline): temporarily roll to this sketch and\nrestore that position when the edit ends. Left out, a sketch with features after it is\nrolled to and the current position restored, so those features rebuild once, when the\nedit ends (#14010). `false` leaves the timeline in place, rebuilding them after every\nsketch command."
    },
    "sketch": {
      "$ref": "#/$defs/IdOrName"
    },
    "view": {
      "default": null,
      "description": "Open Model view to edit in; defaults to the focused or most recent Model view.",
      "format": "uint64",
      "maximum": 9007199254740992,
      "minimum": 1,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "required": [
    "sketch"
  ],
  "title": "EditParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |
| ` sketch ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` sketching_view ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` created `

- ` constraints ` — ` array ` of (` string `) (required in this object): Constraint ids, dimensions not among them.
    - ` Array item ` — ` string `
- ` curves ` — ` array ` of (` string `) (required in this object): Curve ids.
    - ` Array item ` — ` string `
- ` dimensions ` — ` array ` of (` string `) (required in this object): Dimension ids.
    - ` Array item ` — ` string `
- ` points ` — ` array ` of (` string `) (required in this object): Point ids.
    - ` Array item ` — ` string `
- ` wires ` — ` array ` of (` string `): The ids of 3D curves, when the command made any.
    - ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "created": {
      "description": "What the command added to its sketch: the ids the sketch has now and did not before.",
      "properties": {
        "constraints": {
          "description": "Constraint ids, dimensions not among them.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "curves": {
          "description": "Curve ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "dimensions": {
          "description": "Dimension ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "points": {
          "description": "Point ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "wires": {
          "description": "The ids of 3D curves, when the command made any.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "points",
        "curves",
        "constraints",
        "dimensions"
      ],
      "type": "object"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sketch": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "sketching_view": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "sketching_view",
    "sketch",
    "name"
  ],
  "title": "EditResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sketch: id or name; view?: open Model view id; restore_marker?: nonnegative timeline position, null (end) or false. A position or null: temporarily roll to this sketch and restore that position on Finish or Cancel; Finish groups the edit into one Undo step. Omitted: the same with the current position when features come after the sketch, so they rebuild once at Finish rather than after every sketch command. false: leave the timeline in place (later features rebuild after every sketch command)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "sketch",
  "id": "sketch.edit",
  "label": "Edit Sketch",
  "panel": "",
  "params": "sketch: id or name; view?: open Model view id; restore_marker?: nonnegative timeline position, null (end) or false. A position or null: temporarily roll to this sketch and restore that position on Finish or Cancel; Finish groups the edit into one Undo step. Omitted: the same with the current position when features come after the sketch, so they rebuild once at Finish rather than after every sketch command. false: leave the timeline in place (later features rebuild after every sketch command)",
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
| 0.61.0 (current) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/sketch.edit.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.edit.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.edit.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.edit.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/sketch.edit.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.edit.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/sketch.edit.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/sketch.edit.md) | metadata changed | input: modified, output: modified |
| [0.45.0](../../0.45.0/commands/sketch.edit.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/sketch.edit.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/sketch.edit.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
