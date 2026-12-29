{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "timeline.reorder_many",
  "type": "reference",
  "url": "/solidcraft/0.77.0/commands/timeline.reorder_many.html"
}

[Registry JSON](../../../../solidcraft/0.77.0/commands/timeline.reorder_many.json) · [Exact engine.describe JSON](../../../../solidcraft/0.77.0/describe/timeline.reorder_many.json)

## Input JSON Schema

Move several features together to one place in the timeline, as one block that keeps the order the features have there. Refused when a feature that worked would fail, unless \`allow\_errors\` is true.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` features ` | [` FeatureListNonEmpty `](#input-json-schema-type-featurelistnonempty) | Yes | The features to move, by id or name: at least one. |  |
| ` active ` | ` boolean \| null ` | No | True: the moved features end up before the history marker. False: behind it. Other features keep their state. Default: the marker stays where it is. \`null\` is read as absent. |  |
| ` after ` | [` FeatureRef `](#input-json-schema-type-featureref) | No | The block goes right after this feature, by id or name, found in the timeline as it is when the command runs. It can't be one of \`features\`. |  |
| ` allow_errors ` | ` boolean \| null ` | No | True: make the move even when it breaks features that worked; they are listed in \`broken\`. Default: false, the move is refused. \`null\` is read as absent. |  |
| ` before ` | [` FeatureRef `](#input-json-schema-type-featureref) | No | The block goes right before this feature, as \`after\` reads it. |  |
| ` position ` | [` SlotNumber `](#input-json-schema-type-slotnumber) | No | Where the block goes: the insertion slot among the timeline's features, counted before the block is taken out. A number below 0 is 0, a fraction is cut to a whole number, and a number past the end is the end. Give exactly one of \`position\`, \`after\` and \`before\`. |  |


### Referenced types

#### Input JSON Schema type FeatureListNonEmpty

` array ` of ([` FeatureRef `](#input-json-schema-type-featureref))

Features, each by id or name. minItems: ` 1 `; maxItems: ` 10000 `

- ` Array item ` — [` FeatureRef `](#input-json-schema-type-featureref)

#### Input JSON Schema type FeatureRef

` integer \| string `

A feature by id (a whole number) or by name. minimum: ` 0 `


#### Input JSON Schema type SlotNumber

` number `

exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "FeatureListNonEmpty": {
      "description": "Features, each by id or name.",
      "items": {
        "$ref": "#/$defs/FeatureRef"
      },
      "maxItems": 10000,
      "minItems": 1,
      "type": "array"
    },
    "FeatureRef": {
      "description": "A feature by id (a whole number) or by name.",
      "minimum": 0,
      "type": [
        "integer",
        "string"
      ]
    },
    "SlotNumber": {
      "exclusiveMaximum": 1000000000.0,
      "exclusiveMinimum": -1000000000.0,
      "type": "number"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "allOf": [
    {
      "anyOf": [
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "after"
                ]
              },
              {
                "required": [
                  "before"
                ]
              }
            ]
          },
          "required": [
            "position"
          ]
        },
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "position"
                ]
              },
              {
                "required": [
                  "before"
                ]
              }
            ]
          },
          "required": [
            "after"
          ]
        },
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "position"
                ]
              },
              {
                "required": [
                  "after"
                ]
              }
            ]
          },
          "required": [
            "before"
          ]
        }
      ]
    }
  ],
  "description": "Move several features together to one place in the timeline, as one block that keeps the\norder the features have there. Refused when a feature that worked would fail, unless\n`allow_errors` is true.",
  "properties": {
    "active": {
      "description": "True: the moved features end up before the history marker. False: behind it. Other\nfeatures keep their state. Default: the marker stays where it is. `null` is read as\nabsent.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "after": {
      "$ref": "#/$defs/FeatureRef",
      "description": "The block goes right after this feature, by id or name, found in the timeline as it is\nwhen the command runs. It can't be one of `features`."
    },
    "allow_errors": {
      "description": "True: make the move even when it breaks features that worked; they are listed in `broken`.\nDefault: false, the move is refused. `null` is read as absent.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "before": {
      "$ref": "#/$defs/FeatureRef",
      "description": "The block goes right before this feature, as `after` reads it."
    },
    "features": {
      "$ref": "#/$defs/FeatureListNonEmpty",
      "description": "The features to move, by id or name: at least one."
    },
    "position": {
      "$ref": "#/$defs/SlotNumber",
      "description": "Where the block goes: the insertion slot among the timeline's features, counted before the\nblock is taken out. A number below 0 is 0, a fraction is cut to a whole number, and a\nnumber past the end is the end. Give exactly one of `position`, `after` and `before`."
    }
  },
  "required": [
    "features"
  ],
  "title": "TimelineReorderManyParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`timeline.reorder\_many\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` features ` | ` array ` of (` integer `) | Yes | The features moved, by id, in the order they now have. |  |
| ` position ` | ` integer ` | Yes | The slot asked for, or the one \`after\` or \`before\` named, at most the number of features the timeline holds. | minimum: ` 0 `; format: ` "uint" ` |
| ` broken ` | ` array \| null ` | No | With \`allow\_errors\`: the features the move broke; empty when it broke none. Absent otherwise. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warnings ` | ` array ` of ([` ReplyWarning `](#output-json-schema-type-replywarning)) | No | The features whose warning the move gave, changed or ended, such as a joined wall left floating. The entries that are a text are about the design: a body kept as it was saved, or the pieces of a body to check. Absent when there is nothing to say. |  |


### Structure: ` broken `

- ` Array item ` — [` BrokenFeature `](#output-json-schema-type-brokenfeature)

### Structure: ` features `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — [` ReplyWarning `](#output-json-schema-type-replywarning)

### Referenced types

#### Output JSON Schema type BrokenFeature

` object `

A feature a move broke, which worked before.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string ` | Yes | Why it fails now. |  |
| ` feature ` | ` string ` | Yes | The feature's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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
    "BrokenFeature": {
      "description": "A feature a move broke, which worked before.",
      "properties": {
        "error": {
          "description": "Why it fails now.",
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
  "description": "What `timeline.reorder_many` returns.",
  "properties": {
    "broken": {
      "description": "With `allow_errors`: the features the move broke; empty when it broke none. Absent\notherwise.",
      "items": {
        "$ref": "#/$defs/BrokenFeature"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "features": {
      "description": "The features moved, by id, in the order they now have.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "position": {
      "description": "The slot asked for, or the one `after` or `before` named, at most the number of features\nthe timeline holds.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "warnings": {
      "description": "The features whose warning the move gave, changed or ended, such as a joined wall left\nfloating. The entries that are a text are about the design: a body kept as it was saved, or the\npieces of a body to check. Absent when there is nothing to say.",
      "items": {
        "$ref": "#/$defs/ReplyWarning"
      },
      "type": "array"
    }
  },
  "required": [
    "features",
    "position"
  ],
  "title": "TimelineReorderedMany",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
features: [id|name], position: insertion slot in the current history | after: id|name | before: id|name (exactly one; a feature not in `features`, found in the timeline as it is when the command runs); selected features keep their relative order; active?: bool (as timeline.reorder's); refused when a feature that worked would fail, unless allow_errors?: bool (default false): then made, and broken: [{feature, error}] lists the features it broke → warnings?: [{feature, warning}] (the features whose warning the move gave, changed or ended: the warning now, null when it ended)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "reorder",
  "id": "timeline.reorder_many",
  "label": "Reorder Features",
  "panel": "",
  "params": "features: [id|name], position: insertion slot in the current history | after: id|name | before: id|name (exactly one; a feature not in `features`, found in the timeline as it is when the command runs); selected features keep their relative order; active?: bool (as timeline.reorder's); refused when a feature that worked would fail, unless allow_errors?: bool (default false): then made, and broken: [{feature, error}] lists the features it broke → warnings?: [{feature, warning}] (the features whose warning the move gave, changed or ended: the warning now, null when it ended)",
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
| 0.77.0 (current) | unchanged | unchanged |
| 0.76.0 | metadata changed | output: modified |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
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
