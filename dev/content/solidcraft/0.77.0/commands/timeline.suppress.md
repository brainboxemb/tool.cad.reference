{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "timeline.suppress",
  "type": "reference",
  "url": "/solidcraft/0.77.0/commands/timeline.suppress.html"
}

[Registry JSON](../../../../solidcraft/0.77.0/commands/timeline.suppress.json) · [Exact engine.describe JSON](../../../../solidcraft/0.77.0/describe/timeline.suppress.json)

## Input JSON Schema

Suppress features (and the joints of the folders given), or bring them back, as one undo step. A suppressed feature is skipped when the design is built. Give at least one of \`feature\`, \`features\` and \`groups\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | [` FeatureRef `](#input-json-schema-type-featureref) \| ` null ` | No | One feature, by id or name. \`null\` is read as absent. |  |
| ` features ` | [` FeatureSelection `](#input-json-schema-type-featureselection) \| ` null ` | No | Features, by id or name: one, or a list. \`null\` is read as absent. |  |
| ` groups ` | [` FolderIds `](#input-json-schema-type-folderids) | No | Timeline folders, by id: every feature and joint in them and in their nested folders. With no \`feature\` or \`features\`, only those. \`null\` is refused. |  |
| ` suppressed ` | ` boolean \| null ` | No | True to suppress, false to bring back. Default: toggle: all of them are suppressed unless all already are, then all are brought back. \`null\` is read as absent. |  |


### Structure: ` feature `

- ` anyOf 1 ` — [` FeatureRef `](#input-json-schema-type-featureref)
- ` anyOf 2 ` — ` null `

### Structure: ` features `

- ` anyOf 1 ` — [` FeatureSelection `](#input-json-schema-type-featureselection)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type FeatureRef

` integer \| string `

A feature by id (a whole number) or by name. minimum: ` 0 `


#### Input JSON Schema type FeatureSelection

[` FeatureRef `](#input-json-schema-type-featureref) \| ` array ` of ([` FeatureRef `](#input-json-schema-type-featureref))

One feature, or a list of features, by id or name.

- ` anyOf 1 ` — [` FeatureRef `](#input-json-schema-type-featureref)
- ` anyOf 2 ` — ` array ` of ([` FeatureRef `](#input-json-schema-type-featureref)): maxItems: ` 10000 `
    - ` Array item ` — [` FeatureRef `](#input-json-schema-type-featureref)

#### Input JSON Schema type FolderIds

` array ` of (` integer `)

Timeline folder ids. maxItems: ` 10000 `

- ` Array item ` — ` integer `: minimum: ` 0 `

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
    "FeatureSelection": {
      "anyOf": [
        {
          "$ref": "#/$defs/FeatureRef"
        },
        {
          "items": {
            "$ref": "#/$defs/FeatureRef"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "One feature, or a list of features, by id or name."
    },
    "FolderIds": {
      "description": "Timeline folder ids.",
      "items": {
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 10000,
      "type": "array"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "feature"
      ]
    },
    {
      "required": [
        "features"
      ]
    },
    {
      "required": [
        "groups"
      ]
    }
  ],
  "description": "Suppress features (and the joints of the folders given), or bring them back, as one undo\nstep. A suppressed feature is skipped when the design is built. Give at least one of\n`feature`, `features` and `groups`.",
  "properties": {
    "feature": {
      "anyOf": [
        {
          "$ref": "#/$defs/FeatureRef"
        },
        {
          "type": "null"
        }
      ],
      "description": "One feature, by id or name. `null` is read as absent."
    },
    "features": {
      "anyOf": [
        {
          "$ref": "#/$defs/FeatureSelection"
        },
        {
          "type": "null"
        }
      ],
      "description": "Features, by id or name: one, or a list. `null` is read as absent."
    },
    "groups": {
      "$ref": "#/$defs/FolderIds",
      "description": "Timeline folders, by id: every feature and joint in them and in their nested folders. With\nno `feature` or `features`, only those. `null` is refused."
    },
    "suppressed": {
      "description": "True to suppress, false to bring back. Default: toggle: all of them are suppressed unless\nall already are, then all are brought back. `null` is read as absent.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "TimelineSuppressParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`timeline.suppress\` returns: one feature given alone is named by \`feature\`; folders add \`joints\` and \`groups\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` failing ` | ` array ` of ([` FailingFeature `](#output-json-schema-type-failingfeature)) | No | Features that worked before the change and now fail. Absent when there are none. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warnings ` | ` array ` of ([` ReplyWarning `](#output-json-schema-type-replywarning)) | No | The features whose warning the change gave, changed or ended, such as a joined wall left floating. The entries that are a text are about the design: a body kept as it was saved, or the pieces of a body to check. Absent when there is nothing to say. |  |


### Structure: ` failing `

- ` Array item ` — [` FailingFeature `](#output-json-schema-type-failingfeature)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — [` ReplyWarning `](#output-json-schema-type-replywarning)

### Referenced types

#### Output JSON Schema type FailingFeature

` object `

A feature that worked before a change and now fails to build.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string ` | Yes | Why it fails. |  |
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
      "description": "One feature, given as `feature`.",
      "properties": {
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
        "suppressed": {
          "description": "Whether it is suppressed now.",
          "type": "boolean"
        }
      },
      "required": [
        "feature",
        "suppressed"
      ],
      "type": "object"
    },
    {
      "description": "Features: `features` was given (not `null`), or more than one feature came out of the\ncall, and no folders were given.",
      "properties": {
        "features": {
          "description": "The features changed, by id.",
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
        "suppressed": {
          "description": "Whether they are suppressed now.",
          "type": "boolean"
        }
      },
      "required": [
        "features",
        "suppressed"
      ],
      "type": "object"
    },
    {
      "description": "Timeline folders were given.",
      "properties": {
        "features": {
          "description": "The features changed, by id: those given and those of the folders.",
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
        "groups": {
          "description": "The folders given, by id.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "joints": {
          "description": "The joints changed, by id.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "suppressed": {
          "description": "Whether they are suppressed now.",
          "type": "boolean"
        }
      },
      "required": [
        "features",
        "joints",
        "groups",
        "suppressed"
      ],
      "type": "object"
    }
  ],
  "description": "What `timeline.suppress` returns: one feature given alone is named by `feature`; folders add\n`joints` and `groups`.",
  "properties": {
    "failing": {
      "description": "Features that worked before the change and now fail. Absent when there are none.",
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
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "warnings": {
      "description": "The features whose warning the change gave, changed or ended, such as a joined wall left\nfloating. The entries that are a text are about the design: a body kept as it was saved, or the\npieces of a body to check. Absent when there is nothing to say.",
      "items": {
        "$ref": "#/$defs/ReplyWarning"
      },
      "type": "array"
    }
  },
  "title": "TimelineSuppressResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
feature: id|name | features: [id|name] | groups: [timeline folder ids] (every feature and joint in those folders and their nested folders; one undo step), suppressed?: bool (default toggles: features and joints are all suppressed unless all of them already are, then all are unsuppressed) → feature: id (or features: [ids]; groups: [ids] and joints: [ids] when groups are given), suppressed, failing?: [{feature, error}] lists features that worked before the change and now fail, warnings?: [{feature, warning}] (the features whose warning the change gave, changed or ended: the warning now, null when it ended)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "suppress",
  "id": "timeline.suppress",
  "label": "Suppress Feature",
  "panel": "",
  "params": "feature: id|name | features: [id|name] | groups: [timeline folder ids] (every feature and joint in those folders and their nested folders; one undo step), suppressed?: bool (default toggles: features and joints are all suppressed unless all of them already are, then all are unsuppressed) → feature: id (or features: [ids]; groups: [ids] and joints: [ids] when groups are given), suppressed, failing?: [{feature, error}] lists features that worked before the change and now fail, warnings?: [{feature, warning}] (the features whose warning the change gave, changed or ended: the warning now, null when it ended)",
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
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | metadata changed | output: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
