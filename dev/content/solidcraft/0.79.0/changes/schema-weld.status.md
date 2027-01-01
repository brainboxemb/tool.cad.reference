{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "weld.status — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-weld.status.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/weld.status.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/WeldStatusEntry/properties/notes/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/WeldStatusEntry/properties/notes/description `

**0.77.0**

```json
"built: what the user is told of it (stops_at_gap: the bead stops at a gap in joint `joint`,\na hole, cope or notch, and is built in `stretches` stretches, `length` mm in all;\nhole_under_toe: a hole lies under a toe of joint `joint`'s bead in the part `part`, and the\nbead is built over it; concavity_past_standard: the concave face takes joint `joint`'s\nthroat to `throat` mm, under `size` mm, the throat of its legs, outside `source`;\njoints_lost: `count` of its joints are gone with their part, face or edge, `why` the first,\nand the rest is built; angle_outside_standard / angle_outside_preparation: joint `joint`'s\nfaces meet at `degrees`, outside `least` to `most` of `source`, built all the same;\nrow_past_joint: `built` of the `saved` intermittent lengths fit on joint `joint`, `length`\nmm long; around_ends_flush: all around a foot flush with its part's ends, a bead along each\nside only; convex_built_flat: a convex face the kernel cannot prove on the joint, built flat;\nstops_past_fillet_angle: round a tube on a tube joint `joint`'s bead stops where the faces\nopen past `degrees`, per `source`, and a groove weld is needed beyond;\nstops_where_leg_leaves_face: round a tube on a tube joint `joint`'s bead stops where a leg\nruns off its face, the faces meeting at `degrees`; clash: a bead runs into the part `part`,\nwhich the weld does not join, sharing `volume` mm³ of material around `x`, `y`, `z`;\nstack_differs: spot `spot` goes through `count` sheets, spot `first_spot`,\nthe first that joins a stack, through `first_count`, 2T or 3T, #24180 W49)."
```

**0.79.0**

```json
"built: what the user is told of it (stops_at_gap: the bead stops at a gap in joint `joint`,\na hole, cope or notch, and is built in `stretches` stretches, `length` mm in all;\nhole_under_toe: a hole lies under a toe of joint `joint`'s bead in the part `part`, and the\nbead is built over it; concavity_past_standard: the concave face takes joint `joint`'s\nthroat to `throat` mm, under `size` mm, the throat of its legs, outside `source`;\njoints_lost: `count` of its joints are gone with their part, face or edge, `why` the first,\nand the rest is built; angle_outside_standard / angle_outside_preparation: joint `joint`'s\nfaces meet at `degrees`, outside `least` to `most` of `source`, built all the same;\nrow_past_joint: `built` of the `saved` intermittent lengths fit on joint `joint`, `length`\nmm long; around_ends_flush: all around a foot flush with its part's ends, a bead along each\nside only; around_sides_flush: all around a foot with `sides` sides that have no corner, the\nbead round the others; around_not_built: the bead all around does not build (`why`), beads on\nthe sides that do; convex_built_flat: a convex face the kernel cannot prove on the joint, built flat;\nstops_past_fillet_angle: round a tube on a tube joint `joint`'s bead stops where the faces\nopen past `degrees`, per `source`, and a groove weld is needed beyond;\nstops_where_leg_leaves_face: round a tube on a tube joint `joint`'s bead stops where a leg\nruns off its face, the faces meeting at `degrees`; clash: a bead runs into the part `part`,\nwhich the weld does not join, sharing `volume` mm³ of material around `x`, `y`, `z`;\nstack_differs: spot `spot` goes through `count` sheets, spot `first_spot`,\nthe first that joins a stack, through `first_count`, 2T or 3T, #24180 W49)."
```

Native metadata comparison only; runtime compatibility is not verified.
