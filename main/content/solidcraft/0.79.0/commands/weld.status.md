{
  "referenceBackend": "solidcraft",
  "referenceCategory": "weld",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "weld.status",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/weld.status.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/weld.status.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/weld.status.json)

## Input JSON Schema

Where the design's welds stand with their parts as they are now: each found again by its picks' names and built there. Read only: nothing is saved.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer \| null ` | No | One weld, by the identity weld.create returned; left out: every weld. | minimum: ` 0 `; format: ` "uint64" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Where the design's welds stand with their parts as they are now: each found again by its picks'\nnames and built there. Read only: nothing is saved.",
  "properties": {
    "id": {
      "description": "One weld, by the identity weld.create returned; left out: every weld.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "title": "WeldStatusParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Each weld's status, in the design's order.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` welds ` | ` array ` of ([` WeldStatusEntry `](#output-json-schema-type-weldstatusentry)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` welds `

- ` Array item ` — [` WeldStatusEntry `](#output-json-schema-type-weldstatusentry)

### Referenced types

#### Output JSON Schema type WeldStatusEntry

` object `

One weld's status.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | Weld identity. | minimum: ` 0 `; format: ` "uint64" ` |
| ` number ` | ` string ` | Yes | Visible weld number, W1, W2, etc. |  |
| ` status ` | [` WeldStatusKind `](#output-json-schema-type-weldstatuskind) | Yes |  |  |
| ` faces ` | ` array ` of (` integer `) | No | ambiguous: the pieces it was split into (that part's face indices), offered to pick from. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` fits_mm ` | ` number \| null ` | No | no\_longer\_fits: that size's value, mm. | format: ` "double" ` |
| ` last_good_shape ` | ` boolean ` | No | For every status but built: true when its bead on show is its last good shape (drawn in the theme's error colour), kept from when it last built in this session; left out when it shows none. |  |
| ` notes ` | ` array ` of ([` WeldStatusNote `](#output-json-schema-type-weldstatusnote)) | No | built: what the user is told of it (stops\_at\_gap: the bead stops at a gap in joint \`joint\`, a hole, cope or notch, and is built in \`stretches\` stretches, \`length\` mm in all; hole\_under\_toe: a hole lies under a toe of joint \`joint\`'s bead in the part \`part\`, and the bead is built over it; concavity\_past\_standard: the concave face takes joint \`joint\`'s throat to \`throat\` mm, under \`size\` mm, the throat of its legs, outside \`source\`; joints\_lost: \`count\` of its joints are gone with their part, face or edge, \`why\` the first, and the rest is built; angle\_outside\_standard / angle\_outside\_preparation: joint \`joint\`'s faces meet at \`degrees\`, outside \`least\` to \`most\` of \`source\`, built all the same; row\_past\_joint: \`built\` of the \`saved\` intermittent lengths fit on joint \`joint\`, \`length\` mm long; around\_ends\_flush: all around a foot flush with its part's ends, a bead along each side only; around\_sides\_flush: all around a foot with \`sides\` sides that have no corner, the bead round the others; around\_not\_built: the bead all around does not build (\`why\`), beads on the sides that do; convex\_built\_flat: a convex face the kernel cannot prove on the joint, built flat; stops\_past\_fillet\_angle: round a tube on a tube joint \`joint\`'s bead stops where the faces open past \`degrees\`, per \`source\`, and a groove weld is needed beyond; stops\_where\_leg\_leaves\_face: round a tube on a tube joint \`joint\`'s bead stops where a leg runs off its face, the faces meeting at \`degrees\`; clash: a bead runs into the part \`part\`, which the weld does not join, sharing \`volume\` mm³ of material around \`x\`, \`y\`, \`z\`; stack\_differs: spot \`spot\` goes through \`count\` sheets, spot \`first\_spot\`, the first that joins a stack, through \`first\_count\`, 2T or 3T, #24180 W49). |  |
| ` notices ` | ` array ` of (` string `) | No | Built: what the weld's builder had to say about it, in the builder's words (a gap bridged, a leg cut short), empty when it had nothing to say. |  |
| ` part ` | ` string \| null ` | No | ambiguous: the part whose face was split. |  |
| ` size ` | ` string \| null ` | No | no\_longer\_fits: the size that fits, its name among the weld's sizes (d, w, …). |  |
| ` why ` | ` string \| null ` | No | Why, in the builder's words: for every status but built. |  |


#### Output JSON Schema type WeldStatusKind

` string `

Built: where its picks' names are now. no\_longer\_fits: its picks are found but a size no longer fits. lost: a part, face or edge it was picked on is gone. ambiguous: a face it was picked on is split into pieces. failed: its picks are found but it does not build there. suppressed: a part, face or edge it was picked on is made by a suppressed or rolled back feature. converted: it is a body now (weld.to\_bodies, SY17); deleting that body lays it again. weld.status only reports this: it builds each weld on a copy of the design and keeps no shape. enum: ` ["built", "no_longer_fits", "lost", "ambiguous", "failed", "suppressed", "converted"] `


#### Output JSON Schema type WeldStatusNote

` object `

A note on a built weld: its code, the numbers its words take, and its words, by name.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` code ` | ` string ` | Yes |  |  |
| ` values ` | ` object ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` words ` | ` object ` | No | Words the note names (hole\_under\_toe: \`part\`, the part the hole is in; concavity\_past\_standard: \`source\`, the standard's rows; joints\_lost: \`why\`, the first lost joint's reason; clash: \`part\`, the part the bead runs into; stack\_differs: \`sheets\` and \`first\`, the parts of that spot's stack and of spot \`first\_spot\`'s, top sheet first). |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "WeldStatusEntry": {
      "description": "One weld's status.",
      "properties": {
        "faces": {
          "description": "ambiguous: the pieces it was split into (that part's face indices), offered to pick from.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fits_mm": {
          "description": "no_longer_fits: that size's value, mm.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "id": {
          "description": "Weld identity.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "last_good_shape": {
          "description": "For every status but built: true when its bead on show is its last good shape (drawn in the theme's error colour),\nkept from when it last built in this session; left out when it shows none.",
          "type": "boolean"
        },
        "notes": {
          "description": "built: what the user is told of it (stops_at_gap: the bead stops at a gap in joint `joint`,\na hole, cope or notch, and is built in `stretches` stretches, `length` mm in all;\nhole_under_toe: a hole lies under a toe of joint `joint`'s bead in the part `part`, and the\nbead is built over it; concavity_past_standard: the concave face takes joint `joint`'s\nthroat to `throat` mm, under `size` mm, the throat of its legs, outside `source`;\njoints_lost: `count` of its joints are gone with their part, face or edge, `why` the first,\nand the rest is built; angle_outside_standard / angle_outside_preparation: joint `joint`'s\nfaces meet at `degrees`, outside `least` to `most` of `source`, built all the same;\nrow_past_joint: `built` of the `saved` intermittent lengths fit on joint `joint`, `length`\nmm long; around_ends_flush: all around a foot flush with its part's ends, a bead along each\nside only; around_sides_flush: all around a foot with `sides` sides that have no corner, the\nbead round the others; around_not_built: the bead all around does not build (`why`), beads on\nthe sides that do; convex_built_flat: a convex face the kernel cannot prove on the joint, built flat;\nstops_past_fillet_angle: round a tube on a tube joint `joint`'s bead stops where the faces\nopen past `degrees`, per `source`, and a groove weld is needed beyond;\nstops_where_leg_leaves_face: round a tube on a tube joint `joint`'s bead stops where a leg\nruns off its face, the faces meeting at `degrees`; clash: a bead runs into the part `part`,\nwhich the weld does not join, sharing `volume` mm³ of material around `x`, `y`, `z`;\nstack_differs: spot `spot` goes through `count` sheets, spot `first_spot`,\nthe first that joins a stack, through `first_count`, 2T or 3T, #24180 W49).",
          "items": {
            "$ref": "#/$defs/WeldStatusNote"
          },
          "type": "array"
        },
        "notices": {
          "description": "Built: what the weld's builder had to say about it, in the builder's words (a gap bridged,\na leg cut short), empty when it had nothing to say.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "number": {
          "description": "Visible weld number, W1, W2, etc.",
          "type": "string"
        },
        "part": {
          "description": "ambiguous: the part whose face was split.",
          "type": [
            "string",
            "null"
          ]
        },
        "size": {
          "description": "no_longer_fits: the size that fits, its name among the weld's sizes (d, w, …).",
          "type": [
            "string",
            "null"
          ]
        },
        "status": {
          "$ref": "#/$defs/WeldStatusKind"
        },
        "why": {
          "description": "Why, in the builder's words: for every status but built.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "id",
        "number",
        "status"
      ],
      "type": "object"
    },
    "WeldStatusKind": {
      "description": "Built: where its picks' names are now. no_longer_fits: its picks are found but a size no longer\nfits. lost: a part, face or edge it was picked on is gone. ambiguous: a face it was picked on is\nsplit into pieces. failed: its picks are found but it does not build there. suppressed: a part,\nface or edge it was picked on is made by a suppressed or rolled back feature. converted: it is a\nbody now (weld.to_bodies, SY17); deleting that body lays it again. weld.status only\nreports this: it builds each weld on a copy of the design and keeps no shape.",
      "enum": [
        "built",
        "no_longer_fits",
        "lost",
        "ambiguous",
        "failed",
        "suppressed",
        "converted"
      ],
      "type": "string"
    },
    "WeldStatusNote": {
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
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "Each weld's status, in the design's order.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "welds": {
      "items": {
        "$ref": "#/$defs/WeldStatusEntry"
      },
      "type": "array"
    }
  },
  "required": [
    "welds"
  ],
  "title": "WeldStatuses",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
id?: one weld's identity (else every weld) → welds: [{id, number, status: built|no_longer_fits|lost|ambiguous|failed|suppressed, why?, notices?, size?, fits_mm?, part?, faces?, last_good_shape?: true when its bead on show is its last good shape, drawn in the error colour}], each weld found again by its picks' names on the parts as they are now; notices: a built weld's builder's words about it (a gap bridged, a leg cut short); nothing saved
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "weld",
  "id": "weld.status",
  "label": "Weld Status",
  "panel": "",
  "params": "id?: one weld's identity (else every weld) → welds: [{id, number, status: built|no_longer_fits|lost|ambiguous|failed|suppressed, why?, notices?, size?, fits_mm?, part?, faces?, last_good_shape?: true when its bead on show is its last good shape, drawn in the error colour}], each weld found again by its picks' names on the parts as they are now; notices: a built weld's builder's words about it (a gap bridged, a leg cut short); nothing saved",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
