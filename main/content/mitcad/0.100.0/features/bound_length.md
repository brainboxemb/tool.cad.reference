{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "bound_length",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/bound_length.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/bound_length.json)

BUILD: profile assemblies \> bound\_length

## Native reference text

### bound_length

```json
{"type": "bound_length", "parameter": "d12",
 "from": {"occurrence": "O3", "geometry": {"mount": "F5:mount(slot_y+_1)"},
          "shift": {"x": "d9", "y": 0, "z": 0}},
 "direction": "z",
 "to": {"occurrence": "O4", "geometry": {"body": "F8.b0", "face": "F8:part(...)"}},
 "mode": "face", "add": 0}
```

`BoundLength<n>` is a feature of the component that places both parts:
the BUILD commands make it in the parent of the two occurrences. It owns
`parameter`, a **reference parameter** (kind `reference`, like a driven
dimension's, [Values](core.md#values)). Its value is a length measured at the
feature's point of the timeline:

- The ray starts at `from`'s frame, an origin as for a joint, taken in
  the feature's component through the occurrences' placements there.
- The start is shifted along that frame's axes by `shift`, a set of
  values. BUILD writes there the parameters of the joint that slides the
  new part along a slot, so the ray follows the part when it is moved
  along the slot.
- The ray runs along the frame's `direction` (`z`, the default, `-z`,
  `x`, ...), or a vector `[x, y, z]` in the frame's coordinates (a part
  turned at an end).
- It ends on `to`, a planar face or a frame (the plane through its origin
  across its z axis). `mode` decides where:
  - `face`: the distance to the face;
  - `centre`: to the middle of the profile the face belongs to, half its
    section further;
  - `through`: to its far side;
  - `to_face`: to the plane of a face picked anywhere, not
    only one in the ray's way (*Length to a face* below); `to` may then
    also be an origin or construction plane; with `trim` the part's end is
    cut parallel to it ([Ends trimmed to a face](#ends-trimmed-to-a-face));
  - `to_origin`: to the origin of the frame, straight from the start wherever
    the frame is, without `direction`: a pipe laid between two ends ([Piping](#piping)).

  (The part is the body of the face, or of the derived part the frame is
  of; its far side is the farthest corner of its box along the ray.)
- `add` is added to the result: an overlap or a gap, and may be negative.

**Timeline order.** BUILD always puts the three features in this order:

1. the `bound_length`;
2. the derived part whose length the parameter sets;
3. the joint that places that part.

The ray never depends on the part it sizes. So moving the target
(dragging its joint), or moving the part along its slot, recomputes the
length.

**Failures and detaching.**

- A ray that meets nothing (its target behind the start or along the
  ray), a length of zero or less, or a target that is gone, fails the
  feature with the reason, and the reference keeps its last value.
- Two lengths bound to each other (each part's ray ends on the other)
  make a cycle, and the second one is refused when it is made. A length
  is bound only to a part placed before it in the timeline (its joint
  before the part's derived part): one placed later is refused too.
- **Detaching** (`build_edit` with a length value) replaces the reference
  with a dimension parameter of the same name, keeps its last value, and
  deletes the feature; the value given is then the length.
- A new bound length's `parameter` is given as a number, its first value:
  it becomes the feature's own reference parameter.
