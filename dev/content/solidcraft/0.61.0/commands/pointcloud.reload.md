{
  "referenceBackend": "solidcraft",
  "referenceCategory": "pointcloud",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "pointcloud.reload",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/pointcloud.reload.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/pointcloud.reload.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/pointcloud.reload.json)

## Input JSON Schema

Read a point cloud's file again from where it was inserted. The points, colours, segments, triangles and properties are replaced; the name, placement, units, point size and colouring are kept, and so are the filters on properties the file still has. The file is read under the limit the cloud was inserted with, so a file that grew is thinned only past that limit.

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
  "description": "Read a point cloud's file again from where it was inserted. The points, colours, segments,\ntriangles and properties are replaced; the name, placement, units, point size and colouring\nare kept, and so are the filters on properties the file still has. The file is read under the\nlimit the cloud was inserted with, so a file that grew is thinned only past that limit.",
  "properties": {
    "cloud": {
      "$ref": "#/$defs/IdOrName",
      "description": "The point cloud, by id or name."
    }
  },
  "required": [
    "cloud"
  ],
  "title": "PointCloudReloadParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`pointcloud.reload\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cloud ` | ` integer ` | Yes | The cloud's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` points ` | ` integer ` | Yes | How many points it has now. | minimum: ` 0 `; format: ` "uint" ` |
| ` segments ` | ` integer ` | Yes | How many segments it has now. | minimum: ` 0 `; format: ` "uint" ` |
| ` triangles ` | ` integer ` | Yes | How many triangles it has now. | minimum: ` 0 `; format: ` "uint" ` |
| ` warnings ` | ` array ` of (` string `) | Yes | What could not be read from the file, or was thinned out of it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `pointcloud.reload` returns.",
  "properties": {
    "cloud": {
      "description": "The cloud's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "points": {
      "description": "How many points it has now.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "segments": {
      "description": "How many segments it has now.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "triangles": {
      "description": "How many triangles it has now.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "warnings": {
      "description": "What could not be read from the file, or was thinned out of it.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "cloud",
    "points",
    "segments",
    "triangles",
    "warnings"
  ],
  "title": "PointCloudReloadResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
cloud: id or name (its file is read again from where it was inserted; name, placement, units, up axis, colouring and the filters on properties it still has are kept; read under the limit it was inserted with, so a file that grew is thinned only past that limit) → cloud, points, segments, triangles, warnings
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "import",
  "id": "pointcloud.reload",
  "label": "Reload Point Cloud",
  "panel": "",
  "params": "cloud: id or name (its file is read again from where it was inserted; name, placement, units, up axis, colouring and the filters on properties it still has are kept; read under the limit it was inserted with, so a file that grew is thinned only past that limit) → cloud, points, segments, triangles, warnings",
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
| [0.57.0](../../0.57.0/commands/pointcloud.reload.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/pointcloud.reload.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/pointcloud.reload.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/pointcloud.reload.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/pointcloud.reload.md) | metadata changed | unchanged |
| [0.50.0](../../0.50.0/commands/pointcloud.reload.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/pointcloud.reload.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/pointcloud.reload.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/pointcloud.reload.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/pointcloud.reload.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/pointcloud.reload.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
