{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "place_point_cloud",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/place_point_cloud.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/place_point_cloud.json)

Point clouds

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/place_point_cloud.json)

## Native command JSON Schema

Puts a point cloud into another occurrence's component, its placement kept, and/or back where it came in (reset). Its reference: model\_reference \{"command": "place\_point\_cloud"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "place_point_cloud" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The point cloud by its name (PointCloud1; point\_clouds query) | minLength: ` 1 ` |
| ` occurrence ` | ` string ` | No | The occurrence path from the root (O1/O4); "" for the root |  |
| ` reset ` | ` boolean ` | No | Back where it came in: no placement | default: ` false ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "place_point_cloud",
    "name": "PointCloud1",
    "reset": true
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Puts a point cloud into another occurrence's component, its placement kept, and/or back where it came in (reset). Its reference: model_reference {\"command\": \"place_point_cloud\"}.",
  "examples": [
    {
      "cmd": "place_point_cloud",
      "name": "PointCloud1",
      "reset": true
    }
  ],
  "properties": {
    "cmd": {
      "const": "place_point_cloud"
    },
    "name": {
      "description": "The point cloud by its name (PointCloud1; point_clouds query)",
      "minLength": 1,
      "type": "string"
    },
    "occurrence": {
      "description": "The occurrence path from the root (O1/O4); \"\" for the root",
      "type": "string"
    },
    "reset": {
      "default": false,
      "description": "Back where it came in: no placement",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "place_point_cloud",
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
| `place_point_cloud` | `name`, `occurrence` (another component's occurrence path; `""` the root), `reset` (true: back where it came in, no placement) | `{}` |
