{
  "referenceBackend": "solidcraft",
  "referenceCategory": "parameters",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "parameters.group.create",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/parameters.group.create.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/parameters.group.create.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/parameters.group.create.json)

## Input JSON Schema

The name for a new group.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |
| ` id ` | ` integer \| null ` | No | Optional explicit group ID for script replay; omitted for normal creation. | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |
| ` namespace ` | ` boolean \| null ` | No | Explicitly create a root namespace for qualified user names. |  |
| ` parent ` | ` integer \| null ` | No | Parent group ID. Children inherit the parent's kind. | minimum: ` 0 `; format: ` "uint64" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "The name for a new group.",
  "properties": {
    "id": {
      "default": null,
      "description": "Optional explicit group ID for script replay; omitted for normal creation.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "name": {
      "type": "string"
    },
    "namespace": {
      "description": "Explicitly create a root namespace for qualified user names.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "parent": {
      "description": "Parent group ID. Children inherit the parent's kind.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "required": [
    "name"
  ],
  "title": "ParamGroupCreate",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` group ` | [` ParameterGroup `](#output-json-schema-type-parametergroup) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Referenced types

#### Output JSON Schema type ParameterGroup

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` namespace ` | ` boolean ` | No |  |  |
| ` parent ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint64" ` |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ParameterGroup": {
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "type": "string"
        },
        "namespace": {
          "type": "boolean"
        },
        "parent": {
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        }
      },
      "required": [
        "id",
        "name"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "group": {
      "$ref": "#/$defs/ParameterGroup"
    }
  },
  "required": [
    "group"
  ],
  "title": "ParamGroupSaved",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name, optional parent group id, namespace: true for a new root namespace
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "folder",
  "id": "parameters.group.create",
  "label": "New Parameter Group",
  "panel": "",
  "params": "name, optional parent group id, namespace: true for a new root namespace",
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
