{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_body_grain",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_body_grain.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_body_grain.json)

A body's grain direction

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_body_grain.json)

## Native command JSON Schema

Sets the way a body's wood grain runs: a direction in the body's own coordinates (the coordinates of the component its shape is modeled in), kept as a unit vector; without along it is cleared and the grain runs along each face's longest side again (or along a Build panel's own Grain). Textures laid along the grain (the woods, plywoods and panels) follow it in the views, the renders and the exports: faces within 60 degrees of it take it, the faces across it show end grain. A move or an align that turns the body turns it too. Nothing is recomputed; one undo step unless nothing changes. Result: grain (the body's own direction), null when cleared. Its reference: model\_reference \{"command": "set\_body\_grain"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_body_grain" ` | Yes |  |  |
| ` uid ` | ` string ` | Yes | The body (its uid, F2.b0) | pattern: ` "^F(0\|[1-9][0-9]*)\\.b(0\|[1-9][0-9]*)$" ` |
| ` along ` | ` array ` of (` number `) | No | A direction (any length) in the body's own coordinates the grain runs along, e.g. \[0, 1, 0\] | minItems: ` 3 `; maxItems: ` 3 ` |


### Structure: ` along `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "along": [
      0,
      1,
      0
    ],
    "cmd": "set_body_grain",
    "uid": "F2.b0"
  },
  {
    "cmd": "set_body_grain",
    "uid": "F2.b0"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets the way a body's wood grain runs: a direction in the body's own coordinates (the coordinates of the component its shape is modeled in), kept as a unit vector; without along it is cleared and the grain runs along each face's longest side again (or along a Build panel's own Grain). Textures laid along the grain (the woods, plywoods and panels) follow it in the views, the renders and the exports: faces within 60 degrees of it take it, the faces across it show end grain. A move or an align that turns the body turns it too. Nothing is recomputed; one undo step unless nothing changes. Result: grain (the body's own direction), null when cleared. Its reference: model_reference {\"command\": \"set_body_grain\"}.",
  "examples": [
    {
      "along": [
        0,
        1,
        0
      ],
      "cmd": "set_body_grain",
      "uid": "F2.b0"
    },
    {
      "cmd": "set_body_grain",
      "uid": "F2.b0"
    }
  ],
  "properties": {
    "along": {
      "description": "A direction (any length) in the body's own coordinates the grain runs along, e.g. [0, 1, 0]",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "cmd": {
      "const": "set_body_grain"
    },
    "uid": {
      "description": "The body (its uid, F2.b0)",
      "pattern": "^F(0|[1-9][0-9]*)\\.b(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "uid"
  ],
  "title": "set_body_grain",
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

A body's grain direction

| Command | Fields | Result |
|---|---|---|
| `set_body_grain` | `uid` (body), `along` ([x, y, z], any length, in the body's own coordinates); without `along` it is cleared | `grain`: the body's own direction after it (null when cleared); undo step `Set Grain Direction of Body1` / `Clear Grain Direction of Body1` unless nothing changes; it recomputes nothing |

### Component libraries > Materials of inserted components

A component inserted with `insert_component`, from a library (`library`)
or a file (`path`), linked or as a copy, has the materials and
appearances its source design gives its bodies, so that its masses,
parts list and looks are those of the source:

- **Grain directions** ([A body's grain
  direction](build.md#a-bodys-grain-direction)): a body with one of its own
  in the source design (`set_body_grain`) has it in the linked body too, in
  the linked body's coordinates: turned, once, as the design places the body
  where the linked component holds it turned, never moved. It is there after
  an insert of the whole design, of chosen parts, with its components, with
  options or from a library, and it runs the same way on the board however
  the component is moved or turned. The base body's entry records it
  (`grain`: `[x, y, z]`; a component linked with options in its link's
  `given`), and it follows the source by the rule of the appearances: a
  changed or cleared direction comes when the link is read again, while a
  direction set on the linked body by hand, or cleared there, stays. A body
  without one in the source has none here: its textures run along each
  face's longest side. A linked Build panel's own Grain is not brought.

### BUILD: profile assemblies > Classes

- `build_remove`, `build_upgrade`, `build_end_cap`, `build_trim`,
  `build_panel_joint`, `add_casework`, `set_body_grain` and the queries are
  class `model`.

## A body's grain direction

```json
{"cmd": "set_body_grain", "uid": "F2.b0", "along": [0, 300, 0]}
→ {"grain": [0.0, 1.0, 0.0]}
{"cmd": "set_body_grain", "uid": "F2.b0"}
→ {"grain": null}
```

The application: the Appearance tool's **Grain** and **Grain Direction**
rows ([app/COMMANDS.md](../../../../app/COMMANDS.md), *Appearance tool:
grain direction*) send it in the tool's one undo step; the Browser's
tooltip of a body with one says *Grain along a chosen direction*. MCP:
`set_body_grain`.

### Appearances > Textures

- **Where it lies:** projected in the body's coordinates by `projection`:
  `box` (the default) from the axis each point of the surface faces most,
  `planar` along Z; one repeat of the image is `size`, turned by
  `rotation` about the projection's axis. `uv` lays it by the body's own
  texture coordinates (a mesh body imported with them, as a glTF file's),
  once over 0 to 1 of each, without `size` and `rotation`; a body without
  them is projected as by `box`. `grain` lays it along each face's grain,
  each face from a plane of its own, the image's width along the face's
  longest side
  ([Built-in wood and panel textures](#built-in-wood-and-panel-textures)).
  `rings` lays it around an axis, the body's grain direction
  (`set_body_grain`) or its Z ([Built-in metal finishes](#built-in-metal-finishes)).
