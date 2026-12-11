{
  "referenceBackend": "solidcraft",
  "referenceCategory": "pointcloud",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "pointcloud.delete",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/pointcloud.delete.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/pointcloud.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/pointcloud.delete.json)

## Input JSON Schema

Delete a point cloud. Its file is left where it is; only the design forgets the cloud.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cloud ` | [` IdOrName `](#input-json-schema-type-idorname) | Yes | The point cloud, by id or name. |  |


### Referenced types

#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "IdOrName": {
      "description": "A feature's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Delete a point cloud. Its file is left where it is; only the design forgets the cloud.",
  "properties": {
    "cloud": {
      "$ref": "#/$defs/IdOrName",
      "description": "The point cloud, by id or name."
    }
  },
  "required": [
    "cloud"
  ],
  "title": "PointCloudDeleteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`pointcloud.delete\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deleted ` | ` integer ` | Yes | The cloud that was deleted, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `pointcloud.delete` returns.",
  "properties": {
    "deleted": {
      "description": "The cloud that was deleted, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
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
    }
  },
  "required": [
    "deleted"
  ],
  "title": "PointCloudDeleteResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
cloud: id or name → deleted
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "pointcloud.delete",
  "label": "Delete Point Cloud",
  "panel": "",
  "params": "cloud: id or name → deleted",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/pointcloud.delete.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/pointcloud.delete.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/pointcloud.delete.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/pointcloud.delete.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/pointcloud.delete.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/pointcloud.delete.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/pointcloud.delete.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/pointcloud.delete.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/pointcloud.delete.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/pointcloud.delete.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/pointcloud.delete.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
