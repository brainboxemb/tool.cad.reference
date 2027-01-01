{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "make_simulation_topology_body",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/make_simulation_topology_body.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/make_simulation_topology_body.json)

Topology studies

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/make_simulation_topology_body.json)

## Native command JSON Schema

Makes a topology optimization's shape a solid body of the design: its current results' densities as a surface at the threshold, smoothed, added as a mesh body and converted to a solid (Convert Mesh, Faceted solid), which hides the mesh body. One undo step. Result: mesh\_feature, feature, body, body\_name, triangles, volume, dropped. Its reference: model\_reference \{"command": "make\_simulation\_topology\_body"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "make_simulation_topology_body" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The topology optimization |  |
| ` smoothing ` | ` integer ` | No | Smoothing steps; the study's when left out | minimum: ` 0 `; maximum: ` 200 ` |
| ` threshold ` | ` number ` | No | The density of the shape's surface (0 to 1); the study's when left out |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "make_simulation_topology_body",
    "name": "Bracket"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Makes a topology optimization's shape a solid body of the design: its current results' densities as a surface at the threshold, smoothed, added as a mesh body and converted to a solid (Convert Mesh, Faceted solid), which hides the mesh body. One undo step. Result: mesh_feature, feature, body, body_name, triangles, volume, dropped. Its reference: model_reference {\"command\": \"make_simulation_topology_body\"}.",
  "examples": [
    {
      "cmd": "make_simulation_topology_body",
      "name": "Bracket"
    }
  ],
  "properties": {
    "cmd": {
      "const": "make_simulation_topology_body"
    },
    "name": {
      "description": "The topology optimization",
      "type": "string"
    },
    "smoothing": {
      "description": "Smoothing steps; the study's when left out",
      "maximum": 200,
      "minimum": 0,
      "type": "integer"
    },
    "threshold": {
      "description": "The density of the shape's surface (0 to 1); the study's when left out",
      "type": "number"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "make_simulation_topology_body",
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

Topology studies

| Command | Fields | Result |
|---|---|---|
| `make_simulation_topology_body` | `name` (the study), `threshold`, `smoothing` (the study's when left out) | `mesh_feature`, `feature`, `body`, `body_name`, `triangles`, `volume`, `dropped`; undo step `Make Body from Arm` |

## Topology studies

`make_simulation_topology_body` takes the study's current results' shape,
adds it as a mesh body (a base feature `Arm Shape`, body `Arm Mesh`) and
converts it to a solid with Convert Mesh's Faceted solid
(feature `Arm Body`, vertices welded within a thousandth of a voxel), which
hides the mesh body; both in one undo step. Refused in words without
current results, with no material above the threshold, or when the
conversion fails; then, and when it is cancelled, the design, Undo and Redo
are as before the command.

## Simulation: the lightest shape and print

Limits: it finds a light structure, not a proven least one; the analysis is
linear; the loads and the factor are only as good as what is given. A shape
made a body with `make_simulation_topology_body` can then be given a print
strength study.
