{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "cam_operation_add",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/cam_operation_add.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/cam_operation_add.json)

CAM: setups, operations and machines

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/cam_operation_add.json)

## Native command JSON Schema

Adds an operation to a CAM setup. Result: operation (its id). Its reference: model\_reference \{"command": "cam\_operation\_add"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "cam_operation_add" ` | Yes |  |  |
| ` operation ` | ` object ` | Yes | The operation's fields: kind and tool needed; the optional values null to clear (model\_reference \{"section": "CAM: setups, operations and machines"\}) |  |
| ` setup ` | ` integer \| string ` | Yes | The setup: its id (a number) or its name |  |
| ` index ` | ` integer ` | No | Its place in the setup's order; last when left out | minimum: ` 0 ` |


### Structure: ` operation `

- ` auto_bottom_from_selection ` — ` boolean `: On a mill, resolve an empty Bottom for Contour and Drill from the selected geometry. Default true when adding these operations; edits preserve the saved choice unless given, and older operations preserve stock-bottom behavior until opted in.
- ` coolant ` — ` string `: The coolant; enum: ` ["off", "flood", "mist", "air"] `
- ` cutting ` — ` object `: \{spindle\_rpm, feed, plunge\_feed\}, values; the tool's where left out
- ` depths ` — ` object `: \{top, bottom, step\_down\}, values
- ` direction ` — ` string `: The cutting direction; enum: ` ["climb", "conventional"] `
- ` entry ` — ` object \| null `: \{"kind": "plunge"\}, \{"kind": "ramp", "angle"\} or \{"kind": "helix", "radius", "angle"\}; null clears it
- ` heights ` — ` object `: \{clearance, retract\}, values
- ` inputs ` — ` array<not specified> `: What it cuts: \{"kind": "stock"\}, \{"kind": "face", "body", "face"\}, \{"kind": "region", "sketch", "region"\}, \{"kind": "edges", "body", "edges"\}, \{"kind": "curves", "sketch", "curves"\} or \{"kind": "point", "at"\}, each but the stock with its occurrence
- ` kind ` — ` object `: \{"type": "facing"\}, \{"type": "contour", "side": "outside" \| "inside" \| "on"\}, \{"type": "pocket"\}, \{"type": "drill", "peck", "chip\_break", "canned\_cycle"\}, \{"type": "adaptive", "max\_engagement"\} (degrees, more than 0 and less than 180; 45 when left out) or \{"type": "rest", "from\_tool", "source"\} (source \{"kind": "bigger\_tool"\} by default, \{"kind": "previous\_operations"\} or \{"kind": "operation", "operation"\}: the stock as earlier operations of the setup cut it)
    - ` type ` — ` string ` (required in this object): enum: ` ["facing", "contour", "pocket", "drill", "adaptive", "rest"] `
- ` lead ` — ` object \| null `: Arcs into and out of a wall, \{radius\}; null clears it
- ` name ` — ` string `: Its name; default the kind's next (Pocket 2)
- ` spindle ` — ` string `: The spindle's direction; enum: ` ["cw", "ccw"] `
- ` stepover ` — ` number \| string `: The stepover of facing, pocket offset loops and the 3-axis operations; adaptive clearing and rest machining have none (null clears it): a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units ("0.25 in", "thickness + 1")
- ` stock_to_leave ` — ` number \| string `: The stock to leave (null clears it): a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units ("0.25 in", "thickness + 1")
- ` suppressed ` — ` boolean `: Suppressed
- ` tabs ` — ` object \| null `: Holding tabs of a contour, \{count, width, height\}; null clears them
- ` tool ` — ` integer `: The tool's number in the setup's machine's library; minimum: ` 1 `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "cam_operation_add",
    "operation": {
      "inputs": [
        {
          "kind": "region",
          "region": "r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}",
          "sketch": "F1"
        }
      ],
      "kind": {
        "type": "pocket"
      },
      "stepover": 2.5,
      "tool": 1
    },
    "setup": 1
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds an operation to a CAM setup. Result: operation (its id). Its reference: model_reference {\"command\": \"cam_operation_add\"}.",
  "examples": [
    {
      "cmd": "cam_operation_add",
      "operation": {
        "inputs": [
          {
            "kind": "region",
            "region": "r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}",
            "sketch": "F1"
          }
        ],
        "kind": {
          "type": "pocket"
        },
        "stepover": 2.5,
        "tool": 1
      },
      "setup": 1
    }
  ],
  "properties": {
    "cmd": {
      "const": "cam_operation_add"
    },
    "index": {
      "description": "Its place in the setup's order; last when left out",
      "minimum": 0,
      "type": "integer"
    },
    "operation": {
      "additionalProperties": false,
      "description": "The operation's fields: kind and tool needed; the optional values null to clear (model_reference {\"section\": \"CAM: setups, operations and machines\"})",
      "properties": {
        "auto_bottom_from_selection": {
          "description": "On a mill, resolve an empty Bottom for Contour and Drill from the selected geometry. Default true when adding these operations; edits preserve the saved choice unless given, and older operations preserve stock-bottom behavior until opted in.",
          "type": "boolean"
        },
        "coolant": {
          "description": "The coolant",
          "enum": [
            "off",
            "flood",
            "mist",
            "air"
          ],
          "type": "string"
        },
        "cutting": {
          "description": "{spindle_rpm, feed, plunge_feed}, values; the tool's where left out",
          "type": "object"
        },
        "depths": {
          "description": "{top, bottom, step_down}, values",
          "type": "object"
        },
        "direction": {
          "description": "The cutting direction",
          "enum": [
            "climb",
            "conventional"
          ],
          "type": "string"
        },
        "entry": {
          "description": "{\"kind\": \"plunge\"}, {\"kind\": \"ramp\", \"angle\"} or {\"kind\": \"helix\", \"radius\", \"angle\"}; null clears it",
          "type": [
            "object",
            "null"
          ]
        },
        "heights": {
          "description": "{clearance, retract}, values",
          "type": "object"
        },
        "inputs": {
          "description": "What it cuts: {\"kind\": \"stock\"}, {\"kind\": \"face\", \"body\", \"face\"}, {\"kind\": \"region\", \"sketch\", \"region\"}, {\"kind\": \"edges\", \"body\", \"edges\"}, {\"kind\": \"curves\", \"sketch\", \"curves\"} or {\"kind\": \"point\", \"at\"}, each but the stock with its occurrence",
          "type": "array"
        },
        "kind": {
          "description": "{\"type\": \"facing\"}, {\"type\": \"contour\", \"side\": \"outside\" | \"inside\" | \"on\"}, {\"type\": \"pocket\"}, {\"type\": \"drill\", \"peck\", \"chip_break\", \"canned_cycle\"}, {\"type\": \"adaptive\", \"max_engagement\"} (degrees, more than 0 and less than 180; 45 when left out) or {\"type\": \"rest\", \"from_tool\", \"source\"} (source {\"kind\": \"bigger_tool\"} by default, {\"kind\": \"previous_operations\"} or {\"kind\": \"operation\", \"operation\"}: the stock as earlier operations of the setup cut it)",
          "properties": {
            "type": {
              "enum": [
                "facing",
                "contour",
                "pocket",
                "drill",
                "adaptive",
                "rest"
              ],
              "type": "string"
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        },
        "lead": {
          "description": "Arcs into and out of a wall, {radius}; null clears it",
          "type": [
            "object",
            "null"
          ]
        },
        "name": {
          "description": "Its name; default the kind's next (Pocket 2)",
          "type": "string"
        },
        "spindle": {
          "description": "The spindle's direction",
          "enum": [
            "cw",
            "ccw"
          ],
          "type": "string"
        },
        "stepover": {
          "description": "The stepover of facing, pocket offset loops and the 3-axis operations; adaptive clearing and rest machining have none (null clears it): a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units (\"0.25 in\", \"thickness + 1\")",
          "type": [
            "number",
            "string"
          ]
        },
        "stock_to_leave": {
          "description": "The stock to leave (null clears it): a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units (\"0.25 in\", \"thickness + 1\")",
          "type": [
            "number",
            "string"
          ]
        },
        "suppressed": {
          "description": "Suppressed",
          "type": "boolean"
        },
        "tabs": {
          "description": "Holding tabs of a contour, {count, width, height}; null clears them",
          "type": [
            "object",
            "null"
          ]
        },
        "tool": {
          "description": "The tool's number in the setup's machine's library",
          "minimum": 1,
          "type": "integer"
        }
      },
      "type": "object"
    },
    "setup": {
      "description": "The setup: its id (a number) or its name",
      "type": [
        "integer",
        "string"
      ]
    }
  },
  "required": [
    "cmd",
    "setup",
    "operation"
  ],
  "title": "cam_operation_add",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

CAM: setups, operations and machines

| Command | Fields | Result |
|---|---|---|
| `cam_operation_add` | `setup`, `operation` (`kind` and `tool` needed; the fields above), `index` (last when left out) | `{"operation": id}`; named `Pocket 2` and the like unless `name`; undo `Add CAM Operation`. Refused: a tool the setup's machine lacks, an input whose body or sketch is not at the marker, tabs on another than a contour, a ramp or helix on facing or drilling |

## CAM: live tools on the sub-spindle

- **Operations** (`cam_operation_add`, `cam_operation_edit`): a live
  operation (`facing`, `contour`, `pocket`, `adaptive`, `drill`; `live`
  `face`, `diameter` or `plane`) takes `sub_spindle: true` after the
  setup's hand-over, as a turning operation does: it is computed the same
  way in the sub-spindle's work coordinates (the setup's turned round
  about its work X at the part's back: X as on the main spindle, Y and Z
  turned round, the zero on the axis at the part's back); its inputs are
  read there, its C is the angle there from its X towards its Y. The
  sub-spindle's operations, turning and live, come after the main
  spindle's. A milling operation that is not a live one is refused there:
  "On the sub-spindle an operation turns the part's back or cuts it with
  a live tool."

## Turn Threading from the thread table and the picked face

```json
{"cmd": "cam_operation_add", "setup": 1, "operation": {"tool": 1,
  "kind": {"type": "turn_thread", "pitch": 1.8143, "diameter": 36.657,
           "z_start": -2, "z_end": -62.467,
           "thread": {"standard": "npt", "designation": "1/2-14 NPT"}}}}
```

- **Insert Tip Radius** (mitcad#3641): `turn_thread`'s `tip_radius`
  (optional, a length or an expression, 0 or more; 0 a sharp tip) is the
  insert's tip radius for this operation in place of the tool's
  `shape.tip_radius`, which the tool library keeps; written only when set.
  Below 0 it is refused, at `cam_operation_add` and `_edit` and again at
  Generate should a parameter take it there, even with the depth given:
  "The Insert Tip Radius must be zero or more."

- **Old jobs keep their programs** (mitcad#3641): `turn_thread`'s
  `tip_corrected` (optional) says whether the depth left out without
  `thread` is corrected for a partial-profile insert's tip. A new
  operation (`cam_operation_add`, a kind changed into Threading) takes
  `true` when it is left out; `cam_operation_edit` keeps what the
  operation had when it is left out; a `tip_radius` given sets it `true`,
  and it stays when the radius is cleared. An operation saved before has
  none and reads as `false`: without `thread`, with the depth left out
  and a partial-profile tool, it is cut from the pitch alone as before, on
  reopening, regenerating and editing its other values, until it is given
  an Insert Tip Radius (or `tip_corrected: true`). `false` given keeps the
  old depth on a new operation too.

## CAM: Rest Machining from earlier operations

Rest machining (`{"type": "rest"}`) can work from what earlier operations
actually cut instead of what a bigger tool could reach (mitcad#2821,
GitHub mitcad/Mitcad#883; docs/cam.md, "Rest clean-up"). The kind's
`source`:

```json
{"cmd": "cam_operation_add", "setup": 1, "operation": {"kind": {"type": "rest",
  "source": {"kind": "operation", "operation": 2}}, "tool": 3,
  "inputs": [{"kind": "region", "sketch": "F3", "region": "r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}"}],
  "depths": {"bottom": -3}}}
```

## CAM: the Auto Bottom of an operation before it is kept

| Query | Fields | Result |
|---|---|---|
| `cam_auto_bottom` | `setup` (id or name), `operation` (its fields as `cam_operation_add` takes them, `kind` needed; with `edited`, the changes as `cam_operation_edit` takes them), `edited` (the id of the saved operation the fields change; a new operation when left out) | `{resolved_bottom, bottom_source}` (work Z in mm; `explicit`, `picked_floor`, `blind_hole`, `stock_cutout` or `legacy_stock_bottom`, the last with the saved operation's `warnings`); `{error}` when the picks do not establish a depth (the same words as Generate's); `{}` for other operations and on a lathe. Refused: an unknown setup or operation, a new operation without `kind` |

## CAM: the values of a milling operation's empty fields

| Query | Fields | Result |
|---|---|---|
| `cam_operation_auto` | `setup` (id or name), `operation` (the id of the operation edited; a new one when left out), `changes` (the fields of `cam_operation_add`'s `operation`, a new one's with `kind` and `tool`; of `cam_operation_edit` for an edited one) | `values`: `{field: entry}` for the fields that can be worked out now |

## CAM: Adaptive Clearing's maximum engagement, no stepover

- **`{"type": "adaptive", "max_engagement"}`:** the largest arc of the
  tool's circumference in the material, in degrees (a value or an
  expression, as the other CAM angles), more than 0 and less than 180.
  Left out (and not written then, so older designs read and write as
  before) it is the engine's 45. `cam_generate` passes it to the
  engine's adaptive pocket (`adaptive.max_engagement`); it is one of the
  operation's values, so a parameter's rename rewrites it and its value
  counts in the toolpath's fingerprint. `cam_operation_add` and
  `cam_operation_edit` refuse a value outside the range with "The
  maximum engagement must be more than 0 and less than 180 degrees."
  (an expression whose parameter later takes it out of the range fails
  its generation with the same words). A design file is read without
  this check, so a value out of range never keeps its CAM from opening.

- **`{"type": "adaptive", "optimal_load"}`:** Optimal Load, the
  engagement set as a width of cut (mm, a value or an expression, as
  the other CAM lengths): the width of a straight cut with that arc, so
  `cam_generate` passes the engine `acos(1 - 2 optimal_load / D)`
  degrees for the operation's tool of diameter `D` (1.2 mm, 10 % of a
  12 mm tool, is about 37 degrees). Left out it is not written.
  `cam_operation_add` and `cam_operation_edit` refuse one not more than
  0 or not less than the tool's diameter with "The Optimal Load must be
  more than 0 and less than the tool's diameter." (generation too, when
  the tool or a parameter later takes it out of range), and one given
  with `max_engagement` with "Set the Optimal Load or the Maximum
  Engagement, not both."

## CAM: ramp down the contour

A Contour's `contour_ramp` `{angle, max_stepdown, feed}` (values as the
other CAM values: `angle` an angle, `max_stepdown` and `feed` lengths,
`feed` per minute) cuts each outline in one long ramp in place of the
passes at set depths and of the `entry` (which is kept as it is and not
used): down to the top at the plunge feed through the air, the lead in
there, then along the outline going down all the way, in laps of the
same depth each, as few as `angle` and `max_stepdown` (the most a lap;
the step down when left out) let, the last ending exactly at the
bottom; then once along the whole outline at the bottom in the cut's own
direction, and the lead out. A closed outline is gone round and round
(arcs become helices, G2/G3 with Z); an open one back and forth an even
number of laps, so that the level lap at the bottom starts where the cut
started (the laps going back cut the other way round; the level lap runs
the cut's direction). Beside an open outline (Outside or Inside,
[mitcad#3016](#a-contour-beside-an-open-outline-mitcad3016); mitcad#3045)
the laps run along the outline itself: the tangential extension before it
is run level at the top after the lead in, the laps go back and forth
between the outline's ends, and the level lap at the bottom runs from the
outline's start on past its far end by the extension, then the lead out;
the leads and the extension at the cutting feed, checked against the
operation's outlines and, cut outside, the part's bodies as without the
ramp (the lead in at the top, the lead out at the bottom). Z never rises while it cuts; the only move
straight down is the one to the top. The laps going down run at `feed`
(the cutting feed, as given or the tool's, when left out); the level lap
and the leads at the cutting feed. `cam_operation_edit` with
`contour_ramp: null` clears it. Refused: on another operation (by
`cam_operation_add` and `cam_operation_edit`: "Only a Contour ramps down
its outlines."); by Generate, with holding tabs ("Holding tabs need
passes at set depths: cut without the ramp down the contour."), an
`angle` not more than 0 or not less than 90 degrees ("The ramping angle
must be more than 0 and less than 90 degrees."), a `max_stepdown` or a
`feed` of zero or less, a `max_stepdown` longer than the tool's flutes,
and an outline so short that the angle would need more than 10 000 laps
("An outline is too short to ramp down at the ramping angle: make the
angle steeper or cut without the ramp down the contour.").

## A Contour's outlines each on its own side

- **`flipped_outlines`** (`cam_operation_add`, `cam_operation_edit`;
  `cam_operations` lists it): the numbers of the flipped outlines,
  ascending, each once (given unsorted or twice, they are sorted and kept
  once); empty or left out: none, and the operation cuts as it did before
  this field existed (its toolpath, fingerprint and posted program
  unchanged). Refused: on another operation than a Contour or a 2D
  Chamfer ("Only a Contour's or a 2D Chamfer's outlines are flipped to
  their other side."), 0 ("Flipped outlines are numbered from 1."), in a
  lathe's live tool Contour ("Outlines are flipped to their other side
  only in a Contour or a 2D Chamfer on a mill."), and a number past the outlines ("A flipped outline is not one
  of the contour's outlines: take it out of Flipped Outlines.") when the
  operation is added, edited or moved and its outlines can be read, and
  by Generate (the outlines follow the design). With `side` `on` the
  flips are kept and not used: every outline is cut on its line.

| Query | Fields | Result |
|---|---|---|
| `cam_contour_outlines` | `setup` (id or name), `operation` (the id of the operation edited; a new one when left out), `changes` (the fields of `cam_operation_add`'s `operation`, a new one's with `kind`; of `cam_operation_edit` for an edited one), `flipped_for` (optional: the `inputs` the flipped outlines of `changes` are numbered for, when the picks changed since) | `outlines`: `[{number, closed, flipped, side, at, toward}]` in their order, `side` the one each is cut on, a closed one's `at` the point halfway along it and `toward` the unit direction from there to that side (an open one's too when its part side can be told, mitcad#3016), in model coordinates (the Contour panel's arrows); `flipped_outlines`: the operation's flips after the changes, carried by outline from `flipped_for`'s inputs (or, for an edit's changed `inputs` without `flipped_outlines`, from the saved operation's) onto the new ones; `outlines` empty on the line, for another operation and on a lathe; `error` in words when the outlines cannot be read, a flip cannot be carried or a flipped number is past the outlines. The design is unchanged |

## Pocket finishing, finishing stepdowns, floor stock and Stock Contours (GitHub #1109)

`cam_operation_add` and `cam_operation_edit` (`changes`) take these
operation fields; each is left out of the file when unset, so an older
design saves, generates and posts as before:

- **Finishing passes on a Pocket:** `finishing_passes` `{count,
  stepover}` (Multiple Finishing Passes: `count`, 1 to 100, loops round
  the walls after the roughing, `stepover` apart, the last at the wall;
  the roughing stops `count × stepover` short of it), `finish_feedrate`
  (the wall loop's feed), `repeat_finishing_pass` (the wall loop twice
  round) and `finishing_overlap` (on past its start), as a Contour's.
  Refused on the other operations (`Finishing passes, the finish
  feedrate, the repeated finishing pass and the finishing overlap are for
  contours and pockets.`).

- **Depths:** `finishing_stepdowns` `{count, stepdown}` (Finishing
  Stepdowns, 0 to 100, and Finishing Stepdown, more than zero) on a
  Contour or a Pocket: the last `count` depths `stepdown` apart, those
  above them even at the step down; refused when they go deeper than the
  cut. A Contour's `finish_only_at_final_depth` (two or more finishing
  passes; the wall pass once, at the bottom) and `order_by_depth` (every
  pass at one depth before the next). A Pocket's `order_by_step` (the
  roughing at every depth, then each finishing pass down through them)
  and `order_by_depth` (several picked pockets cut level by level, every
  pocket at a depth before any goes deeper). With the ramp down the
  contour the Contour's three are refused. Refused off their operations
  (`Finish Only at Final Depth is for contours.`, `Order by Step is for
  pockets.`, `Finishing stepdowns and Order by Depth are for contours and
  pockets.`).

- **`axial_stock_to_leave`** (Axial (floor) Stock to Leave) on Contour,
  Pocket, Adaptive Clearing and Rest Machining: the bottom is cut that
  much higher; zero or more, refused when it reaches the top. The
  existing `stock_to_leave` is the walls' (the panel's Radial (wall)
  Stock to Leave); its name is unchanged.

- **`stock_contours`** (true; a Pocket's) and **`extension_method`**
  (`tangent`, the default when left out, `closest_boundary`,
  `parallel`): each picked area is read against the setup's part and
  cleared from outside the stock in (see the `cam_operation_add` fields
  above and `docs/cam.md`, "Stock Contours"). Every way down is a plunge
  in the air outside the stock; the tool never comes down onto uncut
  stock. A part of the area that cannot be reached at its depth from
  outside the stock through what is already cut there is refused:
  `Stock Contours cannot reach part of the area from outside the stock:
  the tool would have to come down onto uncut material there. Widen the
  narrow way in to that part, or clear it with a Pocket of its own.`,
  with the place shown. The part standing above the bottom inside an
  open area and an open side's extension that cannot be made are refused
  in words with their place shown too (the coordinates only in the
  detail for agents). `stock_contours`, `extension_method` or
  `stock_offset` off a Pocket or an Adaptive Clearing is refused
  (`Stock Contours is for pockets and Adaptive Clearing.`; Adaptive
  Clearing's own: the next section).

## Adaptive Clearing's settings (GitHub #1110)

An Adaptive Clearing operation (`{"type": "adaptive"}`) takes these
fields in `cam_operation_add` and `cam_operation_edit`; each is left out
of the file when unset, so an older design saves and generates as
before:

- In its kind: `optimal_load` (Optimal Load, a length: the engagement as
  the width of a straight cut, the arc `acos(1 - 2 load / D)` for a tool
  of diameter `D`; more than 0 and less than `D`, refused with
  `max_engagement`: `Set the Optimal Load or the Maximum Engagement, not
  both.`), `transition_type` (Transition Type, `smooth` or
  `straight_line`, the latter when left out), `min_cutting_radius`
  (Minimum Cutting Radius, a length, 0 or more: no inside corner tighter
  for the tool's center, the corner left for Rest Machining; refused in
  words when no corner of it fits the pocket), `no_engagement_feed`
  (No-Engagement Feedrate, a feed, more than 0) and `lift_height` (Lift
  Height, a length, 0 or more). The last two apply only to the ways from
  one cut to the next where the tool stays down and that the simulation
  shows cut nothing: the tool lifts by the Lift Height, goes over at the
  No-Engagement Feedrate (the cutting feed when unset) and comes down at
  the plunge feed; every other way keeps the cutting feed at the floor.

- On the operation, as on a Pocket (the section above): `stock_contours`,
  `extension_method` and `stock_offset` (Stock Offset, a length, zero or
  more: how much farther outside the stock the tool comes down and the
  outermost cuts start; the Pocket's too), and inputs of edges or sketch
  curves (`{"kind": "edges"}`, `{"kind": "curves"}`): a closed chain is
  an area, an open one an open pocket, open between its ends, refused
  without Stock Contours (`An open chain of edges or sketch curves is an
  open pocket, cleared from outside the stock: tick Stock Contours.`).
  With Stock Contours every depth starts in the air outside the stock;
  where the tool goes up between fronts it comes down on ground already
  cut at that depth (beside a thin sliver, not onto it), and a way down
  onto uncut stock is refused: `Stock Contours: the tool would come down
  onto uncut stock in this area. Clear it with a Pocket instead.`, the
  place shown (the coordinates only in the detail for agents).

## Router Edge milling

A milling operation that runs a Router Edge's cut with the same router
bit, its centre along the bit's centre line, so that nothing is chosen
twice (docs/cam.md, *Router Edge milling*). The operation kind
`router_edge` names the Router Edge feature; it has no inputs, no Top or
Bottom, no stepover and no stock to leave:

```json
{"cmd": "cam_operation_add", "setup": 1, "operation": {"kind": {"type": "router_edge", "feature": "F2"}}}
{"cmd": "cam_operation_add", "setup": 1, "operation": {"kind": {"type": "router_edge", "feature": "F4"},
 "tool": 3, "depths": {"step_down": 2}, "heights": {"clearance": 10, "retract": 2}}}
```

| Field | |
| --- | --- |
| `kind.feature` | the Router Edge (`router_edge` feature) whose cut is milled |
| `kind.occurrence` | the occurrence its body was picked in, as an input's (left out: the root's, or a component placed once) |
| `tool` | a router bit of the setup's machine with the Router Edge's profile, bearing and the sizes that profile has (within 0.001 mm and 0.001°; the cutting length may differ); left out on `cam_operation_add`, the machine's first such bit whose cutting length reaches the cut's depth (else the first such bit) |
| `depths.step_down` | the deepest pass (left out: the tool's flute length, the bit's cutting length: one pass) |
| `heights`, `cutting`, `spindle`, `coolant`, `suppressed`, `name` | as for every milling operation |

**Refused** in words: on `cam_operation_add` and `cam_operation_edit`, a
feature that is not a Router Edge ("Router Edge milling runs a Router
Edge: choose one of the design's Router Edges."), inputs ("Router Edge
milling takes its edges and paths from its Router Edge: it has no picks
of its own."), Top or Bottom ("… leave Top and Bottom empty."), a stepover
or stock to leave, a ramp or helix entry; a new operation without a tool
on a setup whose machine has no bit like the Router Edge's ("The setup's
machine has no router bit like the one the Router Edge cuts with: add it
to the machine's tool library."). On Generate: a Router Edge that is
gone, not built (after the timeline marker, suppressed) or failed, a tool
that is not a router bit or not the Router Edge's bit ("The operation's
tool is not the router bit its Router Edge cuts with: choose a router bit
of the same profile and sizes."), a face that does not face up the
setup's Z, a cut deeper than the bit's cutting length. A Router Edge is
not kept in the result store (its centre lines are made again when the
design is built).

## Adaptive Clearing's Both Ways and the Ramp settings (GitHub #1254)

Fields of `cam_operation_add` and `cam_operation_edit` (mitcad#3659);
each is left out of the file when unset, so an older design saves and
posts as before.

## CAM: 3-axis operations

mitcad#1013, phase 3 (`core/cam/src/ops/surface.rs`, `raster.rs`,
`waterline.rs`, `roughing.rs`; `document/cam.rs`; the design in
[docs/cam.md](../../../docs/cam.md), "3-axis machining"): three operation
kinds of a setup that machine the bodies' surfaces from their triangle
meshes (each body meshed within 0.005 mm, `CAM_SURFACE_DEVIATION`, in the
setup's work coordinates), added and edited with `cam_operation_add` and
`cam_operation_edit` like the others.
