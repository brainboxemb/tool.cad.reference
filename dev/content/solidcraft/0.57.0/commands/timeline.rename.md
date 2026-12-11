{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "timeline.rename",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/timeline.rename.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/timeline.rename.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/timeline.rename.json)

## Input JSON Schema

Rename a feature; references to it (a sketch used by an extrude, a body name in a later feature) follow. A construction plane's name may not be an origin plane's.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | [` FeatureRef `](#input-json-schema-type-featureref) | Yes | The feature, by id or name. |  |
| ` name ` | [` NewName `](#input-json-schema-type-newname) | Yes | The new name. Another feature may not have it. |  |


### Referenced types

#### Input JSON Schema type FeatureRef

` integer \| string `

A feature by id (a whole number) or by name. minimum: ` 0 `


#### Input JSON Schema type NewName

` string `

Text with something in it besides whitespace, at most 128 characters long once the whitespace around it is trimmed. pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `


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
    "NewName": {
      "description": "Text with something in it besides whitespace, at most 128 characters long once the whitespace around it is trimmed.",
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Rename a feature; references to it (a sketch used by an extrude, a body name in a later\nfeature) follow. A construction plane's name may not be an origin plane's.",
  "properties": {
    "feature": {
      "$ref": "#/$defs/FeatureRef",
      "description": "The feature, by id or name."
    },
    "name": {
      "$ref": "#/$defs/NewName",
      "description": "The new name. Another feature may not have it."
    }
  },
  "required": [
    "feature",
    "name"
  ],
  "title": "TimelineRenameParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`timeline.rename\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | ` integer ` | Yes | The feature, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | Its name now, without the whitespace around it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `timeline.rename` returns.",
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
    "name": {
      "description": "Its name now, without the whitespace around it.",
      "type": "string"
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
    "feature",
    "name"
  ],
  "title": "TimelineRenameResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
feature: id|name, name (references to it follow)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "rename",
  "id": "timeline.rename",
  "label": "Rename",
  "panel": "",
  "params": "feature: id|name, name (references to it follow)",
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
| [0.61.0](../../0.61.0/commands/timeline.rename.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/timeline.rename.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/timeline.rename.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/timeline.rename.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/timeline.rename.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/timeline.rename.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/timeline.rename.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/timeline.rename.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/timeline.rename.md) | unchanged | input: modified |
| [0.43.0](../../0.43.0/commands/timeline.rename.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/timeline.rename.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
