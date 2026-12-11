{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "cam_operation_edit",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/cam_operation_edit.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/cam_operation_edit.json)

CAM: setups, operations and machines

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/cam_operation_edit.json)

## Native command JSON Schema

Changes a CAM operation's fields. Its reference: model\_reference \{"command": "cam\_operation\_edit"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changes ` | ` object ` | Yes | The fields to set; the optional values null to clear (model\_reference \{"section": "CAM: setups, operations and machines"\}) |  |
| ` cmd ` | ` "cam_operation_edit" ` | Yes |  |  |
| ` operation ` | ` integer ` | Yes | The operation's id | minimum: ` 0 ` |


### Structure: ` changes `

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
    "changes": {
      "tabs": null,
      "tool": 2
    },
    "cmd": "cam_operation_edit",
    "operation": 4
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes a CAM operation's fields. Its reference: model_reference {\"command\": \"cam_operation_edit\"}.",
  "examples": [
    {
      "changes": {
        "tabs": null,
        "tool": 2
      },
      "cmd": "cam_operation_edit",
      "operation": 4
    }
  ],
  "properties": {
    "changes": {
      "additionalProperties": false,
      "description": "The fields to set; the optional values null to clear (model_reference {\"section\": \"CAM: setups, operations and machines\"})",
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
    "cmd": {
      "const": "cam_operation_edit"
    },
    "operation": {
      "description": "The operation's id",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "operation",
    "changes"
  ],
  "title": "cam_operation_edit",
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
| `cam_operation_edit` | `operation`, `changes` (its fields; the optional values null to clear) | `{}`; undo `Edit CAM Operation`. `{"visible"}` alone is the operation's eye (S4b; default true, the file writes it only when false): its toolpath drawn in the view, one undo step named as a body's eye (`Hide Adaptive 1`, `Show Adaptive 1`), nothing checked and no toolpath out of date; a hidden operation still posts and simulates; `cam_setups` reports it when false |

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

## CAM: machine libraries edited in place and tool tables

| Query | Fields | Result |
|---|---|---|
| `cam_library_machine` | `library`, `id`, `project` | `{library, id, version, path, machine: {id, machine, tools}}`: a library's machine whole |
| `cam_tool_uses` | `machine` (the design's machine) | `{machine, uses: [{setup, setup_name, operation, name, tool, role (tool, rest_from), has_tool}], missing}`: the operations of the setups on it with the tool numbers they use; `missing` the numbers they use that no tool of the machine has (none for a machine the design does not keep) |
| `cam_tool_libraries` | `project` | `{libraries: [{library, id, name, version, path, tools: [{id, version, tool}]}], problems}`: the standard libraries of the user's folder and the project's |
| `cam_crib_changes` | `library`, `machine`, `project` | `{machine, version, tools: [{number, name, status (crib_only, up_to_date, library_changed, library_tool_gone), source, library_version, changes: [{field, now, then, own}]}]}` |
| `cam_crib_groups` | `library`, `project` | `{groups: [{tool, members: [{machine, machine_name, number, name, own}]}]}`: the library's cribs' tools not from a standard library (lathe tools left out) grouped by the same tool (kind and its values, diameter, shank, flute length, flutes and neck to a thousandth) of the same name (case and spaces aside), never two tools of one machine in a group; `tool` the library tool the group would make, `own` the fields a member would keep as its own |
| `cam_design_tool_changes` | `machine` (the design's), `project` | `{machine, crib: {library, id, version} or null, tools: [{number, name, status (same, crib_changed, not_in_crib), changes, used_by: [{operation, name, setup}]}]}` |
| `cam_cutting_calculate` | a tool's row: `tool` (as `cam_tool_put` takes it), `material`, `machine` (a design machine's id, or `{min_rpm, max_rpm, max_feed, power_kw, rigidity}`); an operation's values: `setup`, `operation` (a new one when left out), `changes` (as `cam_operation_auto` takes them), `material` (the setup's `stock_material` when left out) | `{spindle_rpm, feed, plunge_feed, stepdown, stepover, vc, chip_load, power_kw, notes, material, cut}` and for a tool `row: {material, spindle_rpm, feed, plunge_feed}` (worked out for a full-width cut, so safe in every operation using the tool: the table's chip load, never raised for a light stepover), for an operation `changes` (`cutting`, and where it has them `stepover` and the whole `depths` with `step_down`, as `cam_operation_edit` takes them). Nothing is changed. Refused in words: a tool kind or operation it does not work out (slot, dovetail and lollipop mills, thread mills, counterbores, boring heads, probes, lathe tools and turning), no material, no machine |
| `cam_timeline` | `setup`; `operations` (ids; the whole setup when left out, as `cam_post`) | `{setup, work_offset ("G54"…), machine_origin ([x, y, z] or null: machine = work + it), rapid_feed, total (s), tool_changes, operator_stops, operations: [{id, name, tool: {number, name}, spindle_rpm, start, link, duration, moves: [[start, duration, kind, feed, x, y, z]]}], events: [{kind: retract (z) / tool_change (tool, name, previous, change: manual/controller/program) / spin_up (rpm) / park, start, duration}], tools: [{number, name, duration, operations}]}`, with `earlier_left_out` for a selection. Seconds to the µs; kinds `rapid`, `line`, `plunge`, `arc`; work coordinates. An operation's `duration` (its moves after the first) is `cam_generate`'s, its `link` the first rapid from where the tool was (after a tool change: from above its first point at the safe height); no acceleration, tool changes 0 s (docs/cam.md "Simulation timeline"). A lathe setup (two axes; live tools and the sub-spindle refused in words): `turning: true`, `machine_origin` null, moves at `[x radius, 0, z]` with kinds `rapid`, `line`, `arc`, `thread` and two more columns `rpm`, `per_rev` (null for a rapid), feeds per revolution timed at the spindle's speed of the move, events `reposition` (`to`, the tool change position) before each tool change and at the end, the turret's change `controller`. Refused without a machine or while an operation fails |
| `cam_playback` | `setup`; `at` (`{done, fraction}`: moves of the program cut and the share of the next; the end when left out); `session` (the one the caller has); `operations` (ids: some of the setup's, as `cam_post`; a session of their own) and `start` (`earlier`, the default: from the stock the operations left out before the last one chosen leave, as Post takes them as cut; `raw`: from the raw stock), the first answer's `selection` `{operations, start, earlier, earlier_cut}`; `resolution`, `max_nodes`, `tolerance` as `cam_simulate` | A new session (`session` left out, not the model's, or the design changed): `{session, full: true, setup, work, grid, moves, operations: [{id, name, first, moves}], initial, heights, part, remaining, rapid_cuts (with `index`, the move's in the program), removed, keyframes: {count, interval, bytes}, at, tip}`; within it `{session, full: false, runs, at, tip}`, `runs` the nodes changed since its last answer (`0, -n` for unchanged). The stock is what a straight run to the place cuts, bit for bit; the session is built once (keyframes every 32 moves within 256 MB), reports progress and stops on cancel (docs/cam.md "Simulation playback"). A lathe setup (two axes, as `cam_timeline`): `turning: true`, `section` (the nodes' Z), `initial` and `heights` as `{inner, outer}` radii runs, `runs` the same way, `left`, `left_at`, `gouges`, `rapid_cuts` (`{message, operation, at}`), `zones` and `turret` per operation as `cam_simulate`; the end is `cam_simulate`'s turned stock to the bit |
| `cam_tools_place` | `machine` (whole, as it is now), `tools` (as the machines keep them), `reserved` (numbers not to give) | `{machine, placed: [{from, to, name}], left_out: [{number, name, reason}]}`: the tools added as they would be: a tool keeps its number when it is free and within the machine's slots (a lathe's turret stations, else 1 to 999) and not `reserved`, else takes the next free one above it; a lathe tool is left out on a milling machine ("it is a lathe tool and this machine takes milling tools only"), a milling tool on a lathe without live tools; a live tool's `mount` is dropped on a milling machine. Nothing is kept |
| `cam_tools_read` | `path` (a tools file, a machine file, a tool library's JSON or `.tools` file; at most 64 MB) | `{kind (tools, machine, library), machine, tools, skipped: [{number, name, reason}]}`: a tools file's tools (`{"format": "mitcad-cam-tools", "version": 1, …, "tools"}`), a machine file's machine (as a library keeps it, under the `id` it names, else the file's name) with its tools, or a tool library's milling tools in millimetres numbered as the records number them (0: none): flat, face and slot mills as flat end mills, ball and lollipop mills, bull nose and radius mills (`RE`), chamfer and engraving mills (twice `TA`, the `tip-diameter`), drills, spot and center drills (`SIG`); the sizes `DC`, `SFDM`, `LCF`, `LB` (else `OAL`), `NOF`, the holder's description and the first preset's `n`, `v_f`, `v_f_plunge`, converted from inches. Skipped with the reason: holders, probes, lathe tools, tapered mills, a record without a cutting diameter. Refused: "The file cannot be read.", "The file is neither a tools file, a machine file nor a tool library." |
| `cam_tools_export` | `machine` (whole), `numbers` (the tools in this order; all when left out), `format` (`csv`, `tsv`, `tools`, `machine`), `version` (a machine file's) | `{text}`: a CSV table (CR LF lines, fields with a comma, a quote or a line break quoted) or a tab-separated one, their headings with the units (`Diameter (mm)`, `Point Angle (deg)`, `Spindle Speed (rpm)`, `Feed (mm/min)`; a lathe's `Station`, `Kind`, `Holder Size (mm)` and its insert columns after), the values as the machine keeps them; a tools file; or the machine file with its `id` |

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

- **Edits keep each flip on its outline.** A `cam_operation_edit` that
  changes `inputs` without giving `flipped_outlines` carries the saved
  flips by outline, not by number: each flipped outline is looked up among
  the new inputs' outlines (the same closed or open outline at the same
  height within the outlines' tolerance, 0.005 mm, whichever point it
  starts at and whichever way it runs) and keeps its flip under its
  number there; one no longer among them loses its flip. A reorder, an
  added or a removed pick never flips another outline. When the saved or
  the new inputs' outlines cannot be read, the edit is refused ("… The
  flipped outlines cannot be carried over to the new selection: give
  Flipped Outlines with the change."). An edit that gives
  `flipped_outlines` numbers them for its own inputs; one that changes the
  kind away from Contour clears them.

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

## CAM: setups, operations and machines

- **Automatic bottom for milling Contour and Drill:** an explicit
  `depths.bottom` always takes precedence. For a new operation, an empty
  bottom uses a common selected floor for Contour or a common identifiable
  blind-hole depth for Drill. An Outside Contour of the stock outline or
  a body's exterior top outline cuts to stock bottom. An Inside or
  Outside Contour whose inputs are all edges forming closed outlines
  takes the depth of the opening beside them (mitcad#3015; see the
  section "Auto Bottom of a contour on picked edges" at the end).
  If the picks do
  not establish a single safe depth, set an explicit bottom. A saved operation without
  `auto_bottom_from_selection: true` keeps the legacy stock-bottom
  behavior. Set that field in `cam_operation_edit` to opt in. Leaving the
  field out of an edit preserves the saved setting.

## CAM: 3-axis operations

mitcad#1013, phase 3 (`core/cam/src/ops/surface.rs`, `raster.rs`,
`waterline.rs`, `roughing.rs`; `document/cam.rs`; the design in
[docs/cam.md](../../../docs/cam.md), "3-axis machining"): three operation
kinds of a setup that machine the bodies' surfaces from their triangle
meshes (each body meshed within 0.005 mm, `CAM_SURFACE_DEVIATION`, in the
setup's work coordinates), added and edited with `cam_operation_add` and
`cam_operation_edit` like the others.
