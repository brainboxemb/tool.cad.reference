{
  "referenceBackend": "solidcraft",
  "referenceCategory": "body",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "body.remove_history",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/body.remove_history.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/body.remove_history.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/body.remove_history.json)

## Input JSON Schema

Remove a body's history (#18698): the features that built only this body go, and a base feature holds its B-rep as it is. Features that also build other bodies stay. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body (its name). |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Remove a body's history (#18698): the features that built only this body go, and a base\nfeature holds its B-rep as it is. Features that also build other bodies stay. One undo step.",
  "properties": {
    "body": {
      "description": "The body (its name).",
      "type": "string"
    }
  },
  "required": [
    "body"
  ],
  "title": "RemoveHistoryParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`body.remove\_history\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` broken ` | ` array ` of ([` RemoveHistoryBroken `](#output-json-schema-type-removehistorybroken)) | Yes | Features that worked before and now fail: a reference the base feature's faces do not keep. |  |
| ` edges ` | ` integer ` | Yes | The body's edges after (the same as before). | minimum: ` 0 `; format: ` "uint" ` |
| ` faces ` | ` integer ` | Yes | The body's faces after (the same as before). | minimum: ` 0 `; format: ` "uint" ` |
| ` feature ` | ` integer ` | Yes | The base feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` kept ` | ` array ` of (` string `) | Yes | Features that built this body and stay, because they also build or change other bodies. |  |
| ` name ` | ` string ` | Yes | The base feature's name. |  |
| ` removed ` | ` array ` of (` string `) | Yes | The features that went: those that built only this body, and the sketches only they used. |  |
| ` vertices ` | ` integer ` | Yes | The body's vertices after (the same as before). | minimum: ` 0 `; format: ` "uint" ` |
| ` volume_after ` | ` number ` | Yes | The body's volume after, in mm³ (the same as before, within the kernel's accuracy). | format: ` "double" ` |
| ` volume_before ` | ` number ` | Yes | The body's volume before, in mm³. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` notes ` | ` array ` of (` string `) | No | References to the body's faces (sketch attachments, face appearances, print faces) that could not move to the base feature's faces, each with why. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` remove ` | ` string \| null ` | No | The Remove feature added before the base when kept features still build the body. |  |


### Structure: ` broken `

- ` Array item ` — [` RemoveHistoryBroken `](#output-json-schema-type-removehistorybroken)

### Structure: ` kept `

- ` Array item ` — ` string `

### Structure: ` notes `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` removed `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type RemoveHistoryBroken

` object `

A feature that worked before Remove History and fails after it, with why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string ` | Yes | Why it fails now. |  |
| ` feature ` | ` string ` | Yes | The feature's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "RemoveHistoryBroken": {
      "description": "A feature that worked before Remove History and fails after it, with why.",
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `body.remove_history` returns.",
  "properties": {
    "broken": {
      "description": "Features that worked before and now fail: a reference the base feature's faces do not keep.",
      "items": {
        "$ref": "#/$defs/RemoveHistoryBroken"
      },
      "type": "array"
    },
    "edges": {
      "description": "The body's edges after (the same as before).",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "faces": {
      "description": "The body's faces after (the same as before).",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "feature": {
      "description": "The base feature's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "kept": {
      "description": "Features that built this body and stay, because they also build or change other bodies.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "name": {
      "description": "The base feature's name.",
      "type": "string"
    },
    "notes": {
      "description": "References to the body's faces (sketch attachments, face appearances, print faces) that\ncould not move to the base feature's faces, each with why.",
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
    "remove": {
      "description": "The Remove feature added before the base when kept features still build the body.",
      "type": [
        "string",
        "null"
      ]
    },
    "removed": {
      "description": "The features that went: those that built only this body, and the sketches only they used.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "vertices": {
      "description": "The body's vertices after (the same as before).",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "volume_after": {
      "description": "The body's volume after, in mm³ (the same as before, within the kernel's accuracy).",
      "format": "double",
      "type": "number"
    },
    "volume_before": {
      "description": "The body's volume before, in mm³.",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "feature",
    "name",
    "removed",
    "kept",
    "faces",
    "edges",
    "vertices",
    "volume_before",
    "volume_after",
    "broken"
  ],
  "title": "RemoveHistoryResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body: its name → feature, name: the base feature that now holds the body's B-rep; removed: [the features that went: those that built only this body, and the sketches only they used]; kept: [features that built this body and also build or change other bodies, so they stay]; remove?: the Remove feature added before the base when kept features still build the body; faces, edges, vertices, volume_before, volume_after: the body before and after; broken: [{feature, error}] (features that worked and now fail); notes?: [references to the body's faces that could not move to the base feature's]. One undo step; refused, with why, when nothing can be removed
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "body",
  "id": "body.remove_history",
  "label": "Remove History",
  "panel": "",
  "params": "body: its name → feature, name: the base feature that now holds the body's B-rep; removed: [the features that went: those that built only this body, and the sketches only they used]; kept: [features that built this body and also build or change other bodies, so they stay]; remove?: the Remove feature added before the base when kept features still build the body; faces, edges, vertices, volume_before, volume_after: the body before and after; broken: [{feature, error}] (features that worked and now fail); notes?: [references to the body's faces that could not move to the base feature's]. One undo step; refused, with why, when nothing can be removed",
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
| [0.61.0](../../0.61.0/commands/body.remove_history.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/body.remove_history.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/body.remove_history.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/body.remove_history.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/body.remove_history.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/body.remove_history.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/body.remove_history.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
