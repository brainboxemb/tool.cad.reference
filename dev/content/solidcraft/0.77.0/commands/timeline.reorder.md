{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "timeline.reorder",
  "type": "reference",
  "url": "/solidcraft/0.77.0/commands/timeline.reorder.html"
}

[Registry JSON](../../../../solidcraft/0.77.0/commands/timeline.reorder.json) · [Exact engine.describe JSON](../../../../solidcraft/0.77.0/describe/timeline.reorder.json)

## Input JSON Schema

Move one feature to another place in the timeline. Refused when a feature that worked would fail, unless \`allow\_errors\` is true. A feature in a timeline folder must stay next to the others of its folder.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | [` FeatureRef `](#input-json-schema-type-featureref) | Yes | The feature to move, by id or name. |  |
| ` active ` | ` boolean \| null ` | No | True: the feature ends up before the history marker. False: behind it. Other features keep their state. Default: the marker stays where it is. \`null\` is read as absent. |  |
| ` after ` | [` FeatureRef `](#input-json-schema-type-featureref) | No | The feature goes right after this other feature, by id or name, found in the timeline as it is when the command runs. |  |
| ` allow_errors ` | ` boolean \| null ` | No | True: make the move even when it breaks features that worked; they are listed in \`broken\`. Default: false, the move is refused. \`null\` is read as absent. Anything but true, false or \`null\` is refused, except when \`allow\_errors\` is not read: when the feature is already at \`position\` (and \`active\` is not given) nothing is moved, and a move that would break a timeline folder is refused first. |  |
| ` before ` | [` FeatureRef `](#input-json-schema-type-featureref) | No | The feature goes right before this other feature, as \`after\` reads it. |  |
| ` position ` | [` SlotNumber `](#input-json-schema-type-slotnumber) | No | Its new index in the timeline, from 0. A number below 0 is 0, a fraction is cut to a whole number, and a number past the end is the last slot (the reply's \`note\` says so). Give exactly one of \`position\`, \`after\` and \`before\`. |  |


### Referenced types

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
  "description": "Move one feature to another place in the timeline. Refused when a feature that worked would\nfail, unless `allow_errors` is true. A feature in a timeline folder must stay next to the\nothers of its folder.",
  "properties": {
    "active": {
      "description": "True: the feature ends up before the history marker. False: behind it. Other features keep\ntheir state. Default: the marker stays where it is. `null` is read as absent.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "after": {
      "$ref": "#/$defs/FeatureRef",
      "description": "The feature goes right after this other feature, by id or name, found in the timeline as\nit is when the command runs."
    },
    "allow_errors": {
      "description": "True: make the move even when it breaks features that worked; they are listed in `broken`.\nDefault: false, the move is refused. `null` is read as absent. Anything but true, false\nor `null` is refused, except when `allow_errors` is not read: when the feature is already\nat `position` (and `active` is not given) nothing is moved, and a move that would break a\ntimeline folder is refused first.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "before": {
      "$ref": "#/$defs/FeatureRef",
      "description": "The feature goes right before this other feature, as `after` reads it."
    },
    "feature": {
      "$ref": "#/$defs/FeatureRef",
      "description": "The feature to move, by id or name."
    },
    "position": {
      "$ref": "#/$defs/SlotNumber",
      "description": "Its new index in the timeline, from 0. A number below 0 is 0, a fraction is cut to a whole\nnumber, and a number past the end is the last slot (the reply's `note` says so). Give\nexactly one of `position`, `after` and `before`."
    }
  },
  "required": [
    "feature"
  ],
  "title": "TimelineReorderParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`timeline.reorder\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | ` integer ` | Yes | The feature, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` from ` | ` integer ` | Yes | Its index before. | minimum: ` 0 `; format: ` "uint" ` |
| ` moved ` | ` boolean ` | Yes | Whether it changed place. |  |
| ` position ` | ` integer ` | Yes | Its index now. | minimum: ` 0 `; format: ` "uint" ` |
| ` broken ` | ` array \| null ` | No | With \`allow\_errors\`: the features the move broke; empty when it broke none. Absent otherwise. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | Why nothing moved, or that a position past the end meant the last slot. Absent when there is nothing to say. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warnings ` | ` array ` of ([` ReplyWarning `](#output-json-schema-type-replywarning)) | No | The features whose warning the move gave, changed or ended, such as a joined wall left floating. The entries that are a text are about the design: a body kept as it was saved, or the pieces of a body to check. Absent when there is nothing to say. |  |


### Structure: ` broken `

- ` Array item ` — [` BrokenFeature `](#output-json-schema-type-brokenfeature)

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
  "description": "What `timeline.reorder` returns.",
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
    "feature": {
      "description": "The feature, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "from": {
      "description": "Its index before.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "moved": {
      "description": "Whether it changed place.",
      "type": "boolean"
    },
    "note": {
      "description": "Why nothing moved, or that a position past the end meant the last slot. Absent when there\nis nothing to say.",
      "type": [
        "string",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "position": {
      "description": "Its index now.",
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
    "feature",
    "position",
    "from",
    "moved"
  ],
  "title": "TimelineReordered",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
feature: id|name, position: its new index | after: id|name | before: id|name (exactly one; another feature, found in the timeline as it is when the command runs), active?: bool (true = it ends up before the history marker, false = behind it; other features keep their state); refused when a feature that worked would fail, unless allow_errors?: bool (default false): then made, and broken: [{feature, error}] lists the features it broke → feature, position: its index now, from: its index before, moved: bool, note?: why nothing moved, or that a position past the end meant the last slot, warnings?: [{feature, warning}] (the features whose warning the move gave, changed or ended: the warning now, null when it ended)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "reorder",
  "id": "timeline.reorder",
  "label": "Reorder Feature",
  "panel": "",
  "params": "feature: id|name, position: its new index | after: id|name | before: id|name (exactly one; another feature, found in the timeline as it is when the command runs), active?: bool (true = it ends up before the history marker, false = behind it; other features keep their state); refused when a feature that worked would fail, unless allow_errors?: bool (default false): then made, and broken: [{feature, error}] lists the features it broke → feature, position: its index now, from: its index before, moved: bool, note?: why nothing moved, or that a position past the end meant the last slot, warnings?: [{feature, warning}] (the features whose warning the move gave, changed or ended: the warning now, null when it ended)",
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
| 0.73.0 | metadata changed | input: modified |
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
