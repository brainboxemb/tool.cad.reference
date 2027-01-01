{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "build_frame_plate",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/build_frame_plate.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/build_frame_plate.json)

Frame plates

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/build_frame_plate.json)

## Native command JSON Schema

Puts plates on the members of a steel frame (profiles and tubes cut to length), each a component of its own in its member's material that follows its members: a base plate on a free end, end plates bolted to another member's side or against its end, a splice plate over the joint of two members in line, a gusset in the corner of two. A place that has its plate has it changed. One undo step. Result: plates (component, occurrence, kind, member, end, other, name, designation, new), count, bolts, warnings (a hole near an edge, a bolt's head that does not lie flat); refusals in words (a mitered end without level, a plate inside another component, members that do not meet, a gusset longer than its member). The build\_frame\_plates query lists the plates and previews them. model\_reference \{"section": "Frame plates"\}. Its reference: model\_reference \{"command": "build\_frame\_plate"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` object `) | Yes | The places: a member and its end; other names the second member, which is found from the end or near when left out | minItems: ` 1 ` |
| ` cmd ` | ` "build_frame_plate" ` | Yes |  |  |
| ` kind ` | ` string ` | Yes | The plate | enum: ` ["base", "end", "splice", "gusset"] ` |
| ` thickness ` | ` number \| string ` | Yes | The plate's thickness, greater than 0: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` bolt ` | ` string ` | No | The bolts' size (M12) |  |
| ` bolts ` | ` object ` | No | The bolts put in the holes of an end or a splice plate: \{"screw": "iso4017" (or iso4762), "washer", "nut", "length", "library", "url", "rev", "screw\_part", "washer\_part", "size"\}, the hardware of Mount Component; left out: none. MCP reads only the sources the design has |  |
| ` both_sides ` | ` boolean ` | No | A splice plate on the opposite side too | default: ` false ` |
| ` corner ` | ` string ` | No | Its corners | default: ` "sharp" `; enum: ` ["sharp", "chamfer", "round"] ` |
| ` corner_cut ` | ` number \| string ` | No | The gusset's inner corner cut off, room for the members' weld: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` corner_size ` | ` number \| string ` | No | The corners' chamfer or radius: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` depth ` | ` number \| string ` | No | Its size the other way (a splice plate's along the members): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` direction ` | ` string ` | No | A base plate past the end, or in its last thickness's place | default: ` "outward" `; enum: ` ["outward", "inward"] ` |
| ` edge_distance ` | ` number \| string ` | No | From the edges to the holes' middles; left out: twice the diameter: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` fit ` | ` string ` | No | The clearance hole's fit | default: ` "normal" `; enum: ` ["fine", "normal", "coarse"] ` |
| ` hole_diameter ` | ` number \| string ` | No | The holes' diameter; left out: the clearance hole of bolt: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` holes ` | ` integer ` | No | Its holes, in even rows along two sides | default: ` 0 `; enum: ` [0, 2, 4, 6, 8] ` |
| ` leg1 ` | ` number \| string ` | No | A gusset's leg along the first member: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` leg2 ` | ` number \| string ` | No | Its leg along the other; left out: as leg1: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` level ` | ` string ` | No | A base plate square to the design's up direction or parallel to plane though its member leans; the member's end is cut to it | default: ` "none" `; enum: ` ["none", "up", "plane"] ` |
| ` nose ` | ` number \| string ` | No | The height of the cut tips; left out: the thickness: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` offset ` | ` number \| string ` | No | A gusset's offset across the members from there: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` overhang ` | ` array ` of (` number \| string `) | No | How far a base or end plate reaches past the section: one value, or those to -x, +x, -y and +y of the member | maxItems: ` 4 ` |
| ` plane ` | ` object ` | No | The plane of level plane, or a flat face: \{"body", "face"\} or a construction plane |  |
| ` plane_at ` | ` string ` | No | The occurrence path the plane is seen in; left out: the design's own |  |
| ` position ` | ` string ` | No | Where a gusset stands across the members | default: ` "middle" `; enum: ` ["middle", "side1", "side2"] ` |
| ` shape ` | ` string ` | No | A gusset's outline: clipped has its tips cut off | default: ` "triangle" `; enum: ` ["triangle", "clipped"] ` |
| ` side ` | ` string ` | No | The member's side a splice plate lies on; left out: the one towards near, else the one that looks up | enum: ` ["x", "-x", "y", "-y"] ` |
| ` slot_direction ` | ` string ` | No | The way the slots run | default: ` "x" `; enum: ` ["x", "y"] ` |
| ` slot_length ` | ` number \| string ` | No | Slots this long over all instead of round holes: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` spacing ` | ` number \| string ` | No | Two gussets this far apart, middle to middle: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` standards_region ` | ` string ` | No | Names it by the first standard of this region that its row has, kept with it; left out, or none of the region: the row's first standard. A part already placed keeps its own as long as it is of the same component | enum: ` ["international", "europe", "north_america", "japan", "korea", "china", "india"] ` |
| ` through ` | ` boolean ` | No | The bolts go through the whole member, not only its first wall | default: ` false ` |
| ` width ` | ` number \| string ` | No | Its size across the member; left out: the member's section and the overhang: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |


### Structure: ` at `

- ` Array item ` — ` object `
    - ` component ` — ` string ` (required in this object): The member (uid or name), or a frame plate to change
    - ` end ` — ` string `: Its end; left out: the one that meets the other member; enum: ` ["a", "b"] `
    - ` near ` — ` array ` of (` number `): A point near the corner or the side meant, in the design's coordinates, mm; minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` other ` — ` string `: The other member
    - ` other_end ` — ` string `: The other member's end; enum: ` ["a", "b"] `

### Structure: ` overhang `

- ` Array item ` — ` number \| string `

### Upstream examples (not replay-verified)

```json
[
  {
    "at": [
      {
        "component": "C2",
        "end": "a"
      }
    ],
    "bolt": "M12",
    "cmd": "build_frame_plate",
    "edge_distance": 20,
    "holes": 4,
    "kind": "base",
    "overhang": [
      40
    ],
    "thickness": 10
  },
  {
    "at": [
      {
        "component": "C2",
        "other": "C3"
      }
    ],
    "cmd": "build_frame_plate",
    "corner_cut": 10,
    "kind": "gusset",
    "leg1": 80,
    "leg2": 60,
    "thickness": "6 mm"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Puts plates on the members of a steel frame (profiles and tubes cut to length), each a component of its own in its member's material that follows its members: a base plate on a free end, end plates bolted to another member's side or against its end, a splice plate over the joint of two members in line, a gusset in the corner of two. A place that has its plate has it changed. One undo step. Result: plates (component, occurrence, kind, member, end, other, name, designation, new), count, bolts, warnings (a hole near an edge, a bolt's head that does not lie flat); refusals in words (a mitered end without level, a plate inside another component, members that do not meet, a gusset longer than its member). The build_frame_plates query lists the plates and previews them. model_reference {\"section\": \"Frame plates\"}. Its reference: model_reference {\"command\": \"build_frame_plate\"}.",
  "examples": [
    {
      "at": [
        {
          "component": "C2",
          "end": "a"
        }
      ],
      "bolt": "M12",
      "cmd": "build_frame_plate",
      "edge_distance": 20,
      "holes": 4,
      "kind": "base",
      "overhang": [
        40
      ],
      "thickness": 10
    },
    {
      "at": [
        {
          "component": "C2",
          "other": "C3"
        }
      ],
      "cmd": "build_frame_plate",
      "corner_cut": 10,
      "kind": "gusset",
      "leg1": 80,
      "leg2": 60,
      "thickness": "6 mm"
    }
  ],
  "properties": {
    "at": {
      "description": "The places: a member and its end; other names the second member, which is found from the end or near when left out",
      "items": {
        "additionalProperties": false,
        "properties": {
          "component": {
            "description": "The member (uid or name), or a frame plate to change",
            "type": "string"
          },
          "end": {
            "description": "Its end; left out: the one that meets the other member",
            "enum": [
              "a",
              "b"
            ],
            "type": "string"
          },
          "near": {
            "description": "A point near the corner or the side meant, in the design's coordinates, mm",
            "items": {
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "other": {
            "description": "The other member",
            "type": "string"
          },
          "other_end": {
            "description": "The other member's end",
            "enum": [
              "a",
              "b"
            ],
            "type": "string"
          }
        },
        "required": [
          "component"
        ],
        "type": "object"
      },
      "minItems": 1,
      "type": "array"
    },
    "bolt": {
      "description": "The bolts' size (M12)",
      "type": "string"
    },
    "bolts": {
      "description": "The bolts put in the holes of an end or a splice plate: {\"screw\": \"iso4017\" (or iso4762), \"washer\", \"nut\", \"length\", \"library\", \"url\", \"rev\", \"screw_part\", \"washer_part\", \"size\"}, the hardware of Mount Component; left out: none. MCP reads only the sources the design has",
      "type": "object"
    },
    "both_sides": {
      "default": false,
      "description": "A splice plate on the opposite side too",
      "type": "boolean"
    },
    "cmd": {
      "const": "build_frame_plate"
    },
    "corner": {
      "default": "sharp",
      "description": "Its corners",
      "enum": [
        "sharp",
        "chamfer",
        "round"
      ],
      "type": "string"
    },
    "corner_cut": {
      "description": "The gusset's inner corner cut off, room for the members' weld: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "corner_size": {
      "description": "The corners' chamfer or radius: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "depth": {
      "description": "Its size the other way (a splice plate's along the members): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "direction": {
      "default": "outward",
      "description": "A base plate past the end, or in its last thickness's place",
      "enum": [
        "outward",
        "inward"
      ],
      "type": "string"
    },
    "edge_distance": {
      "description": "From the edges to the holes' middles; left out: twice the diameter: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "fit": {
      "default": "normal",
      "description": "The clearance hole's fit",
      "enum": [
        "fine",
        "normal",
        "coarse"
      ],
      "type": "string"
    },
    "hole_diameter": {
      "description": "The holes' diameter; left out: the clearance hole of bolt: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "holes": {
      "default": 0,
      "description": "Its holes, in even rows along two sides",
      "enum": [
        0,
        2,
        4,
        6,
        8
      ],
      "type": "integer"
    },
    "kind": {
      "description": "The plate",
      "enum": [
        "base",
        "end",
        "splice",
        "gusset"
      ],
      "type": "string"
    },
    "leg1": {
      "description": "A gusset's leg along the first member: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "leg2": {
      "description": "Its leg along the other; left out: as leg1: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "level": {
      "default": "none",
      "description": "A base plate square to the design's up direction or parallel to plane though its member leans; the member's end is cut to it",
      "enum": [
        "none",
        "up",
        "plane"
      ],
      "type": "string"
    },
    "nose": {
      "description": "The height of the cut tips; left out: the thickness: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "offset": {
      "description": "A gusset's offset across the members from there: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "overhang": {
      "description": "How far a base or end plate reaches past the section: one value, or those to -x, +x, -y and +y of the member",
      "items": {
        "type": [
          "number",
          "string"
        ]
      },
      "maxItems": 4,
      "type": "array"
    },
    "plane": {
      "description": "The plane of level plane, or a flat face: {\"body\", \"face\"} or a construction plane",
      "type": "object"
    },
    "plane_at": {
      "description": "The occurrence path the plane is seen in; left out: the design's own",
      "type": "string"
    },
    "position": {
      "default": "middle",
      "description": "Where a gusset stands across the members",
      "enum": [
        "middle",
        "side1",
        "side2"
      ],
      "type": "string"
    },
    "shape": {
      "default": "triangle",
      "description": "A gusset's outline: clipped has its tips cut off",
      "enum": [
        "triangle",
        "clipped"
      ],
      "type": "string"
    },
    "side": {
      "description": "The member's side a splice plate lies on; left out: the one towards near, else the one that looks up",
      "enum": [
        "x",
        "-x",
        "y",
        "-y"
      ],
      "type": "string"
    },
    "slot_direction": {
      "default": "x",
      "description": "The way the slots run",
      "enum": [
        "x",
        "y"
      ],
      "type": "string"
    },
    "slot_length": {
      "description": "Slots this long over all instead of round holes: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "spacing": {
      "description": "Two gussets this far apart, middle to middle: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "standards_region": {
      "description": "Names it by the first standard of this region that its row has, kept with it; left out, or none of the region: the row's first standard. A part already placed keeps its own as long as it is of the same component",
      "enum": [
        "international",
        "europe",
        "north_america",
        "japan",
        "korea",
        "china",
        "india"
      ],
      "type": "string"
    },
    "thickness": {
      "description": "The plate's thickness, greater than 0: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "through": {
      "default": false,
      "description": "The bolts go through the whole member, not only its first wall",
      "type": "boolean"
    },
    "width": {
      "description": "Its size across the member; left out: the member's section and the overhang: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "required": [
    "cmd",
    "kind",
    "at",
    "thickness"
  ],
  "title": "build_frame_plate",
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

## Frame plates

Base plates, end plates, splice plates and gussets of a steel frame (the
app's Frame Plate). `build_frame_plate` puts them on profiles and tubes
cut to length. Each plate is a BUILD part of its own: a component named
`<member> Base Plate`, `… End Plate`, `… Splice Plate` or `… Gusset`
(role `frame_plate`, no library source) whose body is a `frame_plate`
feature, joined to its member's end frame by a rigid joint, flipped. It
is worked out from its members at every recompute, so it follows when
they move, turn, get longer or change size. It has its member's material
and look.

```json
{"cmd": "build_frame_plate", "kind": "base",
 "at": [{"component": "C2", "end": "a"}, {"component": "C3", "end": "a"}],
 "thickness": 10, "overhang": [40], "holes": 4, "bolt": "M12", "edge_distance": 20}
{"cmd": "build_frame_plate", "kind": "end", "at": [{"component": "C4", "end": "b"}],
 "thickness": "8 mm", "overhang": [0, 0, 40, 40], "holes": 4, "bolt": "M10",
 "bolts": {"screw": "iso4017", "washer": true, "nut": true}}
{"cmd": "build_frame_plate", "kind": "gusset",
 "at": [{"component": "C2", "other": "C5", "near": [60, 0, 900]}],
 "thickness": "6 mm", "leg1": 80, "leg2": 60, "corner_cut": 10}
```

- `kind`:
  - `base`: a plate across a member's end.
  - `end`: a plate in the place of the member's last thickness, bolted to
    the member the end stands against. Against that member's side the
    bolts go through its wall too; against its end (two members in line)
    both ends get a plate, the second one *mated*. An end that meets no
    member is refused.
  - `splice`: a flat plate on a side of two members in line, over their
    joint; without holes it is one to weld.
  - `gusset`: a plate in the corner of two members at any angle.
- `at`: the places. `component` is the member, `end` (`a`, `b`) its end,
  left out the one that meets the other member; `other` and `other_end`
  the other member; `near` a point near the corner or the side meant, in
  the design's coordinates. A gusset without `other` goes in the member's
  corner nearest to `near` (else to `end`). A member that runs on both ways
  past a corner has its gusset on the side of `near`. `component` may be a
  frame plate instead: its own place. **A place that has its plate has it
  changed**, not doubled (a base plate becomes an end plate and the other
  way round; the other kinds stay what they are).
- `thickness`: greater than 0.
- `width` and `depth` (base, end: across the member along its x and y; a
  splice plate's width across the members, its depth along them), else
  `overhang`: one value for every side, or four, to −x, +x, −y and +y of
  the member, so an end plate can be taller to one side. A splice plate
  without them is as wide as the member and twice as long.
- `corner` (`sharp`, `chamfer`, `round`) with `corner_size`.
- `holes`: 0, 2, 4, 6 or 8, in even rows along the two sides, their
  middles `edge_distance` from the edges (left out: twice the diameter);
  `hole_diameter`, left out the clearance hole of `bolt` (`M12`) in `fit`
  (`fine`, `normal`, `coarse`); `slot_length` over all and
  `slot_direction` (`x`, `y`) for slots.
- `direction` of a base plate: `outward` (past the end) or `inward` (the
  member shortened by the thickness, the plate in its place).
- `level` of a base plate: `none`, `up` (square to the design's up
  direction) or `plane` with `plane` (a `geom_ref` to a plane or a flat
  face, seen in the occurrence path `plane_at`): the plate is level though
  its member leans, up to 80 degrees, and the member's end is cut to it.
  Its miter, if it has one, goes.
- `side` of a splice plate (`x`, `-x`, `y`, `-y` of the member's end
  frame; left out the side towards `near`, else the one that looks up),
  `both_sides` a plate on the opposite side too: its bolts then go through
  everything between.
- `through`: an end or splice plate's bolts go through the whole member,
  not only its first wall.
- A gusset's `leg1` and `leg2` (left out: as `leg1`) along the members
  from their inner corner, `shape` (`triangle`, `clipped`: its tips cut
  off square to the legs, `nose` high, left out the thickness),
  `corner_cut` (its inner corner cut off, room for the members' weld),
  `position` (`middle`, `side1`, `side2`) with `offset` across the
  members, and `spacing`: two gussets, that far apart middle to middle.
- `bolts` of an end or a splice plate: Mount Component's hardware
  (`screw`, `washer`, `nut`, `length`, `library`, `screw_part`,
  `washer_part`, `size`). Bolts, washers and nuts from the library are put
  in every hole that has something behind it, each bolt long enough for
  what it holds together, its washers, its nut and 2 mm. The length is the
  next one the library has. Left out: no bolts. Changing the plate makes
  its bolts anew, or takes them away.
- `standards_region`: the region whose standards the bolts are named by, as
  [a part's own](#the-standard-a-part-is-named-by); a plate that has bolts
  already keeps theirs.

The answer lists the `plates` (`component`, `occurrence`, `kind`,
`member`, `end`, `other`, `name`, `designation`, `new`), their `count`,
the `bolts` (components) and `warnings`; one undo step, `Base Plate
<member>` (`Base Plate x<n>` for several).

**Warnings, in words.** A hole nearer to an edge than 1.2 times its
diameter; a bolt's head that does not lie flat on the plate; a hole that
meets the member's wall; a hole with nothing behind it; a bolt too short.

**Refusals, in words.** A mitered end without `level`; a plate that would
be inside another component of the frame; members that do not meet, or run
in line (a gusset); a gusset longer than its member from the corner on; a
splice on a round member; an end with an end cap or a cope; holes that do
not fit on the plate or run into each other; a part that is no profile cut
to length. `build_edit` refuses to miter an end that has a plate which is
not level.

**Removing.** A member's record lists its plates among what it `adds`:
they go with it (`build_remove`), with their bolts and the holes they
made, and a plate goes with either of its members. A plate removed alone
gives its member its length back. Both plates of a pair go together; a
gusset of two goes alone.

**The features.**

```json
{"type": "frame_plate", "kind": "base", "member": "F7", "end": "a",
 "thickness": 10, "overhang": [40], "holes": 4, "hole_diameter": 14, "edge_distance": 20}
{"type": "plate_cut", "member": "F9", "plate": "F12", "holes": true}
```

`FramePlate<n>` (`frame_plate`) has the fields above, `member` and `other`
the members' derived parts, `links` where they are seen (by their bodies:
`source` the member's occurrence path, `target` the plate's), `mated` for
the second plate of a pair and `bolt` the bolt's size. Its body `<F>.b0`
lies flat in its component, the thickness from z = 0 up, with an
extrusion's face names; its frames are `<F>:mount(seat)` and, for hole
`i`, `<F>:mount(bolt<i>)` (under the bolt's head, z along the shank) and
`<F>:mount(nut<i>)` (on the far side of what the bolt holds, z towards
it). `PlateCut<n>` (`plate_cut`) is a feature of a member: with `level` its
end cut to the level plate, the cut keeping the end's face name, with
`holes` the plate's bolt holes through it.

**Queries.** `build_frame_plates` lists the design's `plates`:
`component`, `feature`, `lead` (the plate a second one goes with), `kind`,
`member`, `end`, `other`, `other_end`, `designation` (`Plate 120 x 120 x
10`), `size`, `area`, `holes_text`, `thickness_mm`, `fields` (the
command's fields, lengths as their expressions), `given` (its `bolts`,
`fit`, `offset`, `spacing` and `standards_region` as they were given) and
`bolts`. With
`input` (the fields of `build_frame_plate`) it also previews without
changing the design: `preview`, each place with `component`, `name`,
`end`, `other`, `existing`, its `plates` (`outline` and `holes` as points
in the design's coordinates, `along` the vector across the thickness,
`size`, `thickness`, `area`), `warnings`, `hole_problems` (`text` and the
point `at`) and `bolts` (`size`, `length`); and `problems`, each refusal
with the `component` it is about and its `text`.

`build_parts` gives a plate its `frame_plate` (as the query's entries) and
its `designation`, a member its `frame_plates` (`{"a", "b"}`: the base or
end plate there). `build_cut_list` lists the plates in `plates` with the
end caps, equal ones in one row: `designation`, `width`, `height`,
`thickness`, `area`, `holes` (`4 x 14 mm`), `material`, `mass`,
`quantity`, `frame` (true for these, false for an end cap's); a member's bolt holes are in its row's machining, and a member
cut to a level plate has `level` (`{"a", "b"}`, radians) and the length to
saw, its longest side. A plate goes on a cut sheet by its body like any
other plate, with its holes.

Code: `core/model/src/features/frame_plate.rs`,
`core/model/src/features/frame_plate/shape.rs`,
`core/model/src/features/plate_cut.rs`,
`core/model-build/src/frame_plate.rs`; tests
`core/model-tests/build-frames/src/frame_plate_tests.rs`, the command line
test `cli.build_frame_plates` and the UI test
`tools/ui-build-frame-plate-test.sh`.
