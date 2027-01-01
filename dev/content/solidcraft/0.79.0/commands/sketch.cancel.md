{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.cancel",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.cancel.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.cancel.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.cancel.json)

Cancel Sketch

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` restore_marker ` | ` boolean ` | No | Restore the temporary editor marker (default true). False transfers it directly to another editor without rebuilding the intermediate timeline. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "restore_marker": {
      "description": "Restore the temporary editor marker (default true). False transfers it directly to\nanother editor without rebuilding the intermediate timeline.",
      "type": "boolean"
    }
  },
  "title": "ExitParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The one Cancel command reports the active receiver's existing reply, without converting model feature ids into drawing object ids or adding a wire tag.

- ` anyOf 1 ` — [` CancelResult `](#output-json-schema-type-cancelresult)
- ` anyOf 2 ` — [` Cancelled `](#output-json-schema-type-cancelled)

### Referenced types

#### Output JSON Schema type CancelResult

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` removed ` | ` boolean ` | Yes |  |  |
| ` sketch ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


#### Output JSON Schema type Cancelled

` object `

The sheet Cancel reply names its exact drawing, sheet, view (a view's sketch only) and sketch by encoded ids.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` drawing ` | ` string ` | Yes |  |  |
| ` removed ` | ` boolean ` | Yes |  |  |
| ` sheet ` | ` string ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes |  |  |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` view ` | ` string \| null ` | No |  |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "CancelResult": {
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
        "param_warnings": {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "removed": {
          "type": "boolean"
        },
        "sketch": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "sketch",
        "removed"
      ],
      "type": "object"
    },
    "Cancelled": {
      "description": "The sheet Cancel reply names its exact drawing, sheet, view (a view's sketch only) and sketch\nby encoded ids.",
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
        "drawing": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "removed": {
          "type": "boolean"
        },
        "sheet": {
          "type": "string"
        },
        "sketch": {
          "type": "string"
        },
        "view": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "drawing",
        "sheet",
        "sketch",
        "removed"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "$ref": "#/$defs/CancelResult"
    },
    {
      "$ref": "#/$defs/Cancelled"
    }
  ],
  "description": "The one Cancel command reports the active receiver's existing reply, without\nconverting model feature ids into drawing object ids or adding a wire tag.",
  "title": "CancelResult"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
Leaves the sketch without keeping what changed since it was created or opened for editing: the design goes back to how it was then (a new sketch is removed), as one step that Undo brings back. Refused when the undo history no longer leads back to that point (use Finish Sketch instead: it leaves the sketch as it is now, and removes one opened in the window that has nothing in it). restore_marker?: bool (default true); false transfers the temporary marker to another editor
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "sketch_cancel",
  "id": "sketch.cancel",
  "label": "Cancel Sketch",
  "panel": "FINISH SKETCH",
  "params": "Leaves the sketch without keeping what changed since it was created or opened for editing: the design goes back to how it was then (a new sketch is removed), as one step that Undo brings back. Refused when the undo history no longer leads back to that point (use Finish Sketch instead: it leaves the sketch as it is now, and removes one opened in the window that has nothing in it). restore_marker?: bool (default true); false transfers the temporary marker to another editor",
  "ribbon": [
    {
      "group": "Finish Sketch",
      "in_menu": false,
      "label": "Cancel",
      "tab": "Sketch"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SKETCH"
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
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
