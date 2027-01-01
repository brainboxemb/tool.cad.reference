{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.finish",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.finish.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.finish.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.finish.json)

Finish Sketch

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

Finish keeps the model reply and reports the drawing-owned receiver as a sheet reading.

- ` anyOf 1 ` — [` FinishResult `](#output-json-schema-type-finishresult)
- ` anyOf 2 ` — [` Reading `](#output-json-schema-type-reading)

### Referenced types

#### Output JSON Schema type FailingFeature

` object `

A feature that worked before a change and now fails to build.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string ` | Yes | Why it fails. |  |
| ` feature ` | ` string ` | Yes | The feature's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FinishResult

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` profiles ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` sketch ` | ` integer \| null ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` failing ` | ` array ` of ([` FailingFeature `](#output-json-schema-type-failingfeature)) | No | Features that worked when the sketch was opened and fail after finishing the edit. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` warnings ` | ` array ` of ([` ReplyWarning `](#output-json-schema-type-replywarning)) | No | The features whose warning the edit gave, changed or ended since the sketch was opened, such as a joined wall left floating. The entries that are a text are about the design: a body kept as it was saved, or the pieces of a body to check. Absent when there is nothing to say, and for a sketch just created. |  |


#### Output JSON Schema type Point

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` fixed ` | ` boolean ` | Yes |  |  |
| ` id ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Reading

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraints ` | ` array ` of (` string `) | Yes |  |  |
| ` curves ` | ` array ` of (` string `) | Yes |  |  |
| ` dof ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` drawing ` | ` string ` | Yes |  |  |
| ` editing ` | ` boolean ` | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` points ` | ` array ` of ([` Point `](#output-json-schema-type-point)) | Yes |  |  |
| ` sheet ` | ` string ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes |  |  |
| ` solved ` | ` boolean ` | Yes |  |  |
| ` weights ` | ` not specified ` | Yes | What its lines are drawn with, as saved: \`line\` (the whole sketch's: a layer's name or a width in millimetres) and \`curves\` (each curve's own, by id); empty when each line is on the drawing's \`sketch\` layer. |  |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` missing_parameters ` | ` array ` of (` string `) | No | Parameters its expressions name that the design doesn't have. The dimensions and points that use them keep their last sizes; give those another expression, or add the parameters again. Left out when there are none. |  |
| ` sketching_view ` | ` integer \| null ` | No | Stable host Sheet tile; distinct from the drawing view owning the geometry. | minimum: ` 0 `; format: ` "uint64" ` |
| ` view ` | ` string \| null ` | No | The view it belongs to; left out for a sheet's own sketch. |  |


#### Output JSON Schema type ReplyWarning

[` WarnedFeature `](#output-json-schema-type-warnedfeature) \| ` string `

An entry of a reply's \`warnings\`.

- ` anyOf 1 ` — [` WarnedFeature `](#output-json-schema-type-warnedfeature): A feature whose warning is another one now, or ended. One that is not built now (suppressed, or after the history marker) is not listed.
- ` anyOf 2 ` — ` string `: A text about the design.

#### Output JSON Schema type WarnedFeature

` object `

A feature whose warning a change changed: its name and its warning now.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | ` string ` | Yes | The feature's name. |  |
| ` warning ` | ` string \| null ` | Yes | Its warning after the change; \`null\` when the change ended the warning it had. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "FailingFeature": {
      "description": "A feature that worked before a change and now fails to build.",
      "properties": {
        "error": {
          "description": "Why it fails.",
          "type": "string"
        },
        "feature": {
          "description": "The feature's name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "feature",
        "error"
      ],
      "type": "object"
    },
    "FinishResult": {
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
        "failing": {
          "description": "Features that worked when the sketch was opened and fail after finishing the edit.",
          "items": {
            "$ref": "#/$defs/FailingFeature"
          },
          "type": "array"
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
        "profiles": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "sketch": {
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "warnings": {
          "description": "The features whose warning the edit gave, changed or ended since the sketch was opened,\nsuch as a joined wall left floating. The entries that are a text are about the design: a\nbody kept as it was saved, or the pieces of a body to check. Absent when there is nothing\nto say, and for a sketch just created.",
          "items": {
            "$ref": "#/$defs/ReplyWarning"
          },
          "type": "array"
        }
      },
      "required": [
        "sketch",
        "profiles"
      ],
      "type": "object"
    },
    "Point": {
      "properties": {
        "at": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fixed": {
          "type": "boolean"
        },
        "id": {
          "type": "string"
        }
      },
      "required": [
        "id",
        "at",
        "fixed"
      ],
      "type": "object"
    },
    "Reading": {
      "properties": {
        "constraints": {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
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
        "curves": {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "dof": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "drawing": {
          "type": "string"
        },
        "editing": {
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "missing_parameters": {
          "description": "Parameters its expressions name that the design doesn't have. The dimensions and points\nthat use them keep their last sizes; give those another expression, or add the parameters\nagain. Left out when there are none.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "name": {
          "type": "string"
        },
        "points": {
          "items": {
            "$ref": "#/$defs/Point"
          },
          "type": "array"
        },
        "sheet": {
          "type": "string"
        },
        "sketch": {
          "type": "string"
        },
        "sketching_view": {
          "description": "Stable host Sheet tile; distinct from the drawing view owning the geometry.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "solved": {
          "type": "boolean"
        },
        "view": {
          "description": "The view it belongs to; left out for a sheet's own sketch.",
          "type": [
            "string",
            "null"
          ]
        },
        "weights": {
          "description": "What its lines are drawn with, as saved: `line` (the whole sketch's: a layer's name or a\nwidth in millimetres) and `curves` (each curve's own, by id); empty when each line is on the\ndrawing's `sketch` layer."
        }
      },
      "required": [
        "drawing",
        "sheet",
        "sketch",
        "name",
        "editing",
        "solved",
        "dof",
        "points",
        "curves",
        "constraints",
        "weights"
      ],
      "type": "object"
    },
    "ReplyWarning": {
      "anyOf": [
        {
          "$ref": "#/$defs/WarnedFeature",
          "description": "A feature whose warning is another one now, or ended. One that is not built now\n(suppressed, or after the history marker) is not listed."
        },
        {
          "description": "A text about the design.",
          "type": "string"
        }
      ],
      "description": "An entry of a reply's `warnings`."
    },
    "WarnedFeature": {
      "description": "A feature whose warning a change changed: its name and its warning now.",
      "properties": {
        "feature": {
          "description": "The feature's name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "warning": {
          "description": "Its warning after the change; `null` when the change ended the warning it had.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "feature",
        "warning"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "$ref": "#/$defs/FinishResult"
    },
    {
      "$ref": "#/$defs/Reading"
    }
  ],
  "description": "Finish keeps the model reply and reports the drawing-owned receiver as a sheet reading.",
  "title": "FinishResult"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
restore_marker?: bool (default true); false transfers the temporary marker directly to another editor without rebuilding the intervening timeline. A model sketch reports features that worked before the edit and now fail in `failing`, and in `warnings` the features whose warning the edit gave, changed or ended, as {feature, warning}: the warning now, null when it ended
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "finish",
  "id": "sketch.finish",
  "label": "Finish Sketch",
  "panel": "FINISH SKETCH",
  "params": "restore_marker?: bool (default true); false transfers the temporary marker directly to another editor without rebuilding the intervening timeline. A model sketch reports features that worked before the edit and now fail in `failing`, and in `warnings` the features whose warning the edit gave, changed or ended, as {feature, warning}: the warning now, null when it ended",
  "ribbon": [
    {
      "group": "Finish Sketch",
      "in_menu": false,
      "label": "Finish Sketch",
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
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | metadata changed | output: modified |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | metadata changed | output: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
