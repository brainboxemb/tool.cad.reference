{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.set_profile_boundary",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.set_profile_boundary.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.set_profile_boundary.json)

Profiles \> Profile Boundary

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.set_profile_boundary.json)

## Native command JSON Schema

Profile Boundary: curves of the face outline a sketch got when it was made (a projection marked automatic) bound profiles as the user's own curves do, or no longer. A chosen circle of the outline inside an area the user's curves close (an inset of the outline) makes a hole in it; the curves stay linked to the face's edges. The choice is saved in the projection's boundaries. Refused in words for a curve that is not of the automatic outline. Its reference: model\_reference \{"command": "sketch.set\_profile\_boundary"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.set_profile_boundary" ` | Yes |  |  |
| ` curves ` | ` array ` of (` string `) | Yes | The outline's curves (c\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` boundary ` | ` boolean ` | No | They bound profiles | default: ` true ` |


### Structure: ` curves `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.set_profile_boundary",
    "curves": [
      "c12",
      "c14"
    ],
    "sketch": "F3"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Profile Boundary: curves of the face outline a sketch got when it was made (a projection marked automatic) bound profiles as the user's own curves do, or no longer. A chosen circle of the outline inside an area the user's curves close (an inset of the outline) makes a hole in it; the curves stay linked to the face's edges. The choice is saved in the projection's boundaries. Refused in words for a curve that is not of the automatic outline. Its reference: model_reference {\"command\": \"sketch.set_profile_boundary\"}.",
  "examples": [
    {
      "cmd": "sketch.set_profile_boundary",
      "curves": [
        "c12",
        "c14"
      ],
      "sketch": "F3"
    }
  ],
  "properties": {
    "boundary": {
      "default": true,
      "description": "They bound profiles",
      "type": "boolean"
    },
    "cmd": {
      "const": "sketch.set_profile_boundary"
    },
    "curves": {
      "description": "The outline's curves (c<n>)",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "curves"
  ],
  "title": "sketch.set_profile_boundary",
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

Profiles > Profile Boundary

| Command | Fields | Result |
|---|---|---|
| `sketch.set_profile_boundary` | `sketch`; `curves` (curves of the sketch's automatic outline, `c12`); `boundary` (default true: they bound profiles; false: they are automatic boundaries again) | the editing commands' fields; one undo step `Profile Boundary in Sketch3`; a curve that is not of the automatic outline (a drawn curve, a projection the user made, which bounds profiles already) is refused in words (`only curves of the face's outline that the sketch got when it was made can be chosen to bound profiles`, the curve's id in the detail) and nothing changes |

#### Sketch commands > Sketch offsets > An outward offset of the automatic face outline bounds a band

`sketch.offset` of a whole closed loop of the face's outline that the
sketch got when it was made (every curve of the chain a curve of a
projection the `sketch` query marks `automatic`, the chain closed) to its
outside also makes that loop's curves bound profiles, as
`sketch.set_profile_boundary` with them would ([Profile
Boundary](sketch-projections.md#profile-boundary)): they are
added to the projection's `boundaries` in the same command (one undo
step). The band between the loop and its offset is then a profile of its
own, with the loop as its hole, and an Extrude of it is a wall around the
face, open in the middle; the face inside the loop is a profile too. The
loop's curves stay the linked outline: the band's inner boundary follows
the face, and the choice is saved with the design. (Without the choice,
the automatic outline does not split an area the sketch's own curves
close, so an offset outward around it gives one profile.)

### Profiles > Profile selections

The `profiles` of extrude, revolve, sweep and helix select an area of
their sketch, the same in a preview and in the feature:

- The face's edges and the outline a sketch got when it was made
  (`sketch.create` with `project_face`, a projection with `"automatic":
  true`) are **automatic boundaries**: geometry the user neither drew nor
  chose, which does not split what the user drew. The sketch's other
  profile curves (drawn curves, texts, projections the user made) are its
  **own curves**, and an **own area** is a region of the own curves alone,
  with its holes.
  - An own area is one profile region whatever automatic boundaries cross
    it, keyed as without them: a circle across the face's edge is one disc
    (`r{c5}`), a rectangle reaching past the face is one region with its
    holes, and a hole of the face inside it makes no hole in it.
  - Outside every own area the automatic boundaries bound regions as above:
    the face's leftover around the shapes, a region closed by drawn lines
    and the face's edge, the face alone. A line across the face splits it
    (a line closes no area), and so does an edge the user projected: a
    projection the user made is a choice. A 3D sketch on a face follows the
    same rule. There is no preference for it: the regions are part of the
    design.
  - A key with an automatic boundary inside an own area (a piece of the own
    area that the boundary cuts, as some saved designs store) means that
    piece, found exactly and without a warning, so that those designs keep
    their bodies; new picks take the own area.
  - A face outline without the `automatic` mark counts as the user's: one
    projected by hand, and the outline of a design saved without the mark
    (it cannot be told from a Project of the face as the sketch's first
    step). Curves of the automatic outline the user chose with
    `sketch.set_profile_boundary` (the projection's `boundaries`) are own
    curves too ([Profile Boundary](#profile-boundary)).
