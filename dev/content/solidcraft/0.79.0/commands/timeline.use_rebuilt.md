{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "timeline.use_rebuilt",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/timeline.use_rebuilt.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/timeline.use_rebuilt.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/timeline.use_rebuilt.json)

## Input JSON Schema

Show bodies kept as they were saved as this version of SolidCraft rebuilds them. When a design opens and a body comes out differently from the saved one, the saved one is kept by two features (\`Remove \<body\>\` and \`\<body\> Saved Model\`), and edits of earlier features do not show in it. This deletes the two, as one undo step. A body a join keeps as one because it was saved so becomes the separate bodies its pieces are.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array \| null ` | No | The bodies, by name. Every body kept as it was saved when absent. | default: ` null `; minItems: ` 1 ` |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Show bodies kept as they were saved as this version of SolidCraft rebuilds them. When a design\nopens and a body comes out differently from the saved one, the saved one is kept by two features\n(`Remove <body>` and `<body> Saved Model`), and edits of earlier features do not show in it. This\ndeletes the two, as one undo step. A body a join keeps as one because it was saved so becomes\nthe separate bodies its pieces are.",
  "properties": {
    "bodies": {
      "default": null,
      "description": "The bodies, by name. Every body kept as it was saved when absent.",
      "items": {
        "type": "string"
      },
      "minItems": 1,
      "type": [
        "array",
        "null"
      ]
    }
  },
  "title": "TimelineUseRebuiltParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`timeline.use\_rebuilt\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | The bodies shown as rebuilt now. |  |
| ` deleted ` | ` array ` of (` integer `) | Yes | The features that kept them as they were saved, deleted, by id. |  |
| ` failing ` | ` array \| null ` | No | Later features that worked before and fail now. Absent when there are none. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` no_longer_built ` | ` array ` of (` string `) | No | Saved bodies taken away with them, since the design no longer builds these. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` still_saved ` | ` array ` of (` string `) | No | Bodies that are still kept as they were saved. |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` deleted `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` failing `

- ` Array item ` — [` FailingFeature `](#output-json-schema-type-failingfeature)

### Structure: ` no_longer_built `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` still_saved `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type FailingFeature

` object `

A feature that worked before a change and now fails to build.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string ` | Yes | Why it fails. |  |
| ` feature ` | ` string ` | Yes | The feature's name. |  |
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `timeline.use_rebuilt` returns.",
  "properties": {
    "bodies": {
      "description": "The bodies shown as rebuilt now.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "deleted": {
      "description": "The features that kept them as they were saved, deleted, by id.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "failing": {
      "description": "Later features that worked before and fail now. Absent when there are none.",
      "items": {
        "$ref": "#/$defs/FailingFeature"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "no_longer_built": {
      "description": "Saved bodies taken away with them, since the design no longer builds these.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "still_saved": {
      "description": "Bodies that are still kept as they were saved.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "bodies",
    "deleted"
  ],
  "title": "TimelineUseRebuiltResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
bodies?: [names of bodies kept as they were saved] (default: every one) → bodies: the bodies shown as rebuilt now; no_longer_built?: saved bodies this version no longer builds, taken away with them (all of them when `bodies` is not given, else those lying wholly in a rebuilt body); still_saved?: bodies still kept as they were saved; deleted: the features that kept them as saved, by id; failing?: [{feature, error}] (later features that worked and now fail). When a design opens and a body comes out differently from the saved one, the saved one is kept by two features (Remove <body>, <body> Saved Model), and edits of earlier features do not show in it. This deletes the two, in one undo step. A body a join keeps as one because it was saved so, though its pieces only touch, is one of these bodies too: its pieces become separate bodies and no feature is deleted
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "compute",
  "id": "timeline.use_rebuilt",
  "label": "Use Rebuilt Body",
  "panel": "",
  "params": "bodies?: [names of bodies kept as they were saved] (default: every one) → bodies: the bodies shown as rebuilt now; no_longer_built?: saved bodies this version no longer builds, taken away with them (all of them when `bodies` is not given, else those lying wholly in a rebuilt body); still_saved?: bodies still kept as they were saved; deleted: the features that kept them as saved, by id; failing?: [{feature, error}] (later features that worked and now fail). When a design opens and a body comes out differently from the saved one, the saved one is kept by two features (Remove <body>, <body> Saved Model), and edits of earlier features do not show in it. This deletes the two, in one undo step. A body a join keeps as one because it was saved so, though its pieces only touch, is one of these bodies too: its pieces become separate bodies and no feature is deleted",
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
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
