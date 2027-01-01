{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "reconstruct_point_cloud",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/reconstruct_point_cloud.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/reconstruct_point_cloud.json)

Point clouds \> Reconstruct a mesh from a point cloud

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/reconstruct_point_cloud.json)

## Native command JSON Schema

Builds a closed mesh of a point cloud (normals estimated, a signed distance from their tangent planes meshed) as a new mesh body in the cloud's component. Its reference: model\_reference \{"command": "reconstruct\_point\_cloud"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "reconstruct_point_cloud" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The point cloud by its name (PointCloud1; point\_clouds query) | minLength: ` 1 ` |
| ` detail ` | ` integer ` | No | Cubes of the grid along the cloud's longest side | default: ` 64 `; minimum: ` 8 `; maximum: ` 256 ` |
| ` neighbors ` | ` integer ` | No | The nearest points a normal is estimated of | default: ` 12 `; minimum: ` 3 `; maximum: ` 100 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "reconstruct_point_cloud",
    "detail": 64,
    "name": "PointCloud1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Builds a closed mesh of a point cloud (normals estimated, a signed distance from their tangent planes meshed) as a new mesh body in the cloud's component. Its reference: model_reference {\"command\": \"reconstruct_point_cloud\"}.",
  "examples": [
    {
      "cmd": "reconstruct_point_cloud",
      "detail": 64,
      "name": "PointCloud1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "reconstruct_point_cloud"
    },
    "detail": {
      "default": 64,
      "description": "Cubes of the grid along the cloud's longest side",
      "maximum": 256,
      "minimum": 8,
      "type": "integer"
    },
    "name": {
      "description": "The point cloud by its name (PointCloud1; point_clouds query)",
      "minLength": 1,
      "type": "string"
    },
    "neighbors": {
      "default": 12,
      "description": "The nearest points a normal is estimated of",
      "maximum": 100,
      "minimum": 3,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "reconstruct_point_cloud",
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

Point clouds > Reconstruct a mesh from a point cloud

| Command | Fields | Result |
|---|---|---|
| `reconstruct_point_cloud` | `name`, `detail` (64, 8 to 256), `neighbors` (12, 3 to 100) | `feature`, `body`, `body_name`, `points` (used), `vertices`, `triangles`, `cell_mm`, `shells`, `dropped_shells` (away from the points), `small_shells` (bubbles under four cubes across), `closed` (every edge shared by two triangles, once each way), `volume_mm3`, `mean_deviation_mm` and `max_deviation_mm` (the cloud's points' distances from the mesh, of at most 20 000). Undo step `Reconstruct PointCloud1` |
