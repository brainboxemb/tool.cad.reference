{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "weld.status — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-weld.status.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/weld.status.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/WeldStatusEntry/properties/last_good_shape ` | **Not present** | ` {"description": "For every status but built: true when its bead on show is its last good shape (drawn in the theme's error colour),\nkept from when it last built in this session; left out when it shows none.", "type": "boolean"} ` |
| ` /$defs/WeldStatusEntry/properties/notes ` | See value pair 2 | See value pair 2 |
| ` /$defs/WeldStatusEntry/properties/notices ` | **Not present** | ` {"description": "Built: what the weld's builder had to say about it, in the builder's words (a gap bridged,\na leg cut short), empty when it had nothing to say.", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/WeldStatusKind/description ` | See value pair 4 | See value pair 4 |
| ` /$defs/WeldStatusKind/enum ` | ` ["built", "no_longer_fits", "lost", "ambiguous", "failed", "suppressed"] ` | ` ["built", "no_longer_fits", "lost", "ambiguous", "failed", "suppressed", "converted"] ` |
| ` /$defs/WeldStatusNote ` | See value pair 6 | See value pair 6 |

#### Value pair 2: ` /$defs/WeldStatusEntry/properties/notes `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "built: what the user is told of it (stops_at_gap: the bead stops at a gap in joint `joint`,\na hole, cope or notch, and is built in `stretches` stretches, `length` mm in all;\nhole_under_toe: a hole lies under a toe of joint `joint`'s bead in the part `part`, and the\nbead is built over it; concavity_past_standard: the concave face takes joint `joint`'s\nthroat to `throat` mm, under `size` mm, the throat of its legs, outside `source`;\njoints_lost: `count` of its joints are gone with their part, face or edge, `why` the first,\nand the rest is built; angle_outside_standard / angle_outside_preparation: joint `joint`'s\nfaces meet at `degrees`, outside `least` to `most` of `source`, built all the same;\nrow_past_joint: `built` of the `saved` intermittent lengths fit on joint `joint`, `length`\nmm long; around_ends_flush: all around a foot flush with its part's ends, a bead along each\nside only; convex_built_flat: a convex face the kernel cannot prove on the joint, built flat;\nstops_past_fillet_angle: round a tube on a tube joint `joint`'s bead stops where the faces\nopen past `degrees`, per `source`, and a groove weld is needed beyond;\nstops_where_leg_leaves_face: round a tube on a tube joint `joint`'s bead stops where a leg\nruns off its face, the faces meeting at `degrees`; clash: a bead runs into the part `part`,\nwhich the weld does not join, sharing `volume` mm³ of material around `x`, `y`, `z`;\nstack_differs: spot `spot` goes through `count` sheets, spot `first_spot`,\nthe first that joins a stack, through `first_count`, 2T or 3T, #24180 W49).",
  "items": {
    "$ref": "#/$defs/WeldStatusNote"
  },
  "type": "array"
}
```

#### Value pair 4: ` /$defs/WeldStatusKind/description `

**0.61.0**

```json
"Built: where its picks' names are now. no_longer_fits: its picks are found but a size no longer\nfits. lost: a part, face or edge it was picked on is gone. ambiguous: a face it was picked on is\nsplit into pieces. failed: its picks are found but it does not build there. suppressed: a part,\nface or edge it was picked on is made by a suppressed or rolled back feature. weld.status only\nreports this: it builds each weld on a copy of the design and keeps no shape."
```

**0.73.0**

```json
"Built: where its picks' names are now. no_longer_fits: its picks are found but a size no longer\nfits. lost: a part, face or edge it was picked on is gone. ambiguous: a face it was picked on is\nsplit into pieces. failed: its picks are found but it does not build there. suppressed: a part,\nface or edge it was picked on is made by a suppressed or rolled back feature. converted: it is a\nbody now (weld.to_bodies, SY17); deleting that body lays it again. weld.status only\nreports this: it builds each weld on a copy of the design and keeps no shape."
```

#### Value pair 6: ` /$defs/WeldStatusNote `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A note on a built weld: its code, the numbers its words take, and its words, by name.",
  "properties": {
    "code": {
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "values": {
      "additionalProperties": {
        "format": "double",
        "type": "number"
      },
      "type": "object"
    },
    "words": {
      "additionalProperties": {
        "type": "string"
      },
      "description": "Words the note names (hole_under_toe: `part`, the part the hole is in;\nconcavity_past_standard: `source`, the standard's rows; joints_lost: `why`, the first lost\njoint's reason; clash: `part`, the part the bead runs into;\nstack_differs: `sheets` and `first`, the parts of that spot's stack and of\nspot `first_spot`'s, top sheet first).",
      "type": "object"
    }
  },
  "required": [
    "code",
    "values"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
