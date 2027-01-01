{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "build_connect",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/build_connect.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/build_connect.json)

BUILD: profile assemblies \> Commands

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/build_connect.json)

## Native command JSON Schema

Connects the members of a junction with a connector or fastener, or cuts joinery. A slot connector's fasteners go into its holes, moved along elongated ones so that their heads keep clear of each other. Result: component, occurrence, part, mounts, adds, warnings (and cuts with joint; members and count with slot each; clashes with the fasteners that still touch and their overlap in mm). model\_reference \{"section": "BUILD: profile assemblies"\} (its Commands and Placement). Its reference: model\_reference \{"command": "build\_connect"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "build_connect" ` | Yes |  |  |
| ` connection ` | ` object ` | No | A library's connection instead of part: its connector, its screws and its holes in both profiles, for a profile's end on another's slot |  |
| ` count ` | ` integer ` | No | How many screws or nails (default 2) | minimum: ` 0 ` |
| ` disconnect ` | ` boolean ` | No | Only takes what connects them away, with its holes in both profiles | default: ` false ` |
| ` end ` | ` object ` | No | A post base's member end |  |
| ` fasteners ` | ` boolean ` | No | Its fasteners too | default: ` true ` |
| ` flip ` | ` boolean ` | No | A slot connector: its legs swapped between the two profiles from where the default puts them (its side wall on the other edge); build\_preview's leans says which way its body leans |  |
| ` joint ` | ` object ` | No | Joinery instead of a part |  |
| ` junction ` | ` string ` | No | A junction (an id from the build\_junctions query); a post base names end instead |  |
| ` junctions ` | ` array ` of (` string `) | No | More junctions connected the same way, in one undo step |  |
| ` machining ` | ` boolean ` | No | The holes it needs | default: ` true ` |
| ` name ` | ` string ` | No | Its name |  |
| ` part ` | ` object ` | No | The connector or wood fastener; left out with joint: \{"source": "S\<n\>", "config"\} reuses a source of the design; \{"library", "component", "config"\} takes a component of a library installed in MitCad |  |
| ` replace ` | ` boolean ` | No | What connects the profiles there now goes first, with its own holes; without it a connected junction is refused | default: ` false ` |
| ` side ` | ` string ` | No | An angle bracket's side of member a | enum: ` ["x+", "x-", "y+", "y-"] ` |
| ` slot ` | ` integer ` \| ` string ` | No | A slot connector on a side with two or more slots: the slot (counted from 1 by the slot frames' numbers), or each (one connector on each slot, one undo step); left out, the first slot across the side |  |


### Structure: ` connection `

- ` flip ` — ` boolean `: The other way round: the hole across the profile from its other side; default: ` false `
- ` id ` — ` string ` (required in this object): The connection's id, or a connector component's
- ` library ` — ` string `: The library that lists it
- ` mounted ` — ` boolean `: Ordered mounted in the profile (a quick connector): the cut list gives the profile's code for it; default: ` false `
- ` rev ` — ` string `: The library's version; left out: the newest on this computer
- ` standards_region ` — ` string `: Names it by the first standard of this region that its row has, kept with it; left out, or none of the region: the row's first standard. A part already placed keeps its own as long as it is of the same component; enum: ` ["international", "europe", "north_america", "japan", "korea", "china", "india"] `
- ` url ` — ` string `: The library's address

### Structure: ` joint `

- ` depth ` — ` number \| string `: The cut's depth: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg")
- ` kind ` — ` string ` (required in this object): enum: ` ["housing", "notch", "half_lap"] `
- ` on ` — ` string `: The member a notch is cut in; enum: ` ["a", "b"] `

### Structure: ` junctions `

- ` Array item ` — ` string `

### Structure: ` part `

- ` component ` — ` string `: The component's id in the library
- ` config ` — ` string `: Its configuration row (a size); left out: the source's default
- ` library ` — ` string `: The library's id (the installed\_libraries query)
- ` parameters ` — ` object `: Values of its options by name (expressions of the design's parameters); the command's own parameters win
- ` rev ` — ` string `: The library's version, a tag or a commit; left out: the newest installed
- ` source ` — ` string `: A source of the design; pattern: ` "^S[0-9]+$" `
- ` standards_region ` — ` string `: Names it by the first standard of this region that its row has, kept with it; left out, or none of the region: the row's first standard. A part already placed keeps its own as long as it is of the same component; enum: ` ["international", "europe", "north_america", "japan", "korea", "china", "india"] `
- ` url ` — ` string `: The library's address; left out: any installed library of that id

### Structure: ` slot `

- ` oneOf 1 ` — ` integer `: minimum: ` 1 `
- ` oneOf 2 ` — ` string `: enum: ` ["each"] `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "build_connect",
    "junction": "C5:end_a|C3:face_xp",
    "part": {
      "source": "S2"
    }
  },
  {
    "cmd": "build_connect",
    "joint": {
      "kind": "half_lap"
    },
    "junction": "C7:end_b|C6:side"
  },
  {
    "cmd": "build_connect",
    "connection": {
      "id": "standard-i5",
      "library": "mitcad-parts"
    },
    "junction": "C5:end_a|C3:slot_x+_1",
    "replace": true
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Connects the members of a junction with a connector or fastener, or cuts joinery. A slot connector's fasteners go into its holes, moved along elongated ones so that their heads keep clear of each other. Result: component, occurrence, part, mounts, adds, warnings (and cuts with joint; members and count with slot each; clashes with the fasteners that still touch and their overlap in mm). model_reference {\"section\": \"BUILD: profile assemblies\"} (its Commands and Placement). Its reference: model_reference {\"command\": \"build_connect\"}.",
  "examples": [
    {
      "cmd": "build_connect",
      "junction": "C5:end_a|C3:face_xp",
      "part": {
        "source": "S2"
      }
    },
    {
      "cmd": "build_connect",
      "joint": {
        "kind": "half_lap"
      },
      "junction": "C7:end_b|C6:side"
    },
    {
      "cmd": "build_connect",
      "connection": {
        "id": "standard-i5",
        "library": "mitcad-parts"
      },
      "junction": "C5:end_a|C3:slot_x+_1",
      "replace": true
    }
  ],
  "properties": {
    "cmd": {
      "const": "build_connect"
    },
    "connection": {
      "additionalProperties": false,
      "description": "A library's connection instead of part: its connector, its screws and its holes in both profiles, for a profile's end on another's slot",
      "properties": {
        "flip": {
          "default": false,
          "description": "The other way round: the hole across the profile from its other side",
          "type": "boolean"
        },
        "id": {
          "description": "The connection's id, or a connector component's",
          "type": "string"
        },
        "library": {
          "description": "The library that lists it",
          "type": "string"
        },
        "mounted": {
          "default": false,
          "description": "Ordered mounted in the profile (a quick connector): the cut list gives the profile's code for it",
          "type": "boolean"
        },
        "rev": {
          "description": "The library's version; left out: the newest on this computer",
          "type": "string"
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
        "url": {
          "description": "The library's address",
          "type": "string"
        }
      },
      "required": [
        "id"
      ],
      "type": "object"
    },
    "count": {
      "description": "How many screws or nails (default 2)",
      "minimum": 0,
      "type": "integer"
    },
    "disconnect": {
      "default": false,
      "description": "Only takes what connects them away, with its holes in both profiles",
      "type": "boolean"
    },
    "end": {
      "description": "A post base's member end",
      "type": "object"
    },
    "fasteners": {
      "default": true,
      "description": "Its fasteners too",
      "type": "boolean"
    },
    "flip": {
      "description": "A slot connector: its legs swapped between the two profiles from where the default puts them (its side wall on the other edge); build_preview's leans says which way its body leans",
      "type": "boolean"
    },
    "joint": {
      "additionalProperties": false,
      "description": "Joinery instead of a part",
      "properties": {
        "depth": {
          "description": "The cut's depth: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
          "type": [
            "number",
            "string"
          ]
        },
        "kind": {
          "enum": [
            "housing",
            "notch",
            "half_lap"
          ],
          "type": "string"
        },
        "on": {
          "description": "The member a notch is cut in",
          "enum": [
            "a",
            "b"
          ],
          "type": "string"
        }
      },
      "required": [
        "kind"
      ],
      "type": "object"
    },
    "junction": {
      "description": "A junction (an id from the build_junctions query); a post base names end instead",
      "type": "string"
    },
    "junctions": {
      "description": "More junctions connected the same way, in one undo step",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "machining": {
      "default": true,
      "description": "The holes it needs",
      "type": "boolean"
    },
    "name": {
      "description": "Its name",
      "type": "string"
    },
    "part": {
      "additionalProperties": false,
      "description": "The connector or wood fastener; left out with joint: {\"source\": \"S<n>\", \"config\"} reuses a source of the design; {\"library\", \"component\", \"config\"} takes a component of a library installed in MitCad",
      "properties": {
        "component": {
          "description": "The component's id in the library",
          "type": "string"
        },
        "config": {
          "description": "Its configuration row (a size); left out: the source's default",
          "type": "string"
        },
        "library": {
          "description": "The library's id (the installed_libraries query)",
          "type": "string"
        },
        "parameters": {
          "description": "Values of its options by name (expressions of the design's parameters); the command's own parameters win",
          "type": "object"
        },
        "rev": {
          "description": "The library's version, a tag or a commit; left out: the newest installed",
          "type": "string"
        },
        "source": {
          "description": "A source of the design",
          "pattern": "^S[0-9]+$",
          "type": "string"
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
        "url": {
          "description": "The library's address; left out: any installed library of that id",
          "type": "string"
        }
      },
      "type": "object"
    },
    "replace": {
      "default": false,
      "description": "What connects the profiles there now goes first, with its own holes; without it a connected junction is refused",
      "type": "boolean"
    },
    "side": {
      "description": "An angle bracket's side of member a",
      "enum": [
        "x+",
        "x-",
        "y+",
        "y-"
      ],
      "type": "string"
    },
    "slot": {
      "description": "A slot connector on a side with two or more slots: the slot (counted from 1 by the slot frames' numbers), or each (one connector on each slot, one undo step); left out, the first slot across the side",
      "oneOf": [
        {
          "minimum": 1,
          "type": "integer"
        },
        {
          "enum": [
            "each"
          ],
          "type": "string"
        }
      ]
    }
  },
  "required": [
    "cmd"
  ],
  "title": "build_connect",
  "type": "object",
  "x-mitcad-restrictions": [
    "MCP runs it with part.source, a source the design has (\"S1\": the library_parts query lists them), or with part.library and part.component, a component of a library installed in MitCad (the installed_libraries query lists them; read from this computer, never fetched); a library that is not installed is refused: install it in MitCad first. Joinery (joint) reads no library; a connection is read from the libraries on this computer.",
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

BUILD: profile assemblies > Commands

| Command | Fields | Result |
|---|---|---|
| `build_connect` | `junction` (an id from `build_junctions`), `part` (as `build_place`'s), `fasteners` (default true), `machining` (default true), `name`; a slot connector's `flip` and `slot` ([A connector's side and slot: Flip and Slot](#a-connectors-side-and-slot-flip-and-slot)); a wood fastener's `count` ([Wood fasteners](#wood-fasteners)); an outer connector's `side` and, for a post base instead of `junction`, `end` ([Brackets, hangers and post bases](#brackets-hangers-and-post-bases)); `joint` instead of `part` ([Joinery](#joinery)); `connection` instead of `part`, `junctions`, `replace` and `disconnect` ([Connections](#connections)) | `component`, `occurrence`, `part`, `mounts`, `adds`, `warnings` (a fastener that cannot be read is left out with a warning); fasteners that still touch each other: `clashes` ([Connector fasteners kept clear](#connector-fasteners-kept-clear)); with `slot` `each` also `members` and `count`; with `joint` `component` null, `features` and `cuts`; undo step `Connect <designation>` (joinery's `Connect <kind>`) |

### BUILD: profile assemblies > Commands

**Refusals.** The command changes nothing when:

- the role cannot go there (a panel, a connector or a fastener through
  `build_place`: they have `build_panel`, `build_connect` and their
  connector);

### BUILD: profile assemblies > Queries

| Query | Fields | Result |
|---|---|---|
| `build_preview` | `build_place`'s, `build_panel`'s or `build_connect`'s fields; a frame's with `frame` | what the command would do, without changing anything. A placing: `frame` (the new part's own axes at its end A, z running from A to B), `axis`, `lifted` and `note` ([What a placing answers of the part](#what-a-placing-answers-of-the-part)), `place` (`side`, `end`, `frame`, `geometry`, `grounded`, `points`, `edge`, `lines` or `parallel`, as `auto` decided), `length` (`value`: the length given, else what the part's ray gives in `mode`, else the source's default; `default`; `target`: what the ray meets first, `{occurrence, geometry}` with a frame of another BUILD part facing it, or the `bind` given, null when nothing; and `mode`), `ends` (`a`, `b`: `{angle, tilt}` or null; `target`: the target's end cut), `tilt` (radians), `snaps` (on a side: `{kind, offset, point}` for each place a click snaps to: `kind` `end_a`, `end_b`, `middle`, `gap`, `grid`, `inline` or `flush_face` (with `with`: `{component, occurrence, name}`, the profile it lines up with), `offset` the new part's near face from end A, `point` where its middle then stands on the slot, in the design), `side` (on a side: `{kind, from, offset, point, width, gap, with, across}`: the snap the click took (`end_a`, `end_b`, `middle`, `gap`, `grid`, `inline`, `flush_face`; `with` the profile of a line-up, else null), null between snaps, or `clamped` when the placement was kept within the target; the reference and the offset from it the click resolved to, or the typed ones, as `at.from` and `at.offset` take them; where the part stands; its width along the slot; `across`, how it stands across a side with several slots (`middle`, `slot`; null on a side with one slot); `foot`, where the part's frame meets the slot, a tilted part's foot long point, in the design; null elsewhere), `end` (on an end: `{zone, direction, turns, offset, mitre}`: `zone` `straight` or `edge` (what the click chose) or `given` (`at.direction`); `direction` the new part's axis in the host's coordinates; `turns` the four unit vectors square to the target in the host's coordinates, +x, +y, -x, -y of its end frame; `offset` a corner's offset, null when straight; `mitre` `{cut, angle}` the placement will use, the default resolved (`cut` `none`, `new`, `existing` or `shared`, `angle` in radians or null); null elsewhere), `closing` ([Frames of members](#frames-of-members)), `points` ([Members by two points](#members-by-two-points)), `spacing` ([Spacing sets](#spacing-sets)), `lines` ([Along sketch lines](#along-sketch-lines)), `parallel` ([Profiles in parallel](#profiles-in-parallel)), `host` (as `build_host` answers), `designation`, `warnings`. A panel: `frame`, `fits`, `reason`, `width`, `height`, `bound`. A connector: `frame`, `junction`, `fasteners` (`{frame, at}`), `fastener_parts`, `machining` (`{component, at, point, diameter, depth, thread}`), and a slot connector's `flip`, `flipped`, `flips`, `slot`, `slots`, `slot_frame`, `leans` and `frames` ([A connector's side and slot: Flip and Slot](#a-connectors-side-and-slot-flip-and-slot)); wood fasteners' `size` ([Wood fasteners](#wood-fasteners)); joinery's `cuts` ([Joinery](#joinery)). A frame: [BUILD: timber frames](#build-timber-frames), *Preview*. All: `body` (`"see analysis_shape"`) and `problems` (the refusal the command would give, then nothing else) |
| `build_parts` | | `parts`: for each BUILD component, `component`, `name`, `role`, `source`, `part`, `joint`, `designation`, `supplier`, `part_number`, `config`, `length`, `ends`, `bound` (`{feature, parameter, to: {occurrence, geometry}, mode, add}`, `add` the value in mm, a length to a face's offset; or null), `flip`, `rotate`, `tilt` (radians, 0 square), `machining` (its own, as `build_edit` takes it), `added_by`, `adds`, `junction`, `from` (a part on a side or a rail: `a`, `b`, `middle` or `gap`, else null), `gap` (from `gap`: the two profiles it is centred between, `[a, b]`, null for an end; else null), `offset` (a part on a side or a rail: its offset from `from` in mm, as `build_edit`'s `at.offset` takes it; a part that slides with no `from` recorded, a bearing on a shaft: from end A; a part on a plane or a face: its offset along the normal; else null), `from_ends` (a part whose `from` is set: `{a, b}`, where the axis of the part it is on meets its end A and its end B, in the design, `b` null when that has no length; else null), `ground` (true for a part on a plane or a face), `slides` (true for a part that slides on another by its joint, a carriage on its rail), `limits` (such a part on a part cut to length: `{min, max, default_min, default_max}` in mm from the target's end A to the part's frame, `min` and `max` the joint's, null when its joint has none; else null); and by what the part is: `along` ([Members along an edge](#members-along-an-edge), [Along sketch lines](#along-sketch-lines)), `parallel` ([Profiles in parallel](#profiles-in-parallel)), `kind`, `grade`, `set`, `spacing`, `cuts` and `board` ([Lists](#lists)), `seating` ([Wood fasteners](#wood-fasteners)), `frame`, `member`, `framing` and `frame_component` ([BUILD: timber frames](#build-timber-frames)), `frame_name` and `frame_kind` ([A frame along sketch lines](#a-frame-along-sketch-lines)), `end_cap`, `end_caps`, `cut_back` and `slotted` ([End caps](#end-caps)), `trims` ([Ends trimmed to a face](#ends-trimmed-to-a-face)), `grain` ([Panels in the cut list and wood grain](#panels-in-the-cut-list-and-wood-grain)), `edge_banding` ([A panel's grain in the view and edge banding](#a-panels-grain-in-the-view-and-edge-banding)), `section` (`{sketch, region}` for a profile whose section is a sketch's region, else null, [A sketch's region as a profile's section](#a-sketchs-region-as-a-profiles-section)) |
| `build_junctions` | `components` (optional: only the junctions of these) | `junctions`: `id` (`<a's component>:<a's at>\|<b's component>:<b's at>`, stable while the two parts and their meeting stay), `kind` (`L`, `T`, `cross`, `inline`), `a` and `b` (`component`, `occurrence`, `at` (`end_a`, `end_b`, the slot frame, or `side` on a closed side), `frame` (the part's own axes at its end A), `at_frame` (the `at` frame)), `angle` (between the axes), `systems` (`B8/30`), `space` (the free room in the inner corner: `{"x", "y", "z"}`: along a, along b to its farther end, across), `connectors` (components already there), `connection` (what connects them, or null) and `alike` ([Connections](#connections)), `wood` (two timber members, [Lists](#lists)); *How junctions are found* below |
| `build_end_meets` | `component` (optional: the ends it meets of this part only), `meets` (false: where the ends are only, none met; default true) | `ends`: each end of a profile cut to length: `component`, `occurrence`, `end` (`a`, `b`), `point` (where its axis ends), `out` (its axis out of the part), `leans` (`x`, `-x`, `y`, `-y`: where each tilt leans the cut's outward normal), `meets` (null, or the end it meets in a corner: `component`, `occurrence`, `end`, `angle` (each end's cut, half the corner), `lengthen` and `other_lengthen` (how far each end moves out for the outer corners to meet, negative in), `tilt` and `other_tilt` (the shared miter's, each leaning towards the other part), `away`, `across` (this end's other tilts: away from the other part, across the corner one way and the other), `problem` (why `shared_mitre` would be refused, in words, else null)), `why` (why it meets none, in words), `joint` (null, or the joint it is in: `kind` (`L` or `T`), `component` (the other profile), `end` (an L's other end, a T's null), `condition` (`mitre`, `butt`, `square`, `near_side`, `far_side`), `through` (a butt's profile that runs through, else null), `problem` (why the condition cannot be kept and changed, in words, else null), `warning` (stored member sections that are out of date, in words, else null); *Joint conditions*); `near` (the gap still taken, mm). *Ends that meet* |
| `build_cut_list` | `kerf` (optional, default 3 mm), `allowance`, `prices` and `welds` ([The cut list](#the-cut-list)) | `rows`, one per group of identical results (source, row, length, ends, machining and own features the same): `source`, `designation`, `supplier`, `part_number`, `config`, `length` (the part's length, its long point: the body's length on the long side of its angled ends), `ends` (`a`, `b`: `{angle, tilt}` or null), `machining` (`{at, diameter, depth, thread, connector}`: holes from connectors, and the part's own, `connector` null; a hole's `place` and `own`, [Connections](#connections)), `codes` (how the ends are ordered with their holes, [Connections](#connections)), `features` (how many own features the part has: holes, cuts), `quantity`, `mass` (each, kg; a section of a typed size: the value of its build block's `area_parameter`, the source's parameter of its area in the part's combination, times the density and the length), `components`, and for a section of a typed size, or a part of a source with text options ([Text options of a placed part](#text-options-of-a-placed-part)), `size` (its options' values but the length, `B 76.2, T 4.8`: its rows and stock apart from its source's other sizes). `stock`: per source and row (and typed size, whose `designation` is the source's name with its `size` in parentheses), cut from its longest stock length, `{"source", "designation", "stock_length", "pieces": [lengths in cutting order], "bars" (where each stock piece's cuts end in `pieces`), "needed", "offcut", "too_long"}`, longest pieces first into the first stock piece they fit (a kerf after each). `kerf`. `sheets` and `sheet_totals` (the panels), `plates` (end caps' plates), and with timber, profiled boards, `allowance`, `prices` or `welds` the fields of [The cut list](#the-cut-list). `other`: the parts list's rows of everything not in `rows`, `sheets` or `plates`. `left_out`: each profile or panel it cannot list, empty when it lists them all, `{component, reason}`, the reason in words ([The source of a Build part](#the-source-of-a-build-part)) |
| `build_host` | | the BUILD host (*Where parts go*): `component` (its uid), `name`, `path` (its first occurrence path from the root, uids joined by `/`, `""` for the root) and `active` (the active component); the app gives paths from it and points in its coordinates |

A connector fits a junction when its `junctions`, `systems` and `space`
match the junction. The list of fitting library parts comes from the
library side (`library_build_candidates` in [Library
commands](linked-designs.md#library-commands), given the junction), since the model knows
no library. `build_connect` refuses a connector whose `junctions` or
`systems` do not fit, or whose `envelope` is larger than the junction's
`space`.

### BUILD: profile assemblies > Classes

- `build_place`, `build_connect`, `build_panel` and `build_swap_fasteners`
  with `part.source` (a source already in the design) need no library and
  are class `model`, which the MCP server allows
  (`classes::command_class_with`, which looks at the fields).
  `build_place` with `part.section` (a sketch's region) is class `model`
  too, but not with a `spacing.fastener`, which is read from a library.
  `build_connect` with `joint` (no `part`) is class `model` too.

### BUILD: profile assemblies > A connector's fasteners in its holes

- `build_connect` (and `build_preview`, whose `fasteners` list
  `{frame, at}` per hole) puts the entry's nut, screw and washer in each
  of its hole frames that lies **over a slot**: on the face of a slot
  frame of any profile in the BUILD host (within 0.5 mm), facing it,
  within half the slot's opening (`build.slot.opening`, else the
  system's slot width) of its centre line and along the profile's body.
  Every slot of the side counts, not only the one the connector mates
  with, so holes across a 40 or 80 mm side and a plate's hole over the
  other profile get theirs. The nut is turned a quarter about the hole's
  z when the hole's x runs across that slot. A hole over no slot (over an
  end, a closed side, a mounting plate's holes for a device) stays
  empty, without a warning. An entry without hole frames, or whose
  design has none of them (with a warning), puts its hardware on the
  face frame.

- `build_upgrade`'s last step: a connector of the current rule whose
  fasteners sit on a face frame that its source lists hole frames for
  (one in the middle of the face) gets them in the holes as
  `build_connect` puts them; the old ones are removed, the connector
  stays where it is and its record's `adds` lists the new ones. Undo step
  `Put connectors' fasteners in their holes`; `upgraded` lists the
  connectors and their new fasteners. A second upgrade changes nothing.

### BUILD: profile assemblies > A connector's side and slot: Flip and Slot

`build_connect` takes two fields for it (a timber junction's and a
joint's ignore them):

- `flip` (bool, default false): the connector's legs swapped between the
  two profiles: its second mate on profile a's slot, its first on b. A
  connector without a second leg to the same kind of frame refuses it:
  "… does not flip: it has no second leg that goes where its first does".

- `slot`: on a side of profile a with two or more slots, which one: a
  number from 1 (by the slot frames' numbers, `slot_x+_10` after
  `slot_x+_9`, never by their names' order), or `"each"`: one connector
  on each slot of the side, in one command and one undo step (the answer's
  `component` the first, `members` all of them and `count`). A number the
  side does not have refuses: "there is no slot 3 on that side of …: slots
  on it: 2".

`build_edit` of a placed slot connector takes `flip` (bool) and `slot` (a
number, 1 up) on their own (other fields refuse: "a connector's Flip and
Slot are edited on their own: send the other fields in another
build_edit"): the connector is planned again at its junction with them, a
field left out keeping the record's, its joint moved to the new slot and
mate, its holes placed again where it has them, and the fasteners it
brought placed anew in its holes over slots where it then stands (as
`build_connect` places them). One undo step; the answer's `changed` names `flip` and `slot`.
`slot` on a part that is no connector refuses ("… is no connector: Slot is
a connector's"), on a connector not placed at a junction too.

`build_preview` of a connector (the `build_connect` fields with
`"query": "build_preview"`) answers, beside a connector's other fields:

- `flip`: as asked; `flipped`: whether it is placed with its legs swapped
  (the default's way and `flip` together); `flips`: whether it can flip;

- `slot` (the number it goes on, of the first with `each`), `slots` (how
  many slots that side has), `slot_frame` (that slot frame's name);

- `leans`: the direction across the slot (a unit vector in the design's
  coordinates) its body leans to as placed, the edge its side wall takes;
  null for a connector the same either way;

- `frames`: the frame of each connector placed (two with `each` on a side
  of two slots), whose bodies the preview shape shows.

```json
{"cmd": "build_connect", "junction": "J3", "part": {"library": "…", "component": "bracket20x40-i5"}, "slot": 2, "flip": true}
{"cmd": "build_edit", "component": "C12", "flip": false}
```

Code: `core/model-build/src/connect.rs` (`SlotChoice`, `plan_connects`,
`plan_connect_by`, `edit_connector`, `make_connector`),
`core/model-build/src/place.rs` (`EditInput::slot`),
`core/model/src/build/mod.rs` (`BuildRecord::connector_flip`,
`connector_slot`), `core/model-api/src/build.rs` (the preview's fields).
Test: `core/model-tests/build-frames/src/connector_side_slot_tests.rs`
(a bracket with a side wall at an L of coincident ends and at a butt in
both orders; Flip, Flip again and undo, and `build_parts`' `flip` with
each; Slot 1, Slot 2 and Each on a side of two slots; eleven slots by
number; an edited connector through a save, a reopen and `build_upgrade`;
a nut that stays on its connector's frame when it flips; a bracket's nuts
and screws in its holes over the slots, placed anew when Flip and Slot
move it, and back with an undo).

### BUILD: timber construction > Wood fasteners

`build_connect` at a junction of two members with a wood fastener as
`part` drives screws or nails through one member into the other:

```json
{"cmd": "build_connect", "junction": "C5:end_a|C3:face_xp",
 "part": {"library": "mitcad-parts", "url": "...", "rev": "...", "component": "wood-screw"},
 "count": 2}
```

- **Which way.** An end on a side (`T`, and an `L` whose end meets the
  other's side or end face): through the member whose side it is (`b`)
  into the end of `a`, along `a`'s axis, from `b`'s far face; at a cut
  end met by its cut face square to the cut face, the contact
  the cut face within `b` (a rafter nailed through the ridge board into
  its plumb cut end, horizontally). Two members
  crossing or lying on each other (`cross`): through the newer (`a`) into
  `b`, square to both axes, from `a`'s far side. Ends meeting on one axis
  (`inline`) are refused (`an inline joint takes a plate`).

- **Where.** `count` (default 2) fasteners in a row along the longer side
  of the contact (the end's section on the side face, or the members'
  overlap), centred across it, at `(i + 0.5) / count` of its length.

- **The size.** `part.config` names the row. Left out, for a source with
  rows: the diameter is the largest row's `wood.diameter` not over the
  thinner member's smaller section dimension / 7 (else the smallest
  diameter); the length the shortest of that diameter at least the
  thickness gone through + 8 × the diameter (else the longest).
  `build_junctions` gives the numbers for a picker (`wood` below).

- **Seating**. A wood screw or nail is driven until its head
  top lies on the unchanged entry face. `build.wood.seat` can name a mount
  frame or use `head_top` / `head_underside`. A named frame has z along the
  shaft. Without one, `head_top` is the least body coordinate along the
  source's axis-aligned shaft; oblique library parts must supply a frame.
  Pan, hex, washer, button and socket heads default to `head_underside`
  (the existing axis bearing frame); other wood screws and nails default
  to `head_top`. A non-wood bolt keeps its existing bearing placement.
  Nominal `wood.length` and row selection are unchanged: a head K mm
  behind the axis is driven K mm deeper, with tip and embedment increased
  by K. A countersunk source already starting at its axis needs no shift,
  and keeps its tip at L. No head holes are cut; intentional head/shank
  overlap with wood is not an error of the frame's fastening checks.
  Fasteners on a metal connector keep their hole's bearing placement.
  Swap Fastener recomputes seating from the new source and selected row
  while keeping the member's entry frame, component and joint.
  `build_parts.parts[].seating` gives the measured `head_top_distance`
  from the entry face (negative stands proud, positive is sunk) and
  `tip_distance`, in millimetres; both come from the placed body's bounds
  for an axis-aligned source (otherwise `seating` is null), whatever way
  the fastener is driven (a sloped roof's too). With them `members` and
  `of`: how many of its junction's members its shaft passes
  through (its points from the entry face to the tip, every half
  millimetre, in a member's material) and how many the junction has.

- **Warnings, not refusals** (in `warnings`, `d` the diameter):
  - the embedment (the length less the thickness gone through) under
    6 × `d`: `screw 1 embeds 22 mm in Beam1: at least 30 mm` (the
    members by their component names);
  - a fastener nearer than 3 × `d` to an edge of the contact:
    `screw 2 is 10 mm from an edge: at least 15 mm`;
  - nearer than 10 × `d` to an end of the member it goes through, along
    that member's axis: `screw 1 is 37 mm from the end of C3: at least
    50 mm`;
  - longer than both members together: `screw 1 goes through C5`.

- **What is made.** One component per fastener (role `fastener`, its
  source the wood fastener's), each with a `rigid` joint, flipped, between
  its `axis` frame and the member it is driven from, at its entry point
  (that member's `end_a` frame with a `frame_override`: the entry point,
  z out of the member towards the head). The first is the answer's
  `component`; its record's `adds` lists the others, and `build_remove` of
  it takes them all. Every one's record has `junction`. No holes are cut.

- `build_preview` with the same fields answers `fasteners` (`{frame, at}`
  per fastener, `at` the joint's frame in the design), `fastener_parts`,
  `size` (`{config, diameter, length}`) and `warnings`.

### BUILD: timber construction > Brackets, hangers and post bases

`build_connect` with a connector whose `placement` is `outer` fits it by
the members' sections and places it on their outer faces:

- `fit.kind` `hanger` and `angle` go on a junction with an end on a side
  (`T`, `L`); `post_base` on a member's free end, named instead of a
  junction: `"end": {"component": "C3", "end": "a"}`.

- `fit.section` `[a, b]`: the member that is carried (`a`; the post) has
  that section, either way round, within 1 mm; `fit.width` `[min, max]`:
  its smaller section dimension is within it. Otherwise refused (`the
  hanger fits 48 × 148, C5 is 48 × 123`). A slot connector at a junction
  of members, or an outer one at a junction of slot profiles, is refused.

- The connector's first mate's frame (`mount`; its `to`, `face` or `end`,
  is not read) is placed by a `rigid` joint, flipped, on `b`'s (the
  post's) `end_a` frame with a `frame_override` whose z points out of `b`
  towards the connector; so in the connector's design the `mount` frame's
  z points into the carrier or the post. Where the `mount` frame goes, its
  axes in the connector's design:
  - `hanger`: at the middle of `a`'s end on `b`'s face, z into `b`, x the
    direction of `a`'s section most up (the host's +Z; of a vertical `a`,
    its +X);
  - `angle`: on `b`'s face at the middle of the edge where `a`'s chosen
    side meets it, z into `b`, x that side's outward normal; `side`
    (`x+`, `x-`, `y+`, `y-` of `a`'s section; default the larger side,
    `y+` when W ≥ T, else `x+`) chooses it;
  - `post_base`: at the middle of the end, z into the member along its
    axis, x its +X.

- Its fasteners: one per hole frame of each `fasteners` entry, a `rigid`
  joint, flipped, between the fastener's `axis` frame and the hole frame;
  the warnings above (embedment into `on`, edges) apply to each.

- The answer and the record as a slot connector's (`adds`, `junction`).

### BUILD: timber construction > Joinery

`build_connect` with `joint` instead of `part` cuts the members:

```json
{"cmd": "build_connect", "junction": "C7:end_b|C6:side", "joint": {"kind": "half_lap"}}
```

`joint` is `{"kind", "depth", "on"}`:

## BUILD: choosing and swapping fasteners

**A frame's fastener.** `build_frame` (and a frame's `build_edit`) takes
`fastener` (a wood screw or nail, *Wood fasteners*) and `fastener_count`
(how many at each junction, default 2). With a row in `fastener.config`
every junction gets that size (a nail `3.1x90`); without one each
junction's are sized from its members, as `build_connect` sizes them. The
definition keeps both: a frame laid out again drives the same fastener,
size and count. The warnings are `build_connect`'s (the first ten). The
fasteners of all the junctions are placed together and the design is
computed once for them; a frame, or a spacing set, that is cancelled while
they are computed is not placed at all.

**A spacing set's fasteners.** `build_place` with `spacing` takes
`spacing.fastener` and `spacing.fastener_count` (as a frame's; none: no
fasteners, the default). Each member is then fastened to its hosts: at
every junction of a member with a part outside the set that has no
connector (a joist on the beams it stands on and reaches, a deck board on
each joist it crosses), `fastener_count` of them as `build_connect` drives
them, in the same undo step as the set. The answer adds `fasteners`, the
junctions fastened, and its `warnings` the fasteners'. The set keeps them
in its definition: `build_edit` with `spacing` (which may change
`fastener` and `fastener_count`) takes the set's fasteners away and
drives them anew with the members, in its one undo step, and answers
`fasteners` too; `build_remove` with `"set": true` removes them with the
set. A set's fasteners are the wood fasteners at junctions of exactly one
of its members with another part; one connected there by hand is taken
away with them when the set is laid out again.

- **The size.** `part.config` names the row. Left out, a wood fastener at
  a junction is sized from the junction's members as `build_connect`
  sizes it (once per junction); one without a junction (a hanger's
  screws) and a connector's fastener take the source's default row.

- **The warnings** of each wood fastener at its junction for the new
  size, as `build_connect` gives them (embedment, edges, the member's
  end, through), numbered by the fastener's place at its junction.

### A sketch's region as a profile's section > Connector fasteners kept clear

Which commands check, and what:

- the fasteners placed: `build_connect`, and `build_preview` of it;

### A sketch's region as a profile's section > A connector's fasteners off and on

`build_edit` of a placed connector with `fasteners`, on its own (other
fields refuse), one undo step `Edit <name>`; `changed` names `fasteners`:

- `true`: the fasteners its library lists are put into it, planned as
  `build_connect` plans them at its junction with the Flip and Slot of its
  record; those it has now are replaced. The connector stays as it is and
  where it is: its component, name, source, joint and holes (holes it needs
  are cut when it has none). `warnings` and `clashes` as `build_connect`
  gives them. When no fastener can be read, or the connector lists none, it
  refuses and nothing changes; a post base, which stands at no junction,
  refuses too.

## Connections

- **`build_connect`** takes `connection` instead of `part`. `junctions` lists
  more junctions to connect the same way in the one undo step; the answer's
  `members` and `count` are all of them. A junction that is connected already
  is refused unless `replace` is true: what connects it now goes first, with
  the holes only it needs. `disconnect: true` (without `part` or `connection`)
  only takes it away. `replace` and `junctions` work with a connector `part`
  too.

- **`build_preview`** of `build_place`'s fields adds `meets`: what a
  connection is chosen by, as a junction of `build_junctions` has it (`kind`,
  `systems`, `a` and `b` with `part`, the library component, and `bores`, the
  core bores' diameters), or null where the profile meets none. With
  `connection` it adds `connection`: `count`, `parts` (`{name, frame}`),
  `holes` (`{component, at, direction, diameter, depth, thread, place}` in the
  design's coordinates), `warnings`, `notices`, `other_end` and `problem` (why
  it is refused, in words, else null). A preview of `build_connect`'s fields
  has the same `connection`. It is made on a copy of the design, so it shows
  what the command makes; the parts' bodies are in `analysis_shape`.

```json
{"cmd": "build_place", "part": {"source": "S1"}, "length": "200 mm",
 "at": {"occurrence": "O1", "geometry": {"mount": "F1:mount(slot_x+_1)"}, "offset": 0},
 "connection": {"library": "mitcad-parts", "id": "direct-i5"}, "both_ends": true}
{"cmd": "build_connect", "junction": "C3:end_a|C1:slot_x+_1", "junctions": ["C3:end_b|C2:slot_x-_1"],
 "connection": {"library": "mitcad-parts", "id": "standard-i5"}, "replace": true}
{"cmd": "build_connect", "junction": "C3:end_a|C1:slot_x+_1", "disconnect": true}
```

**What is made.** One connection for each core bore of the end that lies on a
slot of the other profile. The screw is on the bore's axis and the connector's
body is held in the slot. The holes are Hole features of the two profiles and
follow their parts: one into an end or across the profile stands on that end's
mount frame; one through the other profile stands on the screw's axis. The
thread into an end can be a Thread feature instead ("A thread on the core
bore", below). The
leading component's record keeps the connection's definition and the holes. A
hole that two connections share stays until both are gone.

A design saved before with the failed Hole feature keeps it when it is only
recomputed. Its connection chosen again (`build_connect` with `replace`, or
`disconnect` and connect) makes the thread, and so does a `build_edit` of one
of its profiles; an end machining, when `machining` is set again.

## What a placing answers of the part

The answers of `build_place`, `build_connect` and `build_panel` have `part`,
the uid of the derived part, and `mounts`, the names of its mount frames, so
that the next command can name them. In one command array a reference inside
a text does it ([core.md](core.md), *References within a command
array*):

```json
[{"cmd": "build_place", "as": "a", "part": {"source": "S1"}, "at": {"point": [0, 0, 0]}, "length": 600},
 {"cmd": "build_place", "part": {"source": "S1"}, "length": 300,
  "at": {"occurrence": {"ref": "a.occurrence"}, "direction": [1, 0, 0],
         "geometry": {"mount": {"ref": "<a.part>:mount(end_b)"}}}}]
```
