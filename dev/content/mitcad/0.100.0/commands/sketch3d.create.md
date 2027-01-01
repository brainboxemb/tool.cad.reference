{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch3d.create",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch3d.create.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch3d.create.json)

3D sketch commands \> Drawing in a 3D sketch

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch3d.create.json)

## Native command JSON Schema

Adds a 3D sketch at the timeline marker. Result: uid, name. Its reference: model\_reference \{"command": "sketch3d.create"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch3d.create" ` | Yes |  |  |
| ` name ` | ` string ` | No | Its name; default the next 3DSketch\<n\> |  |
| ` support ` | ` string \| object ` | No | What its frame follows: xy (the default), xz, yz, a construction plane "F5" or a planar face \{"face", "body"\} |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch3d.create"
  },
  {
    "cmd": "sketch3d.create",
    "name": "Route",
    "support": "xz"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a 3D sketch at the timeline marker. Result: uid, name. Its reference: model_reference {\"command\": \"sketch3d.create\"}.",
  "examples": [
    {
      "cmd": "sketch3d.create"
    },
    {
      "cmd": "sketch3d.create",
      "name": "Route",
      "support": "xz"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch3d.create"
    },
    "name": {
      "description": "Its name; default the next 3DSketch<n>",
      "type": "string"
    },
    "support": {
      "description": "What its frame follows: xy (the default), xz, yz, a construction plane \"F5\" or a planar face {\"face\", \"body\"}",
      "type": [
        "string",
        "object"
      ]
    }
  },
  "required": [
    "cmd"
  ],
  "title": "sketch3d.create",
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

3D sketch commands > Drawing in a 3D sketch

| Command | Fields | Result |
|---|---|---|
| `sketch3d.create` | `support` (default `xy`; `xz`, `yz`, a construction plane `"F5"` or a planar face `{"face", "body"}`: the face's frame is stored in it as `placed`, [Support, frame and values of a 3D sketch](#support-frame-and-values-of-a-3d-sketch)), `name` (optional) | `uid`, `name` (`3DSketch1`) |

#### Feature definitions > spatial_sketch > Support, frame and values of a 3D sketch

- `support`: `xy` (default), `xz`, `yz`, a construction plane (`"F5"`) or a
  planar face `{"face", "body"}` of the active component. The edit that
  places the sketch on a face (`sketch3d.create` with a face `support`, an
  edit of its definition whose `support` is another face, a 3D sketch
  added or pasted on a face) stores the face's frame in the support,
  `"support": {"face": …, "body": …, "placed": {…}}`, in the same undo
  step, and later evaluations carry it onto the face as a planar face
  sketch's plane is carried ([A face sketch on a tilted
  face](core.md#a-face-sketch-on-a-tilted-face)), so
  its points and curves stay on the same side of a face whose tilt changes
  side. The frame stored is the support's, before the 3D sketch's own
  frame and its placement on the support, which apply on the carried
  frame. A support without `placed` keeps the default rule, opened or
  edited, so nothing moves in it. Reorient Design turns the placed frame as
  a planar sketch's. A planar face sketch converted to 3D keeps its plane
  as the support, with its placed frame or without one, and converted back
  keeps it the same way.

## 3D sketch commands

Every `sketch3d.*` command but `sketch3d.create` names its sketch
(`"sketch": "F2"`) and is one edit of the model: a segment or arc with its
new points, attachments, axis or normal alignment, tangency and dimensions
is solved with the support and the sources where they are now and taken
whole, as one undo step named `<what> in <sketch>` (`Add Line in
3DSketch1`; the rows below name each). One that does not solve, or whose
input is invalid, is refused with nothing changed (definition, parameters,
ids, history). The refusal says why in plain words for a person and, in
its detail for agents, names the relations involved (`docs/ui-conventions.md`
"What a message says": shown `3DSketch1: relations of the sketch
contradict each other`, detail `3DSketch1: the relations k2, k7 contradict
each other`, carried as the refusal's `[placed: ...]` tail). Refused
input: a coordinate that is not finite, a segment, radius or spacing of an
arc's ends or of a spline's successive points at most 1e-6 mm, three
Three-Point points on one line, a sense without an axis, a field of
another mode, a driving spline length. Consistent redundant relations are
kept with one warning (`a relation is redundant: ...`, its detail `k7 is
redundant: ...`) and take no freedom; the query marks them `redundant`.
