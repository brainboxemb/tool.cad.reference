{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch3d.remove",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch3d.remove.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch3d.remove.json)

3D sketch commands \> Editing 3D sketches

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch3d.remove.json)

## Native command JSON Schema

Removes relations, dimensions, curves and points. Its reference: model\_reference \{"command": "sketch3d.remove"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch3d.remove" ` | Yes |  |  |
| ` items ` | ` array ` of (` string `) | Yes | p\<n\>, c\<n\>, k\<n\> |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` dependents ` | ` boolean ` | No | Also what uses a listed point | default: ` false ` |


### Structure: ` items `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch3d.remove",
    "items": [
      "c3"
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
  "description": "Removes relations, dimensions, curves and points. Its reference: model_reference {\"command\": \"sketch3d.remove\"}.",
  "examples": [
    {
      "cmd": "sketch3d.remove",
      "items": [
        "c3"
      ],
      "sketch": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch3d.remove"
    },
    "dependents": {
      "default": false,
      "description": "Also what uses a listed point",
      "type": "boolean"
    },
    "items": {
      "description": "p<n>, c<n>, k<n>",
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
    "items"
  ],
  "title": "sketch3d.remove",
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

3D sketch commands > Editing 3D sketches

| Command | Fields | Result |
|---|---|---|
| `sketch3d.remove` | `items` (`p3`, `c4`, `t5`, `k5`), `dependents` (default false) | relations and dimensions, then curves (with their own relations; their points stay where another curve or relation uses them), then points; a point that a curve or relation not listed uses is refused naming them, unless `dependents`; a relation that only lists a point in a plane (`on_sketch_plane`, `on_plane`, a plane-bound shape's) is no use of it: the point leaves its list and the others stay. A text goes by its id (its frame stays); a pattern's `k<n>` removes the pattern and leaves its copies, unbound; deleting a pattern's original deletes its copies ([Mirrors and patterns](#mirrors-and-patterns-in-a-3d-sketch)); deleting a curve a later feature's path lists is refused (`Pipe1 would no longer work: ...`); `Delete` |

#### 3D sketch commands > Drawing in a 3D sketch > Shapes on a frame plane

The SKETCH tab's circle, ellipse, rectangle, polygon and text tools draw
in a 3D sketch on a frame plane, `plane` `xy`, `yz` or `zx` (the plane
square to Z, X or Y), through the first point given; new points of the
shape are put in that plane. Each command is one undo step with all it
makes, or refused with nothing changed; `sketch3d.add_circle` with `plane`
(and `through`) is the circles' command. What they store, as the planar
tools make them, in the shape's plane:

- A text is the planar text in its plane at `z` along its `normal`, its
  `at` and frame in that plane's coordinates; a framed text's frame is a
  construction rectangle of the plane whose corner, x corner and y corner
  it follows. The query lists each text with `id`, `plane` (`XY`, `YZ`,
  `ZX`) and its `outline` (polylines of local points, laid out with the
  kernel's fonts), or `outline_error`. `sketch3d.remove` deletes a text by
  its id (`t5`); its frame stays.

### 3D sketch commands > Editing 3D sketches

Cut is a copy (`sketch_fragment`) and then `sketch3d.remove` of the same
items ([Copy and paste of 3D sketch
geometry](#copy-and-paste-of-3d-sketch-geometry)).

#### 3D sketch commands > Editing 3D sketches > Editing in the application

Editing in the application (app/COMMANDS.md "3D sketch editing") sends
these commands as an API client would: a relation or a dimension added
from the selection (`sketch3d.add_constraint`, `sketch3d.add_dimension`
without `value`: at what it measures; several alignments merged into one
step), `sketch3d.set_dimension` and `sketch3d.set_driven` from the list,
`sketch3d.remove` of a relation, a dimension or the selection
(`dependents` once the user takes them), `sketch3d.fix`,
`sketch3d.detach`, `sketch3d.attach` and `sketch3d.replace_reference` with
a source picked in the view, and `sketch3d.drag` with `preview` while a
point, a curve (its points by one offset) or a tangent handle is dragged,
without it on release. Tests: `core/model-tests/api/src/sketch3d_tests.rs`
(`tangent_handles_curves_and_dimensions_are_edited`),
`core/model/src/spatial_sketch_tests.rs` (`a_dragged_tangent_handle_stays`)
and CLI `sketch3d_edit` (W2, W3 and W17 through the commands).

### 3D sketch commands > Mirrors and patterns in a 3D sketch

- **Deleting.** Deleting an original deletes its copies; `sketch3d.remove`
  of the pattern's `k<n>` removes the pattern and leaves its copies,
  unbound. A copy deleted stays out of its instance: `copies[].deleted`
  lists the originals whose copy there was deleted, and
  `sketch3d.edit_pattern` does not make it again while the instance stays.
  An instance whose copies were all deleted is kept with `deleted` alone,
  and stays out after an edit too. An instance that the edit takes away
  goes with its list; one that it makes anew is whole.

### 3D sketch commands > Copy and paste of 3D sketch geometry

The `sketch_fragment` query ([sketch-geometry.md](sketch-geometry.md),
"Copy and paste of sketch geometry") copies a 3D sketch's points and curves
too, and `sketch3d.paste` adds a copy to a 3D sketch: another 3D sketch's
(its z, relations, dimensions and linked references kept) or a planar
sketch's (onto a frame plane at a place). Cut is the copy and then
`sketch3d.remove` of the same items.
