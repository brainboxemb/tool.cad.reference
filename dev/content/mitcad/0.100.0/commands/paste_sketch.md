{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "paste_sketch",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/paste_sketch.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/paste_sketch.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/paste_sketch.json)

## Native command JSON Schema

Pastes a copy of a planar sketch as a new sketch of its own at the timeline marker, in the source's component, on the source's plane or face with its placement, geometry, constraints and dimensions. The copy's dimensions are parameters of its own (new names), so editing, moving (sketch.redefine\_plane) or deleting the copy leaves the source and its features as they are; the design's parameters it uses are shared. One undo step. Result: uid, name, parameters (made for the copy), status, and error or warnings when a reference taken from the source does not resolve at the marker. Its reference: model\_reference \{"command": "paste\_sketch"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "paste_sketch" ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes | The planar sketch to copy (its uid, F1) |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "paste_sketch",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Pastes a copy of a planar sketch as a new sketch of its own at the timeline marker, in the source's component, on the source's plane or face with its placement, geometry, constraints and dimensions. The copy's dimensions are parameters of its own (new names), so editing, moving (sketch.redefine_plane) or deleting the copy leaves the source and its features as they are; the design's parameters it uses are shared. One undo step. Result: uid, name, parameters (made for the copy), status, and error or warnings when a reference taken from the source does not resolve at the marker. Its reference: model_reference {\"command\": \"paste_sketch\"}.",
  "examples": [
    {
      "cmd": "paste_sketch",
      "sketch": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "paste_sketch"
    },
    "sketch": {
      "description": "The planar sketch to copy (its uid, F1)",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch"
  ],
  "title": "paste_sketch",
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
| `paste_sketch` | `sketch` (the planar sketch's uid) | a copy of the sketch as a sketch feature of its own at the timeline marker, with parameters of its own; result `uid`, `name` (the next free `Sketch<n>`), `parameters` (the names made for the copy), `status` (as the `feature` query's), `warnings` (when any), and as every command's answer `error` (null, or the failure, with `failed_features`); undo step `Paste Sketch3` (the copy's name); see [Paste a sketch as a new sketch](#paste-a-sketch-as-a-new-sketch) |

### Sketch commands > Paste a sketch as a new sketch

`paste_sketch` copies a planar sketch and pastes it as a sketch of its
own, which Redefine Sketch Plane can then move to another plane while
the source stays where it is:

```json
{"cmd": "paste_sketch", "sketch": "F1"}
```

- **What the copy is:** a new sketch feature with its own uid and default
  name, added at the timeline marker in the source's component (whatever
  component is active), with the source's definition: its plane or face
  (and the frame stored with a face, `placed`), its own frame and
  placement (offset, move, rotation, flip), its entities, constraints,
  dimensions, projections, texts, patterns, offsets and blocks. Its
  light bulb, Show Dimensions and a Suppress When condition come along;
  a suppressed source gives a suppressed copy.

- **Its own parameters:** the parameters the source owns (its dimensions,
  the placement's values) are copied with their expressions: dimensions
  get the next free `d<n>` names, other own names the first free
  `name_1`, `name_2`…; an expression that uses another own parameter of
  the source uses the copy's. Driven dimensions stay reference
  parameters. The design's parameters the source uses (user parameters,
  another feature's dimensions) are shared. So editing a dimension of the
  copy, moving the copy with `sketch.redefine_plane`, or deleting it
  leaves the source, its parameters and the features that use it as they
  are; nothing uses the copy until a feature takes it.

- **Its references:** the source's references to earlier geometry (the
  face it lies on, the edges and faces of linked projections, another
  component's plane) stay as they are. They are evaluated at the marker,
  after the features between the source and the marker; a face sketch
  with a stored frame is carried onto the face as it is there, as any
  face sketch is (see [A face sketch on a tilted
  face](core.md#a-face-sketch-on-a-tilted-face)). A
  reference that does not resolve there (a face a later feature removed)
  fails or warns on the copy as on any feature: the copy's timeline item
  shows it, and the answer's `status`, `error` and `warnings` say so. The
  copy is still added, so that Redefine Sketch Plane or Edit Sketch can
  put it right.

- **Refused in words:** a 3D sketch ("a 3D sketch cannot be pasted as a
  new sketch: only a planar sketch can"), a feature that is no sketch
  ("only a sketch can be pasted as a new sketch: pick a sketch to
  copy"), a sketch after the timeline marker ("the copied sketch is
  after the timeline marker: move the marker past it to paste it"), and
  a sketch of a component that cannot be edited.

- **One undo step:** `undo` takes the copy and its parameters away,
  `redo` brings them back.
