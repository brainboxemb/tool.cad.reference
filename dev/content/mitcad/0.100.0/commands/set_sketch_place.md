{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_sketch_place",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_sketch_place.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_sketch_place.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_sketch_place.json)

## Native command JSON Schema

Keeps the occurrence a sketch of a component placed several times was made on, saved with the design: the application draws the sketch there while that occurrence is shown. Display state: an undo step that recomputes nothing. The timeline gives it as the sketch's place. Its reference: model\_reference \{"command": "set\_sketch\_place"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_sketch_place" ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes | The sketch (either kind) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` occurrence ` | ` string ` | No | The occurrence path from the root that leads to the sketch's component (O2, O1/O4); empty or left out: none kept |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_sketch_place",
    "occurrence": "O2",
    "sketch": "F2"
  },
  {
    "cmd": "set_sketch_place",
    "sketch": "F2"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Keeps the occurrence a sketch of a component placed several times was made on, saved with the design: the application draws the sketch there while that occurrence is shown. Display state: an undo step that recomputes nothing. The timeline gives it as the sketch's place. Its reference: model_reference {\"command\": \"set_sketch_place\"}.",
  "examples": [
    {
      "cmd": "set_sketch_place",
      "occurrence": "O2",
      "sketch": "F2"
    },
    {
      "cmd": "set_sketch_place",
      "sketch": "F2"
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_sketch_place"
    },
    "occurrence": {
      "description": "The occurrence path from the root that leads to the sketch's component (O2, O1/O4); empty or left out: none kept",
      "type": "string"
    },
    "sketch": {
      "description": "The sketch (either kind)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch"
  ],
  "title": "set_sketch_place",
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

Sketch commands > Texts in exported files

| Command | Fields | Notes |
|---|---|---|
| `set_sketch_place` | `sketch` (a sketch of either kind, `sketch` or `spatial_sketch`), `occurrence` (the occurrence path from the root to the sketch's component, `O2`, `O1/O4`; empty or left out: none kept) | keeps the occurrence a sketch of a component placed several times was made at, display state saved with the design; an undo step `Place Sketch4` that recomputes nothing (none when nothing changes); refused for a sketch that is not there, a feature that is no sketch, or a path that is not one or does not lead to the sketch's component; answer `{}` (see [Where a repeated sketch was made](#where-a-repeated-sketch-was-made)) |

### Sketch commands > Where a repeated sketch was made

A component placed several times has one set of sketches, which the
application draws at one of its occurrences: where the sketch was made
(app/COMMANDS.md "A finished sketch stays where it was made"). A sketch
whose plane or projections use another component's geometry finds that
occurrence through its links (the timeline's `geometry_links`). For a
sketch without links (on an origin plane, on its own component's face)
the model keeps it, as display state saved with the design:

```json
{"cmd": "set_sketch_place", "sketch": "F4", "occurrence": "O2"}
```

## Component links in copies and moves

  Image references, the direction of gravity, mass overrides, View › Show
  per occurrence (a Display State's too), and the bodies, faces, edges,
  sketches and points that CAM setups, their operations and nests pick
  follow in the same way. An override of a component or of a body that
  holds at every placement is set on the copy as well, so nothing changes
  its weight; from then on each has its own. A Display State keeps the
  light bulbs and the folders of the copy's parts as it keeps the
  original's, so it shows and hides them alike. What was unselectable in
  the occurrence stays unselectable, and the origins shown in it by their
  eyes stay shown. A sketch made in the occurrence (`set_sketch_place`) is
  the copy's there, and the original's is drawn at another placement.
  Simulation studies follow
  too ([Simulation studies in copies and
  moves](simulation.md#simulation-studies-in-copies-and-moves)).

- **Moves** (`move_to_component`, `reparent_occurrence`): the links lead to
  where the geometry is now, also those a feature only remembers: a
  projection's with Projection Link off, and a detached reference's. Image
  references, the direction of gravity, mass overrides, View › Show per
  occurrence and the picks of CAM setups and nests lead there too, and the
  items through other placements stay. In an existing destination placed
  otherwise than the source, an image keeps its place and turn in the
  design, and a body's measured center and inertia, its own grain direction
  and its direction down onto the print bed are rewritten in the
  destination's coordinates. A drawing's hatch choices and the leaders and
  offsets between its views stay on the bodies that moved, and Isolate, the
  display's and each Display State's, on the items it showed. A hatch
  choice never keeps an occurrence from leaving the drawing's component; it
  then has no effect. Simulation studies follow, and the copies of a moved
  body on a nest's sheets stay where they are, also in a destination placed
  otherwise. `updated` of `reparent_occurrence` names the images,
  setups, nests and studies that followed, and `Gravity`, `Mass overrides`,
  `View › Show`, `Isolate`, `Selectable` and `Origins`.
  Analyses show what they showed: a section, a minimum distance, an
  interference check and every other analysis of what moved finds it at
  its new occurrence. In a destination placed otherwise, a section through
  the axis of a round face or edge gets the `angle` (and where needed the
  `flip` and `offset`) that keeps its plane, and a draft's or an
  accessibility analysis' `flip` keeps its side; a section through such an
  axis that turns about another one is kept as a fixed plane.
  Annotations on a body, a face, a sketch or construction geometry that
  moved show what they showed too. In a destination placed otherwise, the
  point a note was picked at (`at`) and the directions of an annotation's
  `plane` are rewritten in the destination's coordinates. A sketch is drawn
  where it was made: its place (`set_sketch_place`) leads to its component
  there, and a sketch that goes into the root has none.
  Unselectable bodies, sketches and occurrences stay so, and the origins of
  occurrences shown by their eyes stay shown. What leaves an occurrence
  that is unselectable whole gets an entry of its own, so that the view
  does not pick it where it went either. A joint that a motion study or an Assembly Position
  moved for a flexible occurrence alone, and that the move took out of it,
  is moved in the flexible occurrence that holds it now, or as itself when
  none does.
