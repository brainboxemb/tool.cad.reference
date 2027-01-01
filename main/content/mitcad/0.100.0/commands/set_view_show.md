{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_view_show",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_view_show.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_view_show.json)

Visibility and display \> View › Show of the whole design

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_view_show.json)

## Native command JSON Schema

View \> Show: shows or hides kinds of items whatever their own light bulbs say, in the whole design or, with occurrence, in that occurrence and everything below it (linked components too); a kind left out stays as it is. What an occurrence's kinds hide adds to what the whole design's hide. No light bulb changes; one undo step unless nothing changes. Its reference: model\_reference \{"command": "set\_view\_show"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_view_show" ` | Yes |  |  |
| ` annotations ` | ` boolean ` | No | The design's annotations; the whole design only |  |
| ` axes ` | ` boolean ` | No | Construction axes and coordinate systems |  |
| ` construction ` | ` boolean ` | No | Planes, axes, points and curves together |  |
| ` curves ` | ` boolean ` | No | Intersection Curves and the other curve features |  |
| ` joints ` | ` boolean ` | No | The frames of joints and as-built joints |  |
| ` mesh_bodies ` | ` boolean ` | No | Mesh bodies (also left out of Export's Visible bodies) |  |
| ` occurrence ` | ` string ` | No | An occurrence by its path from the root (O1/O4), name or uid: the kinds in it and below it; the whole design when left out or empty |  |
| ` origins ` | ` boolean ` | No | The design's origin and the joint origins |  |
| ` planar_sketches ` | ` boolean ` | No | Planar sketches |  |
| ` planes ` | ` boolean ` | No | Construction planes |  |
| ` points ` | ` boolean ` | No | Construction points |  |
| ` sketches ` | ` boolean ` | No | Planar and 3D sketches together |  |
| ` sketches_3d ` | ` boolean ` | No | 3D sketches |  |
| ` surface_bodies ` | ` boolean ` | No | Surface bodies (also left out of Export's Visible bodies) |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_view_show",
    "sketches": false
  },
  {
    "cmd": "set_view_show",
    "occurrence": "O1",
    "planes": false,
    "surface_bodies": false
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "View > Show: shows or hides kinds of items whatever their own light bulbs say, in the whole design or, with occurrence, in that occurrence and everything below it (linked components too); a kind left out stays as it is. What an occurrence's kinds hide adds to what the whole design's hide. No light bulb changes; one undo step unless nothing changes. Its reference: model_reference {\"command\": \"set_view_show\"}.",
  "examples": [
    {
      "cmd": "set_view_show",
      "sketches": false
    },
    {
      "cmd": "set_view_show",
      "occurrence": "O1",
      "planes": false,
      "surface_bodies": false
    }
  ],
  "properties": {
    "annotations": {
      "description": "The design's annotations; the whole design only",
      "type": "boolean"
    },
    "axes": {
      "description": "Construction axes and coordinate systems",
      "type": "boolean"
    },
    "cmd": {
      "const": "set_view_show"
    },
    "construction": {
      "description": "Planes, axes, points and curves together",
      "type": "boolean"
    },
    "curves": {
      "description": "Intersection Curves and the other curve features",
      "type": "boolean"
    },
    "joints": {
      "description": "The frames of joints and as-built joints",
      "type": "boolean"
    },
    "mesh_bodies": {
      "description": "Mesh bodies (also left out of Export's Visible bodies)",
      "type": "boolean"
    },
    "occurrence": {
      "description": "An occurrence by its path from the root (O1/O4), name or uid: the kinds in it and below it; the whole design when left out or empty",
      "type": "string"
    },
    "origins": {
      "description": "The design's origin and the joint origins",
      "type": "boolean"
    },
    "planar_sketches": {
      "description": "Planar sketches",
      "type": "boolean"
    },
    "planes": {
      "description": "Construction planes",
      "type": "boolean"
    },
    "points": {
      "description": "Construction points",
      "type": "boolean"
    },
    "sketches": {
      "description": "Planar and 3D sketches together",
      "type": "boolean"
    },
    "sketches_3d": {
      "description": "3D sketches",
      "type": "boolean"
    },
    "surface_bodies": {
      "description": "Surface bodies (also left out of Export's Visible bodies)",
      "type": "boolean"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "set_view_show",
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

Visibility and display > View › Show of the whole design

| Command | Fields | Result |
|---|---|---|
| `set_view_show` | the kinds `origins`, `planes`, `axes`, `points`, `curves`, `planar_sketches`, `sketches_3d`, `surface_bodies`, `mesh_bodies`, `joints`, `annotations` and the groups `construction` (planes, axes, points and curves) and `sketches` (planar and 3D) (each optional: true shows that kind, false hides it, left out keeps it; at least one); `occurrence` (optional: an occurrence by its path from the root `O1/O4`, by a path of names, or by its uid or name while it is placed in one place only: the kinds in that occurrence and everything below it; the whole design when left out or empty) | undo step `Hide All Construction` / `Show All Sketches`, with an occurrence `Hide Planes in Arm:1` (several joined by `, `) |

## An occurrence's origin drawn by its eye

- **What else decides.** The model keeps the eye only; the application
  draws the origin while View › Show › Origins shows origins (in the whole
  design and in the occurrences on the path, `set_view_show`), the root's
  Origin folder is shown (`set_origin_visible`), the component's own
  origins are shown (`set_folder_visible`, folder `origins`), the
  occurrence and those above it are shown and Isolate keeps it. While the
  component is the active one its origin is drawn as before, at the
  occurrence where its sketches are shown, whatever its eyes say.
