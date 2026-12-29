{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "build_panel",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/build_panel.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/build_panel.json)

BUILD: profile assemblies \> Commands

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/build_panel.json)

## Native command JSON Schema

Places a panel on a face or a slot frame of the frame's profiles. Result: component, occurrence, bound, fits, adds. model\_reference \{"section": "BUILD: profile assemblies"\} (its Commands and Placement). Its reference: model\_reference \{"command": "build\_panel"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` object ` | Yes | Where it goes: a face or a slot frame of one of the frame's profiles; the fields are in the reference's Placement |  |
| ` cmd ` | ` "build_panel" ` | Yes |  |  |
| ` part ` | ` object ` | Yes | The panel: \{"source": "S\<n\>", "config"\} reuses a source of the design (a library part is \{"library", "url", "rev", "component", "config"\}, which MCP refuses) |  |
| ` faces ` | ` array ` of (` object `) | No | A sheet on a face: more faces it covers, each \{"occurrence", "geometry"\} |  |
| ` name ` | ` string ` | No | Its name |  |
| ` parameters ` | ` object ` | No | Other source parameters by name: values or expressions |  |
| ` thickness ` | ` number \| string ` | No | Its thickness, for a part whose thickness is a parameter: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |


### Structure: ` at `

- ` across ` — ` string `: In parallel: centered on the side picked, or on the slot picked or nearest point; default: ` "middle" `; enum: ` ["middle", "slot"] `
- ` direction ` — ` array ` of (` number `): On an end: the new part's axis; for the first part the axis it runs along (+Z); minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` from ` — ` string `: What offset is measured from on a side; default: ` "a" `; enum: ` ["a", "b", "middle", "gap"] `
- ` geometry ` — ` string `: What was picked: a face or a frame of a placed part, or for the first part a plane, a point or a face; left out: grounded at point
- ` occurrence ` — ` string `: A path from the BUILD host (uids or names); "" for its own geometry
- ` offset ` — ` number \| string `: On a side: the offset from \`from\`; on a turned end: the new part's end from the target's outer side: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg")
- ` place ` — ` string `: A side or an end; auto: the pick decides; parallel: along the profile picked, a long face on its side (mitcad#2201); default: ` "auto" `; enum: ` ["auto", "side", "end", "parallel"] `
- ` point ` — ` array ` of (` number `): Where it was picked, in the host's coordinates, mm; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` snap ` — ` number `: The app's least snap distance, mm

### Structure: ` faces `

- ` Array item ` — ` object `

### Structure: ` part `

- ` component ` — ` string `: A library's component
- ` config ` — ` string `: Its configuration row (a size); left out: the source's default
- ` library ` — ` string `: A library
- ` parameters ` — ` object `: Values of its options by name (expressions of the design's parameters); the command's own parameters win
- ` rev ` — ` string `: The library's version
- ` source ` — ` string `: A source of the design; pattern: ` "^S[0-9]+$" `
- ` url ` — ` string `: The library's address

### Upstream examples (not replay-verified)

```json
[
  {
    "at": {
      "occurrence": "C1",
      "point": [
        0,
        0,
        300
      ]
    },
    "cmd": "build_panel",
    "part": {
      "source": "S3"
    },
    "thickness": 6
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Places a panel on a face or a slot frame of the frame's profiles. Result: component, occurrence, bound, fits, adds. model_reference {\"section\": \"BUILD: profile assemblies\"} (its Commands and Placement). Its reference: model_reference {\"command\": \"build_panel\"}.",
  "examples": [
    {
      "at": {
        "occurrence": "C1",
        "point": [
          0,
          0,
          300
        ]
      },
      "cmd": "build_panel",
      "part": {
        "source": "S3"
      },
      "thickness": 6
    }
  ],
  "properties": {
    "at": {
      "additionalProperties": false,
      "description": "Where it goes: a face or a slot frame of one of the frame's profiles; the fields are in the reference's Placement",
      "properties": {
        "across": {
          "default": "middle",
          "description": "In parallel: centered on the side picked, or on the slot picked or nearest point",
          "enum": [
            "middle",
            "slot"
          ],
          "type": "string"
        },
        "direction": {
          "description": "On an end: the new part's axis; for the first part the axis it runs along (+Z)",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "from": {
          "default": "a",
          "description": "What offset is measured from on a side",
          "enum": [
            "a",
            "b",
            "middle",
            "gap"
          ],
          "type": "string"
        },
        "geometry": {
          "description": "What was picked: a face or a frame of a placed part, or for the first part a plane, a point or a face; left out: grounded at point",
          "type": "string"
        },
        "occurrence": {
          "description": "A path from the BUILD host (uids or names); \"\" for its own geometry",
          "type": "string"
        },
        "offset": {
          "description": "On a side: the offset from `from`; on a turned end: the new part's end from the target's outer side: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
          "type": [
            "number",
            "string"
          ]
        },
        "place": {
          "default": "auto",
          "description": "A side or an end; auto: the pick decides; parallel: along the profile picked, a long face on its side (mitcad#2201)",
          "enum": [
            "auto",
            "side",
            "end",
            "parallel"
          ],
          "type": "string"
        },
        "point": {
          "description": "Where it was picked, in the host's coordinates, mm",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "snap": {
          "description": "The app's least snap distance, mm",
          "type": "number"
        }
      },
      "type": "object"
    },
    "cmd": {
      "const": "build_panel"
    },
    "faces": {
      "description": "A sheet on a face: more faces it covers, each {\"occurrence\", \"geometry\"}",
      "items": {
        "type": "object"
      },
      "type": "array"
    },
    "name": {
      "description": "Its name",
      "type": "string"
    },
    "parameters": {
      "description": "Other source parameters by name: values or expressions",
      "type": "object"
    },
    "part": {
      "additionalProperties": false,
      "description": "The panel: {\"source\": \"S<n>\", \"config\"} reuses a source of the design (a library part is {\"library\", \"url\", \"rev\", \"component\", \"config\"}, which MCP refuses)",
      "properties": {
        "component": {
          "description": "A library's component",
          "type": "string"
        },
        "config": {
          "description": "Its configuration row (a size); left out: the source's default",
          "type": "string"
        },
        "library": {
          "description": "A library",
          "type": "string"
        },
        "parameters": {
          "description": "Values of its options by name (expressions of the design's parameters); the command's own parameters win",
          "type": "object"
        },
        "rev": {
          "description": "The library's version",
          "type": "string"
        },
        "source": {
          "description": "A source of the design",
          "pattern": "^S[0-9]+$",
          "type": "string"
        },
        "url": {
          "description": "The library's address",
          "type": "string"
        }
      },
      "type": "object"
    },
    "thickness": {
      "description": "Its thickness, for a part whose thickness is a parameter: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "required": [
    "cmd",
    "at",
    "part"
  ],
  "title": "build_panel",
  "type": "object",
  "x-mitcad-restrictions": [
    "MCP runs it only with part.source, a source the design has (\"S1\": the library_parts query lists them); a part read from a library (part.library, url, rev) is refused.",
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

BUILD: profile assemblies > Commands

| Command | Fields | Result |
|---|---|---|
| `build_panel` | `at` (`{"occurrence", "geometry", "point"}`: a face or a slot frame of one of the frame's profiles, *Panels* below; a member's face for a sheet), `part`, `thickness` (for a part whose thickness is a parameter), `parameters`, `name`, `faces` (a sheet's further faces, [Sheets on a face](#sheets-on-a-face)) | `component`, `occurrence`, `bound`, `fits` (false, with `reason`, when a fixed-width sheet is too narrow or too wide), `adds` (the clamps of a surface panel); undo step `Place <designation>` |

### BUILD: profile assemblies > Commands

**Refusals.** The command changes nothing when:

- the role cannot go there (a panel, a connector or a fastener through
  `build_place`: they have `build_panel`, `build_connect` and their
  connector);

### BUILD: profile assemblies > Queries

| Query | Fields | Result |
|---|---|---|
| `build_preview` | `build_place`'s, `build_panel`'s or `build_connect`'s fields; a frame's with `frame` | what the command would do, without changing anything. A placing: `frame` (the new part's own axes at its end A, z running from A to B), `place` (`side`, `end`, `frame`, `geometry`, `grounded`, `points`, `edge`, `lines` or `parallel`, as `auto` decided), `length` (`value`: the length given, else what the part's ray gives in `mode`, else the source's default; `default`; `target`: what the ray meets first, `{occurrence, geometry}` with a frame of another BUILD part facing it, or the `bind` given, null when nothing; and `mode`), `ends` (`a`, `b`: `{angle, tilt}` or null; `target`: the target's end cut), `tilt` (radians), `snaps` (on a side: `{kind, offset, point}` for each place a click snaps to: `kind` `end_a`, `end_b`, `middle`, `gap`, `grid`, `inline` or `flush_face` (with `with`: `{component, occurrence, name}`, the profile it lines up with), `offset` the new part's near face from end A, `point` where its middle then stands on the slot, in the design), `side` (on a side: `{kind, from, offset, point, width, gap, with, across}`: the snap the click took (`end_a`, `end_b`, `middle`, `gap`, `grid`, `inline`, `flush_face`; `with` the profile of a line-up, else null), null between snaps, or `clamped` when the placement was kept within the target; the reference and the offset from it the click resolved to, or the typed ones, as `at.from` and `at.offset` take them; where the part stands; its width along the slot; `across`, how it stands across a side with several slots (`middle`, `slot`; null on a side with one slot); `foot`, where the part's frame meets the slot, a tilted part's foot long point, in the design; null elsewhere), `end` (on an end: `{zone, direction, turns, offset, mitre}`: `zone` `straight` or `edge` (what the click chose) or `given` (`at.direction`); `direction` the new part's axis in the host's coordinates; `turns` the four unit vectors square to the target in the host's coordinates, +x, +y, -x, -y of its end frame; `offset` a corner's offset, null when straight; `mitre` `{cut, angle}` the placement will use, the default resolved (`cut` `none`, `new`, `existing` or `shared`, `angle` in radians or null); null elsewhere), `closing` ([Frames of members](#frames-of-members)), `points` ([Members by two points](#members-by-two-points)), `spacing` ([Spacing sets](#spacing-sets)), `lines` ([Along sketch lines](#along-sketch-lines)), `parallel` ([Profiles in parallel](#profiles-in-parallel)), `host` (as `build_host` answers), `designation`, `warnings`. A panel: `frame`, `fits`, `reason`, `width`, `height`, `bound`. A connector: `frame`, `junction`, `fasteners` (`{frame, at}`), `fastener_parts`, `machining` (`{component, at, point, diameter, depth, thread}`), and a slot connector's `flip`, `flipped`, `flips`, `slot`, `slots`, `slot_frame`, `leans` and `frames` ([A connector's side and slot: Flip and Slot](#a-connectors-side-and-slot-flip-and-slot)); wood fasteners' `size` ([Wood fasteners](#wood-fasteners)); joinery's `cuts` ([Joinery](#joinery)). A frame: [BUILD: timber frames](#build-timber-frames), *Preview*. All: `body` (`"see analysis_shape"`) and `problems` (the refusal the command would give, then nothing else) |
| `build_parts` | | `parts`: for each BUILD component, `component`, `name`, `role`, `source`, `part`, `joint`, `designation`, `supplier`, `part_number`, `config`, `length`, `ends`, `bound` (`{feature, parameter, to: {occurrence, geometry}, mode, add}`, `add` the value in mm, a length to a face's offset; or null), `flip`, `rotate`, `tilt` (radians, 0 square), `machining` (its own, as `build_edit` takes it), `added_by`, `adds`, `junction`, `from` (a part on a side or a rail: `a`, `b`, `middle` or `gap`, else null), `gap` (from `gap`: the two profiles it is centred between, `[a, b]`, null for an end; else null), `offset` (a part on a side or a rail: its offset from `from` in mm, as `build_edit`'s `at.offset` takes it; a part that slides with no `from` recorded, a bearing on a shaft: from end A; a part on a plane or a face: its offset along the normal; else null), `from_ends` (a part whose `from` is set: `{a, b}`, where the axis of the part it is on meets its end A and its end B, in the design, `b` null when that has no length; else null), `ground` (true for a part on a plane or a face), `slides` (true for a part that slides on another by its joint, a carriage on its rail), `limits` (such a part on a part cut to length: `{min, max, default_min, default_max}` in mm from the target's end A to the part's frame, `min` and `max` the joint's, null when its joint has none; else null); and by what the part is: `along` ([Members along an edge](#members-along-an-edge), [Along sketch lines](#along-sketch-lines)), `parallel` ([Profiles in parallel](#profiles-in-parallel)), `kind`, `grade`, `set`, `spacing`, `cuts` and `board` ([Lists](#lists)), `seating` ([Wood fasteners](#wood-fasteners)), `frame`, `member`, `framing` and `frame_component` ([BUILD: timber frames](#build-timber-frames)), `frame_name` and `frame_kind` ([A frame along sketch lines](#a-frame-along-sketch-lines)), `end_cap`, `end_caps`, `cut_back` and `slotted` ([End caps](#end-caps)), `grain` ([Panels in the cut list and wood grain](#panels-in-the-cut-list-and-wood-grain)), `edge_banding` ([A panel's grain in the view and edge banding](#a-panels-grain-in-the-view-and-edge-banding)), `section` (`{sketch, region}` for a profile whose section is a sketch's region, else null, [A sketch's region as a profile's section](#a-sketchs-region-as-a-profiles-section)) |
| `build_junctions` | `components` (optional: only the junctions of these) | `junctions`: `id` (`<a's component>:<a's at>\|<b's component>:<b's at>`, stable while the two parts and their meeting stay), `kind` (`L`, `T`, `cross`, `inline`), `a` and `b` (`component`, `occurrence`, `at` (`end_a`, `end_b`, the slot frame, or `side` on a closed side), `frame` (the part's own axes at its end A), `at_frame` (the `at` frame)), `angle` (between the axes), `systems` (`B8/30`), `space` (the free room in the inner corner: `{"x", "y", "z"}`: along a, along b to its farther end, across), `connectors` (components already there), `wood` (two timber members, [Lists](#lists)); *How junctions are found* below |
| `build_end_meets` | `component` (optional: the ends it meets of this part only), `meets` (false: where the ends are only, none met; default true) | `ends`: each end of a profile cut to length: `component`, `occurrence`, `end` (`a`, `b`), `point` (where its axis ends), `out` (its axis out of the part), `leans` (`x`, `-x`, `y`, `-y`: where each tilt leans the cut's outward normal), `meets` (null, or the end it meets in a corner: `component`, `occurrence`, `end`, `angle` (each end's cut, half the corner), `lengthen` and `other_lengthen` (how far each end moves out for the outer corners to meet, negative in), `tilt` and `other_tilt` (the shared miter's, each leaning towards the other part), `away`, `across` (this end's other tilts: away from the other part, across the corner one way and the other), `problem` (why `shared_mitre` would be refused, in words, else null)), `why` (why it meets none, in words), `joint` (null, or the joint it is in: `kind` (`L` or `T`), `component` (the other profile), `end` (an L's other end, a T's null), `condition` (`mitre`, `butt`, `square`, `near_side`, `far_side`), `through` (a butt's profile that runs through, else null), `problem` (why the condition cannot be kept and changed, in words, else null), `warning` (stored member sections that are out of date, in words, else null); *Joint conditions*); `near` (the gap still taken, mm). *Ends that meet* |
| `build_cut_list` | `kerf` (optional, default 3 mm), `allowance`, `prices` and `welds` ([The cut list](#the-cut-list)) | `rows`, one per group of identical results (source, row, length, ends, machining and own features the same): `source`, `designation`, `supplier`, `part_number`, `config`, `length` (the part's length, its long point: the body's length on the long side of its angled ends), `ends` (`a`, `b`: `{angle, tilt}` or null), `machining` (`{at, diameter, depth, thread, connector}`: holes from connectors, and the part's own, `connector` null), `features` (how many own features the part has: holes, cuts), `quantity`, `mass` (each, kg; a section of a typed size: the value of its build block's `area_parameter`, the source's parameter of its area in the part's combination, times the density and the length), `components`, and for a section of a typed size, or a part of a source with text options ([Text options of a placed part](#text-options-of-a-placed-part)), `size` (its options' values but the length, `B 76.2, T 4.8`: its rows and stock apart from its source's other sizes). `stock`: per source and row (and typed size, whose `designation` is the source's name with its `size` in parentheses), cut from its longest stock length, `{"source", "designation", "stock_length", "pieces": [lengths in cutting order], "bars" (where each stock piece's cuts end in `pieces`), "needed", "offcut", "too_long"}`, longest pieces first into the first stock piece they fit (a kerf after each). `kerf`. `sheets` and `sheet_totals` (the panels), `plates` (end caps' plates), and with timber, profiled boards, `allowance`, `prices` or `welds` the fields of [The cut list](#the-cut-list). `other`: the parts list's rows of everything not in `rows`, `sheets` or `plates` |
| `build_host` | | the BUILD host (*Where parts go*): `component` (its uid), `name`, `path` (its first occurrence path from the root, uids joined by `/`, `""` for the root) and `active` (the active component); the app gives paths from it and points in its coordinates |

### BUILD: profile assemblies > Classes

- `build_place`, `build_connect` and `build_panel` read a new source from
  a library, so they are class `remote` (as `update_library_parts`).
  With `part.source` (a source already in the design) they need no
  library and are class `model`, which the MCP server allows
  (`classes::command_class_with`, which looks at the fields).
  `build_connect` with `joint` (no `part`) is class `model` too.

### BUILD: timber construction > Sheets on a face

`build_panel` with a sheet (`panel.mount: "face"`) picks a member's face
(a face frame, or a side face with `at.point`) and lays the sheet on it:

- `faces` (optional): more picks (`[{"occurrence", "geometry"}]`). The
  sheet covers the rectangle of the picked faces in the picked face's
  plane (x along the first member, y across); without `faces`, of every
  member face on that plane facing the same way.

- Its width and height, where they are parameters, are that rectangle's
  (numbers, not bound: placing it again sizes it again); a fixed size
  keeps its value and `fits` is false with `reason` when it does not cover
  the rectangle. `thickness` and `part.config` as for other panels.

- It is held by a `rigid` joint (not flipped) on the first member's face
  frame with a `frame_override`. The middle of the design's box at its
  sizes goes to the middle of the rectangle and the box's back (its least
  z) lies on the face, so the design may be drawn from a corner (a box
  from (0, 0, 0) to (W, H, T)) or centred; no frame of the sheet is read.
  The answer as for panels (`fits`, `bound` empty).
