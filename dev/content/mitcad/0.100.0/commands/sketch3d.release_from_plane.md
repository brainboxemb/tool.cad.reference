{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch3d.release_from_plane",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch3d.release_from_plane.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch3d.release_from_plane.json)

3D sketch commands \> Relations and dimensions of 3D sketches

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch3d.release_from_plane.json)

## Native command JSON Schema

Takes points out of the On Sketch Plane relation. Its reference: model\_reference \{"command": "sketch3d.release\_from\_plane"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch3d.release_from_plane" ` | Yes |  |  |
| ` points ` | ` array ` of (` string `) | Yes | The points (p\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Structure: ` points `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch3d.release_from_plane",
    "points": [
      "p2"
    ],
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Takes points out of the On Sketch Plane relation. Its reference: model_reference {\"command\": \"sketch3d.release_from_plane\"}.",
  "examples": [
    {
      "cmd": "sketch3d.release_from_plane",
      "points": [
        "p2"
      ],
      "sketch": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch3d.release_from_plane"
    },
    "points": {
      "description": "The points (p<n>)",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sketch": {
      "description": "The 3D sketch (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "points"
  ],
  "title": "sketch3d.release_from_plane",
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

3D sketch commands > Relations and dimensions of 3D sketches

| Command | Fields | Result |
|---|---|---|
| `sketch3d.release_from_plane` | `points` | their elevation groups (coincident points, a plane-bound curve's points) leave the On Sketch Plane relation, which goes when it is empty; `released`: the representatives taken out; `Release from Plane` |

### 3D sketch commands > Planar sketch to 3D sketch

One `on_sketch_plane` relation keeps the geometry in the sketch plane: it
lists the lowest id of each group of points whose elevations are tied
(by coincidences and plane-bound curves), so a fully constrained planar
sketch stays fully constrained (`dof` 0) and nothing becomes redundant. A
group that something else holds (an attached point, a point on a projected
curve) is not listed. `sketch3d.release_from_plane` frees a point's group
(DOF +1 per group: its elevation); relations and dimensions added after the
conversion are 3D ones (an in-plane length stays in plane until it is
removed and dimensioned again). The `sketch3d` query then flags in-plane
relations and dimensions (`in_plane`), plane-bound curves (`plane_bound`)
and the points kept on the sketch plane (`on_sketch_plane`).
