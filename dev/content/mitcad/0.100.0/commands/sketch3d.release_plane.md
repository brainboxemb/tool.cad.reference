{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch3d.release_plane",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch3d.release_plane.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch3d.release_plane.json)

3D sketch commands \> Relations and dimensions of 3D sketches

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch3d.release_plane.json)

## Native command JSON Schema

Frees plane-bound arcs' and circles' normals. Its reference: model\_reference \{"command": "sketch3d.release\_plane"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch3d.release_plane" ` | Yes |  |  |
| ` curves ` | ` array ` of (` string `) | Yes | The curves (c\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Structure: ` curves `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch3d.release_plane",
    "curves": [
      "c4"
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
  "description": "Frees plane-bound arcs' and circles' normals. Its reference: model_reference {\"command\": \"sketch3d.release_plane\"}.",
  "examples": [
    {
      "cmd": "sketch3d.release_plane",
      "curves": [
        "c4"
      ],
      "sketch": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch3d.release_plane"
    },
    "curves": {
      "description": "The curves (c<n>)",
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
    "curves"
  ],
  "title": "sketch3d.release_plane",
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
| `sketch3d.release_plane` | `curves` (plane-bound arcs and circles, as a converted sketch has them) | the normal starts along its axis and is free from then on; `Release Plane` |

### 3D sketch commands > Planar sketch to 3D sketch

| Planar | 3D sketch |
|---|---|
| point `(x, y)` | point `(x, y, 0)` |
| line | line; a centre line becomes a construction line |
| arc, circle | arc or circle whose normal is bound to +Z (`plane`; `sketch3d.release_plane` frees it) |
| ellipse, elliptical arc, text | plane-bound ellipse, elliptical arc, text |
| spline (control-point or fit-point, open or closed) | spline of the same kind, degree, weights and knots; an own tangent at an open spline's start or end a `free` end with that tangent |
| coincidence of two points | 3D coincidence (`coincident`) |
| a fixed point or curve | in-plane fix (`in_plane_fixed`: its x and y) |
| every other constraint and dimension | in-plane relation or dimension (`in_plane`), evaluated on the x and y of its points, with its id, value, expression and driving state (a Symmetry about a point too: the pairs stay a half turn apart about the centre when the points are dragged) |
| a dimension from a line's or arc's midpoint (`c4:mid`) | the same in-plane dimension from a point held at that midpoint by a `midpoint` relation ([below](#dimensions-from-a-midpoint-in-a-conversion)) |
