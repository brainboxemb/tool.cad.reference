{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "timeline.ungroup",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/timeline.ungroup.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/timeline.ungroup.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/timeline.ungroup.json)

## Input JSON Schema

Remove timeline folders. The features, joints and folders in them stay in the timeline, and go up to the folder that held the removed one, or to the top level. Give \`groups\`, or \`group\` for one. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` group ` | [` FolderId `](#input-json-schema-type-folderid) | No | One folder to remove, by id. Ignored when \`groups\` is given; \`null\` is refused. |  |
| ` groups ` | [` FoldersToRemove `](#input-json-schema-type-folderstoremove) | No | Folders to remove, by id: 1 to 10000. \`null\` is refused. |  |


### Referenced types

#### Input JSON Schema type FolderId

` integer `

A timeline folder, by id. minimum: ` 0 `


#### Input JSON Schema type FoldersToRemove

` array ` of (` integer `)

Timeline folders, by id. minItems: ` 1 `; maxItems: ` 10000 `

- ` Array item ` — ` integer `: minimum: ` 0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "FolderId": {
      "description": "A timeline folder, by id.",
      "minimum": 0,
      "type": "integer"
    },
    "FoldersToRemove": {
      "description": "Timeline folders, by id.",
      "items": {
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 10000,
      "minItems": 1,
      "type": "array"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "group"
      ]
    },
    {
      "required": [
        "groups"
      ]
    }
  ],
  "description": "Remove timeline folders. The features, joints and folders in them stay in the timeline, and go up to the folder that held the removed one, or to the top level. Give `groups`, or `group` for one. One undo step.",
  "properties": {
    "group": {
      "$ref": "#/$defs/FolderId",
      "description": "One folder to remove, by id. Ignored when `groups` is given; `null` is refused."
    },
    "groups": {
      "$ref": "#/$defs/FoldersToRemove",
      "description": "Folders to remove, by id: 1 to 10000. `null` is refused."
    }
  },
  "title": "TimelineUngroupParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`timeline.ungroup\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` groups ` | ` array ` of (` integer `) | Yes | The folders removed, by id, each once. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` groups `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `timeline.ungroup` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "groups": {
      "description": "The folders removed, by id, each once.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "groups"
  ],
  "title": "TimelineUngrouped",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
group: id | groups: [ids] (features and joints remain in the timeline)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "folder",
  "id": "timeline.ungroup",
  "label": "Remove Feature Folders",
  "panel": "",
  "params": "group: id | groups: [ids] (features and joints remain in the timeline)",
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
| [0.61.0](../../0.61.0/commands/timeline.ungroup.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/timeline.ungroup.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/timeline.ungroup.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/timeline.ungroup.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/timeline.ungroup.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/timeline.ungroup.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/timeline.ungroup.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/timeline.ungroup.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/timeline.ungroup.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/timeline.ungroup.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/timeline.ungroup.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
