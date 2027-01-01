{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_point_cloud_visible",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_point_cloud_visible.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_point_cloud_visible.json)

Point clouds

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_point_cloud_visible.json)

## Native command JSON Schema

Shows or hides a point cloud. Its reference: model\_reference \{"command": "set\_point\_cloud\_visible"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_point_cloud_visible" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The point cloud by its name (PointCloud1; point\_clouds query) | minLength: ` 1 ` |
| ` visible ` | ` boolean ` | Yes |  |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_point_cloud_visible",
    "name": "PointCloud1",
    "visible": false
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Shows or hides a point cloud. Its reference: model_reference {\"command\": \"set_point_cloud_visible\"}.",
  "examples": [
    {
      "cmd": "set_point_cloud_visible",
      "name": "PointCloud1",
      "visible": false
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_point_cloud_visible"
    },
    "name": {
      "description": "The point cloud by its name (PointCloud1; point_clouds query)",
      "minLength": 1,
      "type": "string"
    },
    "visible": {
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "name",
    "visible"
  ],
  "title": "set_point_cloud_visible",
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
| `set_point_cloud_visible` | `name`, `visible` | `{}`. Undo step `Show …`/`Hide …` |
