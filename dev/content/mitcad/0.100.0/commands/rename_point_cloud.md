{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "rename_point_cloud",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/rename_point_cloud.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/rename_point_cloud.json)

Point clouds

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/rename_point_cloud.json)

## Native command JSON Schema

Renames a point cloud; its deviations follow it. Its reference: model\_reference \{"command": "rename\_point\_cloud"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "rename_point_cloud" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The point cloud by its name (PointCloud1; point\_clouds query) | minLength: ` 1 ` |
| ` new_name ` | ` string ` | Yes | Its new name | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "rename_point_cloud",
    "name": "PointCloud1",
    "new_name": "Scan"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renames a point cloud; its deviations follow it. Its reference: model_reference {\"command\": \"rename_point_cloud\"}.",
  "examples": [
    {
      "cmd": "rename_point_cloud",
      "name": "PointCloud1",
      "new_name": "Scan"
    }
  ],
  "properties": {
    "cmd": {
      "const": "rename_point_cloud"
    },
    "name": {
      "description": "The point cloud by its name (PointCloud1; point_clouds query)",
      "minLength": 1,
      "type": "string"
    },
    "new_name": {
      "description": "Its new name",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name",
    "new_name"
  ],
  "title": "rename_point_cloud",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Point clouds

| Command | Fields | Result |
|---|---|---|
| `rename_point_cloud` | `name`, `new_name` | `{}`. The deviations of the cloud follow it |
