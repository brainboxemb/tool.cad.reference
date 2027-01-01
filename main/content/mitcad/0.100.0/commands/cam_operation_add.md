{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_operation_add",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/cam_operation_add.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/cam_operation_add.json)

CAM: setups, operations and machines \> CAM setup and operation commands

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/cam_operation_add.json)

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
- ` cutting ` — ` object `: \{spindle\_rpm, feed, plunge\_feed, ramp\_feed\}, values; the tool's where left out; ramp\_feed (ramps and helixes going down) empty: 70 % of the feed
- ` depths ` — ` object `: \{top, bottom, step\_down\}, values
- ` direction ` — ` string `: The cutting direction; enum: ` ["climb", "conventional"] `
- ` entry ` — ` object \| null `: \{"kind": "plunge"\}, \{"kind": "ramp", "angle"\} or \{"kind": "helix", "radius", "angle"\}; null clears it
- ` heights ` — ` object `: \{clearance, retract\}, values
- ` inputs ` — ` array<not specified> `: What it cuts: \{"kind": "stock"\}, \{"kind": "face", "body", "face"\}, \{"kind": "region", "sketch", "region"\}, \{"kind": "edges", "body", "edges"\}, \{"kind": "curves", "sketch", "curves"\} or \{"kind": "point", "at"\}, each but the stock with its occurrence
- ` kind ` — ` object `: \{"type": "facing"\}, \{"type": "contour", "side": "outside" \| "inside" \| "on", "width\_of\_cut", "height\_of\_cut"\} (for cam\_cutting\_calculate only, each \{"percent": n\} of the tool diameter or \{"length": value\}: width left out a full slot, height left out the step down), \{"type": "pocket"\}, \{"type": "drill", "peck", "chip\_break", "canned\_cycle", "cycle": "auto" \| "drill" \| "spot" \| "dwell" \| "peck" \| "chip\_break" \| "tapping" (with a tap tool; auto taps with a tap) \| "reaming" (G85) \| "boring" (G89 with the dwell) \| "stop\_boring" (out at the rapid, the spindle turning on; auto reams with a reamer, bores with a boring head), "rigid\_tapping" (false: a floating holder; default true), "already\_drilled" (true: no check that the setup's earlier operations drilled the holes for a tap, a reamer or a boring head), "dwell" (seconds), "peck\_reduction", "min\_peck", "tip\_through", "break\_through", "holes": \{"mode": "same\_diameter" \| "diameter\_range", "min", "max", "same\_depth", "same\_top", "partial"\} (Hole Selection: more holes of the setup's bodies drilled after the picked ones)\}, \{"type": "adaptive", "max\_engagement", "rest"\} (degrees, more than 0 and less than 180; 45 when left out; rest \{"kind": "previous\_operations"\} or \{"kind": "operation", "operation"\}: only what earlier operations left) or \{"type": "rest", "from\_tool", "source"\} (source \{"kind": "bigger\_tool"\} by default, \{"kind": "previous\_operations"\} or \{"kind": "operation", "operation"\}: the stock as earlier operations of the setup cut it), or \{"type": "helical\_bore", "pitch", "angle" (degrees), "finish": \{"stock", "feed"\}, "holes" (as a drill's)\} (round holes milled to size down a helix; its inputs holes' walls, circular edges or sketch circles), or \{"type": "trace", "sideways": "off" \| "left" \| "right", "axial\_offset", "line\_width" (a V-bit's), "one\_way", "repeat", "preserve\_order", "fade\_in", "fade\_out" (how long an open line slopes down from Top at its start and up again at its end), "fade\_shape": "linear" \| "smooth"\} (the tool along lines, open or closed: curves, edges, whole sketches and texts, each cut from its own height), or \{"type": "thread\_mill", "thread": \{"standard", "designation"\} or "diameter" and "pitch" with "starts" (left out: the picked holes' own thread), "side": "inside" \| "outside", "left\_hand", "depth", "tip\_radius", "passes", "constant\_area", "spring\_passes", "break\_through", "holes" (as a drill's), "already\_drilled"\} (a thread in drilled holes or on round bosses with a thread mill; its inputs holes' or bosses' walls, circular edges or sketch circles), or \{"type": "deburr", "edges": "picked" (default) \| "all\_but" (all but its picked edges), "width", "tip\_offset", "min\_angle" (degrees), "passes", "exclude\_holes": \{"min", "max"\} (diameters), "only": "outside" \| "holes" (round ones), "clearance" (from the fixtures)\} (a chamfer mill or a ball end mill breaks every sharp edge of the bodies it reaches from above, level or sloping; a lollipop or dovetail\_mill, which needs a neck, those underneath from below, down through holes that earlier operations opened or beside the part; its inputs edges and bodies, none: all), or \{"type": "texture", "min\_depth", "max\_depth", "min\_length", "max\_length", "max\_overlap", "variation" (percent), "angle" (degrees), "boundary\_offset", "seed", "picked\_curves" (one stroke along each picked curve), "follow\_surface", "skip\_air"\} (many short strokes of a ball end mill or a V-bit, the same for the same seed; its inputs areas, none: the stock's outline)
    - ` type ` — ` string ` (required in this object): enum: ` ["facing", "contour", "pocket", "drill", "adaptive", "rest", "helical_bore", "trace", "thread_mill", "deburr", "texture"] `
- ` lead ` — ` object \| null `: Arcs into and out of a wall, \{radius\}; null clears it
- ` name ` — ` string `: Its name; default the kind's next (Pocket 2)
- ` spindle ` — ` string `: The spindle's direction; enum: ` ["cw", "ccw"] `
- ` stepover ` — ` number \| string `: The stepover of facing, pocket offset loops, a helical bore's helices and the 3-axis operations; adaptive clearing and rest machining have none (null clears it): a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units ("0.25 in", "thickness + 1")
- ` stock_to_leave ` — ` number \| string `: The stock to leave (null clears it): a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units ("0.25 in", "thickness + 1")
- ` suppressed ` — ` boolean `: Suppressed
- ` tabs ` — ` object \| null `: Holding tabs of a contour, \{count, width, height\} (count tabs on each outline, 1 to 64), \{spacing, width, height\} (a tab about every spacing mm along each outline, at least one; a value more than 0) or \{positions, width, height\} (one tab for each \{"kind": "point", "at"\} on the outline it is nearest, centered at its nearest place; an outline without one has no tabs); shape "flat" (the default) or "triangular" (ramped up along the outline to height at the tab's middle and down again); null clears them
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
          "description": "{spindle_rpm, feed, plunge_feed, ramp_feed}, values; the tool's where left out; ramp_feed (ramps and helixes going down) empty: 70 % of the feed",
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
          "description": "{\"type\": \"facing\"}, {\"type\": \"contour\", \"side\": \"outside\" | \"inside\" | \"on\", \"width_of_cut\", \"height_of_cut\"} (for cam_cutting_calculate only, each {\"percent\": n} of the tool diameter or {\"length\": value}: width left out a full slot, height left out the step down), {\"type\": \"pocket\"}, {\"type\": \"drill\", \"peck\", \"chip_break\", \"canned_cycle\", \"cycle\": \"auto\" | \"drill\" | \"spot\" | \"dwell\" | \"peck\" | \"chip_break\" | \"tapping\" (with a tap tool; auto taps with a tap) | \"reaming\" (G85) | \"boring\" (G89 with the dwell) | \"stop_boring\" (out at the rapid, the spindle turning on; auto reams with a reamer, bores with a boring head), \"rigid_tapping\" (false: a floating holder; default true), \"already_drilled\" (true: no check that the setup's earlier operations drilled the holes for a tap, a reamer or a boring head), \"dwell\" (seconds), \"peck_reduction\", \"min_peck\", \"tip_through\", \"break_through\", \"holes\": {\"mode\": \"same_diameter\" | \"diameter_range\", \"min\", \"max\", \"same_depth\", \"same_top\", \"partial\"} (Hole Selection: more holes of the setup's bodies drilled after the picked ones)}, {\"type\": \"adaptive\", \"max_engagement\", \"rest\"} (degrees, more than 0 and less than 180; 45 when left out; rest {\"kind\": \"previous_operations\"} or {\"kind\": \"operation\", \"operation\"}: only what earlier operations left) or {\"type\": \"rest\", \"from_tool\", \"source\"} (source {\"kind\": \"bigger_tool\"} by default, {\"kind\": \"previous_operations\"} or {\"kind\": \"operation\", \"operation\"}: the stock as earlier operations of the setup cut it), or {\"type\": \"helical_bore\", \"pitch\", \"angle\" (degrees), \"finish\": {\"stock\", \"feed\"}, \"holes\" (as a drill's)} (round holes milled to size down a helix; its inputs holes' walls, circular edges or sketch circles), or {\"type\": \"trace\", \"sideways\": \"off\" | \"left\" | \"right\", \"axial_offset\", \"line_width\" (a V-bit's), \"one_way\", \"repeat\", \"preserve_order\", \"fade_in\", \"fade_out\" (how long an open line slopes down from Top at its start and up again at its end), \"fade_shape\": \"linear\" | \"smooth\"} (the tool along lines, open or closed: curves, edges, whole sketches and texts, each cut from its own height), or {\"type\": \"thread_mill\", \"thread\": {\"standard\", \"designation\"} or \"diameter\" and \"pitch\" with \"starts\" (left out: the picked holes' own thread), \"side\": \"inside\" | \"outside\", \"left_hand\", \"depth\", \"tip_radius\", \"passes\", \"constant_area\", \"spring_passes\", \"break_through\", \"holes\" (as a drill's), \"already_drilled\"} (a thread in drilled holes or on round bosses with a thread mill; its inputs holes' or bosses' walls, circular edges or sketch circles), or {\"type\": \"deburr\", \"edges\": \"picked\" (default) | \"all_but\" (all but its picked edges), \"width\", \"tip_offset\", \"min_angle\" (degrees), \"passes\", \"exclude_holes\": {\"min\", \"max\"} (diameters), \"only\": \"outside\" | \"holes\" (round ones), \"clearance\" (from the fixtures)} (a chamfer mill or a ball end mill breaks every sharp edge of the bodies it reaches from above, level or sloping; a lollipop or dovetail_mill, which needs a neck, those underneath from below, down through holes that earlier operations opened or beside the part; its inputs edges and bodies, none: all), or {\"type\": \"texture\", \"min_depth\", \"max_depth\", \"min_length\", \"max_length\", \"max_overlap\", \"variation\" (percent), \"angle\" (degrees), \"boundary_offset\", \"seed\", \"picked_curves\" (one stroke along each picked curve), \"follow_surface\", \"skip_air\"} (many short strokes of a ball end mill or a V-bit, the same for the same seed; its inputs areas, none: the stock's outline)",
          "properties": {
            "type": {
              "enum": [
                "facing",
                "contour",
                "pocket",
                "drill",
                "adaptive",
                "rest",
                "helical_bore",
                "trace",
                "thread_mill",
                "deburr",
                "texture"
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
          "description": "The stepover of facing, pocket offset loops, a helical bore's helices and the 3-axis operations; adaptive clearing and rest machining have none (null clears it): a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units (\"0.25 in\", \"thickness + 1\")",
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
          "description": "Holding tabs of a contour, {count, width, height} (count tabs on each outline, 1 to 64), {spacing, width, height} (a tab about every spacing mm along each outline, at least one; a value more than 0) or {positions, width, height} (one tab for each {\"kind\": \"point\", \"at\"} on the outline it is nearest, centered at its nearest place; an outline without one has no tabs); shape \"flat\" (the default) or \"triangular\" (ramped up along the outline to height at the tab's middle and down again); null clears them",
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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

CAM: setups, operations and machines > CAM setup and operation commands

| Command | Fields | Result |
|---|---|---|
| `cam_operation_add` | `setup`, `operation` (`kind` and `tool` needed; [the operation's fields](#cam-an-operations-fields)), `index` (last when left out) | `{"operation": id}`; named `Pocket 2` and the like unless `name`; undo `Add CAM Operation`. Refused: a tool the setup's machine lacks, an input whose body or sketch is not at the marker, a field on an operation it is not for (in the words of its section), a ramp or helix on facing or drilling |

## Turn Threading from the thread table

```json
{"cmd": "cam_operation_add", "setup": 1, "operation": {"tool": 1,
  "kind": {"type": "turn_thread", "pitch": 1.8143, "diameter": 36.657,
           "z_start": -2, "z_end": -62.467,
           "thread": {"standard": "npt", "designation": "1/2-14 NPT"}}}}
```

- **Insert Tip Radius**: `turn_thread`'s `tip_radius` (optional, a length
  or an expression, 0 or more; 0 a sharp tip) is the insert's tip radius
  for this operation in place of the tool's `shape.tip_radius`, which the
  tool library keeps; written only when set. Below 0 it is refused, at
  `cam_operation_add` and `_edit` and again at Generate should a
  parameter take it there, even with the depth given: "The Insert Tip
  Radius must be zero or more."

- **`tip_corrected`** (optional) says whether the depth left out without
  `thread` is corrected for a partial-profile insert's tip. A new
  operation (`cam_operation_add`, a kind changed into Threading) takes
  `true` when it is left out; `cam_operation_edit` keeps what the
  operation had when it is left out; a `tip_radius` given sets it `true`,
  and it stays when the radius is cleared. An operation stored without
  it reads as `false`: without `thread`, with the depth left out and a
  partial-profile tool, it is cut from the pitch alone, on reopening,
  regenerating and editing its other values, until it is given an Insert
  Tip Radius (or `tip_corrected: true`), so that its program stays as it
  was. `false` given keeps the pitch-only depth on a new operation too.

### CAM: setups, operations and machines > CAM setup and operation queries

| Query | Fields | Result |
|---|---|---|
| `cam_setups` | | `setups`: each setup's fields (`visible` always) with `operations` (each with its `state`, `tool_name`: the name of its tool in the setup's machine, left out where the machine has no such tool, `warning`: its drill is larger than its holes, in words), `work` (`{origin, x, y, z}` in model coordinates, `stock_min`, `stock_max`, `model_min`, `model_max`, `bodies_top`, `safe_z` in work coordinates, with a mill's round bar `stock_bar`: `{axis, diameter, length}`, the bar in that box; or `{error}`), `effective_dialect`, the toolpath patterns' values as they come to now and their `copies`, or `error`, and `warning` ([Toolpath patterns](#toolpath-patterns)), and, when the setup cannot be computed, its own `error`; `machines`: `[{id, name, controller, tools}]` |
| `cam_setup_work` | `setup` (id or name; a new setup when left out), `changes` (the fields of `cam_setup_add` / `cam_setup_edit`) | `work`: the work that setup would have with those fields, as `cam_setups` gives it (`{error}` where a setup kept with them cannot be machined: a bar shorter than the part, no spindle axis), or `{error, refused: true}` with the reason the fields would be refused; the design is unchanged (the setup panel draws its work zero from it and warns with the `error`); with `patterns` in the `changes` also `patterns`, the rows `cam_setups` would give them ([Toolpath patterns](#toolpath-patterns)) |
| `cam_operations` | `setup` | `{setup, operations}` as `cam_setups` gives them |
| `cam_toolpaths` | `setup`, `operations` (ids; all when left out), `moves` (`false`: each toolpath's number of moves in place of the list, no findings; true when left out) | `{setup, work, operations: [{id, name, state, toolpath: {moves: [{kind: rapid \| line \| arc, to, feed, center, ccw}]}, tool, spindle_rpm, cut_length, duration, bounds, work_offset, resolved_bottom, bottom_source, warnings, error}], findings, spatial_checks_skipped, checks_partial, spindle_nose}`: computed when asked, in work coordinates (`work` places them in the model); `findings` the machine check's (`{message, operation, at}`) of the operations that computed, with `checks_partial: true` when an operation failed or the program cannot be built ([the machine check](#cam-machines-and-the-machine-check)); with `"moves": false` each `toolpath` is `{moves: <their number>}`, a lathe operation has no `turn_path`, `source_moves`, `work_toolpath` or `live.path`, the checks do not run (no `findings`, no `checks_partial`), and everything else is as in the full answer; the readouts Simulate shows in [Simulate's readouts](#simulates-readouts) |
| `cam_simulate` | `setup`, `until` (`{operation (id), move (index in its toolpath), copy}`; the end when left out), `frames` (moves to take snapshots after, at most 1000), `resolution` (mm), `max_nodes`, `tolerance` (thicknesses up to it count as none; 0.01 mm), `result` (`heights`, the default, or `remaining`), `alone` (also each operation run on its own from the uncut stock; false) | `{setup, work, grid: {origin, step, nx, ny, bottom, top}, until (the last move cut), rapid_cuts: [{message, operation, move, leg, depth, at}], loose_pieces: [{message, size: [w, h], at: [x, y], area (mm²), operation}] (the pieces cut free with nothing holding them; `operation`, the one that frees it, when known), removed (mm³), lowest}`; with `alone`: `rapid_cuts_alone` (the same fields: each rapid that cuts the stock when its operation is the program's only one, from the uncut stock); with `heights`: `initial` and `heights` (runs before and after), `frames: [{operation, move, runs}]` (each the changes since the snapshot before, the first since `initial`) and `part` (runs; with bodies); with bodies: `remaining: {tolerance, max, mean, volume, area, thickest: [{at, model, thickness}], gouge, gouges, beside, beside_volume, part_nodes, beside_nodes}` (the places in work coordinates and in the model, the thickest first, apart by the smallest tool's diameter); a pattern's operations' rows and places carry `copy`. Refused while an operation fails ([stock simulation](#cam-stock-simulation)) |
| `cam_auto_bottom` | `setup` (id or name), `operation` (its fields as `cam_operation_add` takes them, `kind` needed; with `edited`, the changes as `cam_operation_edit` takes them), `edited` (the id of the saved operation the fields change; a new operation when left out) | `{resolved_bottom, bottom_source}` (work Z in mm; `explicit`, `picked_floor`, `blind_hole`, `stock_cutout` or `legacy_stock_bottom`, the last with the saved operation's `warnings`); `{error}` when the picks do not establish a depth (the same words as Generate's); `{}` for other operations and on a lathe. Refused: an unknown setup or operation, a new operation without `kind` ([Automatic Bottom](#automatic-bottom-in-milling)) |
| `cam_operation_auto` | `setup` (id or name), `operation` (the id of the operation edited; a new one when left out), `changes` (the fields of `cam_operation_add`'s `operation`, a new one's with `kind` and `tool`; of `cam_operation_edit` for an edited one) | `values`: `{field: entry}` for the fields that can be worked out ([Auto values](#auto-values-of-empty-fields)). Refused only for a setup or operation that is not there, or a new operation without `kind` or `tool` |
| `cam_contour_outlines` | `setup` (id or name), `operation` (the id of the operation edited; a new one when left out), `changes` (the fields of `cam_operation_add`'s `operation`, a new one's with `kind`; of `cam_operation_edit` for an edited one), `flipped_for` (optional: the `inputs` the flipped outlines of `changes` are numbered for, when the picks changed since) | `outlines`: `[{number, closed, flipped, side, at, toward}]` in their order, `side` the one each is cut on, a closed one's `at` the point halfway along it and `toward` the unit direction from there to that side (an open one's too when its part side can be told), in model coordinates (the Contour panel's arrows); `flipped_outlines`: the operation's flips after the changes, carried by outline from `flipped_for`'s inputs (or, for an edit's changed `inputs` without `flipped_outlines`, from the saved operation's) onto the new ones; `outlines` empty on the line, for another operation and on a lathe; `error` in words when the outlines cannot be read, a flip cannot be carried or a flipped number is past the outlines. The design is unchanged ([a Contour's outlines](#a-contours-outlines-and-their-sides)) |
| `cam_edge_path` | `setup`, `body`, `picked` (edge names), `brought` (none; those of them nobody clicked), `to` (an edge name; left out: close them), `small` (false), `occurrence`, `any_height` as for `cam_edge_chain` | `{edges, closed, across}`: the edges between the picked ones ([Select Chain](#select-chain-the-outline-of-an-edge)) |
| `cam_edge_chain` | `setup` (id or name), `body`, `edge` (its name), `occurrence` (the path it was picked in, as an operation's input; left out: the body's only placement), `any_height` (true for the Boundary of a 3-axis operation; false) | `{face, edges}`: the level face's name and the loop's edge names in order ([Select Chain](#select-chain-the-outline-of-an-edge)) |
| `cam_height_of` | `setup`, `at` (a vertex, a sketch point, a point, an edge or a face, as an operation's inputs name them), `occurrence` | `{z}`: the work Z, in the setup's work coordinates ([a height picked in the model](#a-height-picked-in-the-model)) |
| `cam_holes` | `setup` (a milling setup), `operation` (a drilling edited), `changes` (its fields as `cam_operation_edit` takes them; a new one's with `kind` and `tool`), `tool_search` (`{smaller, larger, skip}`: the drill for the holes) | `{holes, groups}`, with a drilling also `drilled`, with `tool_search` also `tool`; the design unchanged. Refused on a lathe setup ([the holes of a setup's bodies](#the-holes-of-a-setups-bodies)) |
| `cam_hole_plan` | `setup` (a milling setup), `min`, `max` (the diameters taken), `tool_search`, `spot` (Spot + Drill; on when left out), `spot_diameter` (the smallest drill's when left out), `skip_groups` (group indices unticked), `tools` (`[{group, tool}]`: a group's tool chosen by its machine number), `spot_tool`, `tap` (tap the tapped groups after their drills; on when left out), `tap_clearance` (mm a tap keeps above a blind hole's bottom; left out, at least three pitches above the last of the hole's full width), `material` (the material a made tool's speeds are for when the setup has none; the setup is not changed) | `{rows, spot, tools, operations, message}`: Make Hole Operations' plan ([Make Hole Operations](#make-hole-operations)); the design is unchanged. Refused on a lathe setup ("Make Hole Operations is for a mill setup: a lathe setup drills on its axis.") |
| `cam_setup_sheet` | `setup`, `design` (the design's name, to head the page), `version` (`{number, date}`: the design's version, named on every page) | `{title, html}`: the setup's sheet for the operator as one HTML page to print ([setup sheet](#cam-the-setup-sheet)). Refused for a setup without a machine ("Choose a machine for the setup: the tools are in its tool library.") |
| `cam_setup_sheet_labels` | none | `{labels}`: the setup sheet's words in English, each a message the application translates as it does the model's, to send back as `cam_setup_sheet`'s `labels` ([setup sheet](#cam-the-setup-sheet)); the Sanity Check's words too |
| `cam_sanity_check` | `setup`, `design`, `version`, `labels`, `resolution`, `max_nodes`, `leftover`, `tolerance`, `reviewed`, `posted` | `{setup, title, html, passed, flags, compare, reviewed}`: the setup's report before posting, and the saved file against the reviewed program ([Sanity Check](#cam-the-sanity-check)) |

## CAM: an operation's fields

The fields of `cam_operation_add`'s `operation` and of
`cam_operation_edit`'s `changes`. An optional field is left out of the
file when unset, and an operation without it saves, generates and posts
as it reads; `null` in an edit clears it.

### CAM: Contour > Ramp down the contour

A Contour's `contour_ramp` `{angle, max_stepdown, feed}` (values as the
other CAM values: `angle` an angle, `max_stepdown` and `feed` lengths,
`feed` per minute) cuts each outline in one long ramp in place of the
passes at set depths and of the `entry` (which is kept as it is and not
used):

- Refused: on another operation (by `cam_operation_add` and
  `cam_operation_edit`: "Only a Contour ramps down its outlines."); with
  `finishing_stepdowns`, `finish_only_at_final_depth` or `order_by_depth`;
  by Generate, with holding tabs ("Holding tabs need passes at set depths:
  cut without the ramp down the contour."), an `angle` not more than 0 or
  not less than 90 degrees ("The ramping angle must be more than 0 and
  less than 90 degrees."), a `max_stepdown` or a `feed` of zero or less, a
  `max_stepdown` longer than the tool's flutes, and an outline so short
  that the angle would need more than 10 000 laps ("An outline is too
  short to ramp down at the ramping angle: make the angle steeper or cut
  without the ramp down the contour.").

## CAM: 2D Chamfer

```json
{"cmd": "cam_operation_add", "setup": 1, "operation": {"kind": {"type": "chamfer_2d", "side": "outside", "width": 0.5}, "tool": 2, "inputs": [{"kind": "edges", "body": "F2.b0", "edges": ["E{F23:side(c1[c9,c10])#1|F2:side(c53[c48,c59])}", "E{F23:side(c1[c9,c10])#1|F2:side(c59[c53,c58])}"]}]}}
```

## CAM: Deburr

```json
{"cmd": "cam_operation_add", "setup": 1, "operation": {
  "kind": {"type": "deburr", "width": 0.5, "exclude_holes": {"max": 10}},
  "tool": 2, "inputs": []}}
```

## CAM: Adaptive Clearing

**Engagement** (in its kind):

- `max_engagement`: the largest arc of the tool's circumference in the
  material, in degrees (a value or an expression, as the other CAM
  angles), more than 0 and less than 180. Left out it is the engine's 45.
  `cam_generate` passes it to the engine's adaptive pocket
  (`adaptive.max_engagement`); it is one of the operation's values, so a
  parameter's rename rewrites it and its value counts in the toolpath's
  fingerprint. `cam_operation_add` and `cam_operation_edit` refuse a value
  outside the range with "The maximum engagement must be more than 0 and
  less than 180 degrees." (an expression whose parameter later takes it
  out of the range fails its generation with the same words). A design
  file is read without this check, so a value out of range never keeps
  its CAM from opening. The application's panel shows Maximum Engagement
  (empty: `Auto (45°)`) and refuses 0° or less, or 180° or more, at the
  field ("Maximum Engagement must be more than 0° and less than 180°.").

## CAM: Rest Machining

Rest Machining (`{"type": "rest", "from_tool", "source"}`) cuts what
earlier cutting left (docs/cam.md, "Rest clean-up"). It has no stepover.
The kind's `source`:

```json
{"cmd": "cam_operation_add", "setup": 1, "operation": {"kind": {"type": "rest",
  "source": {"kind": "operation", "operation": 2}}, "tool": 3,
  "inputs": [{"kind": "region", "sketch": "F3", "region": "r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}"}],
  "depths": {"bottom": -3}}}
```

### CAM: Drill and holes > Make Hole Operations

`cam_hole_plan` gives Make Hole Operations' plan for a milling setup,
ready for `cam_operation_add`; nothing is changed:

- `rows`: the setup's holes in groups (as `cam_holes`' `groups`) within
  `min` and `max`, each `{group, count, holes, diameter, drill_diameter,
  thread, depth, end, top, steps, tool, ticked, number, reason, note,
  bore, operation}`:
  `drill_diameter` the diameter its drill is chosen for (a tapped group's
  tap drill, 17.473 for 1/2-14 NPT, as the `thread_sizes` query's
  `tap_drill`), `tool` the drill the rule of `cam_holes`' `tool_search`
  picks for it, `number` the machine's tool number when the
  tool is the setup's or the machine's (or the one chosen in `tools`),
  `ticked` false for a group in `skip_groups` or with a `reason` it is not
  drilled here ("Partial holes (cut open at an edge): not drilled here.",
  "Not open from this setup's side.", "No drill this large (the largest
  searched is Ø…): use a Pocket or a Helical Bore."), `bore` the end mill
  at hand that bores the group and `operation` `helical_bore` when it is
  planned so ([Helical Bore in Make Hole
  Operations](#helical-bore-in-make-hole-operations)), `note` for a tapped group
  ("…: tap drill only, tapping later.") or a stepped one ("Stepped
  (counterbore Ø…): drilled only, the counterbore later.").

- `operations`: one Spot for the ticked groups at each top (with `spot`,
  to the Spot Diameter), before them, then one Drill a group, kept to it
  by its Hole Selection (`same_diameter`, or `same_thread` when tapped,
  with `same_depth` and `same_top`), drills of one tool together; a group
  without a tool gets an operation without one (tool 0), flagged.

- `spot`: the Spot's tool, `{pick, short, make, diameter, depth, number,
  stock_above, left_out, flute_needed, message}` (`null` without a Spot):
  `pick` the tool chosen (a spot drill at hand, a chamfer mill at hand,
  then the libraries'), `depth` its cone's depth for the Spot Diameter,
  `number` the machine number the Spot takes; `tools`: the tools to put in
  the machine first (`{machine, tool, from, words}`): a crib's or a
  library's pick as it is, else one made to the holes, its name saying to
  check it. A new tool without speeds gets the calculator's for the
  setup's stock material (or `material`), flood.

- `message`: in words ("No holes to drill in this setup's range.", "3
  operations for 2 groups of holes. 1 tool put in the machine, 1 of them
  made to the holes: check it before posting.", and, with no Stock
  Material, what the made tools' speeds are for).

## CAM: 3-axis operations

Three operation kinds of a setup that machine the bodies' surfaces from
their triangle meshes (each body meshed within 0.005 mm,
`CAM_SURFACE_DEVIATION`, in the setup's work coordinates), added and
edited with `cam_operation_add` and `cam_operation_edit` like the others
(the design in [docs/cam.md](../../../../docs/cam.md), "3-axis
machining").

### CAM: the sub-spindle > Live tools on the sub-spindle

- **Operations** (`cam_operation_add`, `cam_operation_edit`): a live
  operation (`facing`, `contour`, `pocket`, `adaptive`, `drill`; `live`
  `face`, `diameter` or `plane`) takes `sub_spindle: true` after the
  setup's hand-over, as a turning operation does. It is computed the same
  way in the sub-spindle's work coordinates (the setup's turned round
  about its work X at the part's back: X as on the main spindle, Y and Z
  turned round, the zero on the axis at the part's back); its inputs are
  read there, its C is the angle there from its X towards its Y. A milling
  operation that is not a live one is refused there: "On the sub-spindle
  an operation turns the part's back or cuts it with a live tool."

## Router Edge milling

A CAM milling operation that runs a Router Edge's cut with the same router
bit, its centre along the bit's centre line, so that nothing is chosen
twice (docs/cam.md, *Router Edge milling*). Its operation kind
`router_edge` names the [Router Edge](#router-edge-router_edge) feature;
it has no inputs, no Top or Bottom, no stepover and no stock to leave. It
is added and edited with `cam_operation_add` and `cam_operation_edit`
([CAM: setups, operations and
machines](#cam-setups-operations-and-machines)):

```json
{"cmd": "cam_operation_add", "setup": 1, "operation": {"kind": {"type": "router_edge", "feature": "F2"}}}
{"cmd": "cam_operation_add", "setup": 1, "operation": {"kind": {"type": "router_edge", "feature": "F4"},
 "tool": 3, "depths": {"step_down": 2}, "heights": {"clearance": 10, "retract": 2}}}
```

| Field | |
| --- | --- |
| `kind.feature` | the Router Edge (`router_edge` feature) whose cut is milled |
| `kind.occurrence` | the occurrence its body was picked in, as an input's (left out: the root's, or a component placed once) |
| `tool` | a router bit of the setup's machine with the Router Edge's cutting profile and its sizes, including the cutting tip diameter where it shapes the edge, with no guide bearing or one no wider than the modelled guide (within 0.001 mm and 0.001°; the cutting length may differ); left out on `cam_operation_add`, and on a `cam_operation_edit` whose `setup` moves the operation into another setup, the machine's first such bit whose cutting length reaches the cut's depth (else the first such bit) |
| `depths.step_down` | the deepest pass (left out: the tool's flute length, the bit's cutting length: one pass) |
| `heights`, `cutting`, `spindle`, `coolant`, `suppressed`, `name` | as for every milling operation |

**Refused** in words: on `cam_operation_add` and `cam_operation_edit`, a
feature that is not a Router Edge ("Router Edge milling runs a Router
Edge: choose one of the design's Router Edges."), inputs ("Router Edge
milling takes its edges and paths from its Router Edge: it has no picks
of its own."), Top or Bottom ("… leave Top and Bottom empty."), a stepover
or stock to leave, a ramp or helix entry; a new operation without a tool,
or one edited into another setup without one,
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

## CAM: Trace

```json
{"cmd": "cam_operation_add", "setup": 1, "operation": {"kind": {"type": "trace", "line_width": 0.4}, "tool": 3, "inputs": [{"kind": "curves", "sketch": "F2", "curves": ["c1", "c2"]}]}}
```

Code: `core/cam/src/ops/trace.rs`, `core/model-cam/src/document/cam/trace.rs`.
Tests: `core/cam/src/ops/trace_tests.rs`,
`core/model-tests/cam/src/trace_tests.rs`, `cli.cam_trace`.

## CAM: V-Carve

```json
{"cmd": "cam_operation_add", "setup": 1, "operation": {"kind": {"type": "v_carve", "flat_depth": 1.5}, "tool": 3, "inputs": [{"kind": "region", "sketch": "F7", "region": "r{t2}"}], "depths": {"top": 0}}}
```

## CAM: V-Carve Clearance

```json
{"cmd": "cam_operation_add", "setup": 1, "index": 0, "operation": {"kind": {"type": "v_carve_clearance", "v_carve": 4}, "tool": 1, "stock_to_leave": 0.2}}
```

Code: `core/cam/src/ops/vcarve.rs` (`VCarveClearOp`,
`vcarve_clearance`, `ClearedBy`), `core/model-cam/src/document/cam/v_carve.rs`.
Tests: `core/cam/src/ops/vcarve_5834_tests.rs` (walls and floors in the
stock simulation with no, one and two clearance tools, residual stock,
an Allowance, Maximum Stepdown, Corner Sharpen, arcs),
`core/model-tests/cam/src/v_carve_5834_tests.rs`, and the LinuxCNC post
through `rs274` (`core/cam/tests/sim/linuxcnc_vcarve_sim.rs`, the ctest
`core.cam_linuxcnc_sim`).

## CAM: V-Carve's sketches and text

Two inputs of an operation, the V-Carve's letters and a command:

```json
{"cmd": "cam_operation_add", "setup": 1, "operation": {"kind": {"type": "v_carve"}, "tool": 3, "inputs": [{"kind": "sketch", "sketch": "F5"}, {"kind": "text", "text": {"words": "MitCad", "height": 10, "align": "center"}, "at": {"body": "F2.b0", "face": "F2:end(r{c1})"}}], "depths": {"top": 0}}}
```

## Waterline Finishing's Ramp

The operation kind `waterline_finish` takes `ramp`, `{"angle",
"max_stepdown", "feed"}` (values as the other CAM values: `angle` an
angle, `max_stepdown` and `feed` lengths, `feed` per minute): the tool
goes down round each wall in one long ramp in place of level by level.
Left out, it cuts at constant heights. Given with the whole `kind`, by
`cam_operation_add` and `cam_operation_edit`.

```json
{"cmd": "cam_operation_add", "setup": 1, "operation": {
  "kind": {"type": "waterline_finish", "slope": "45 deg",
           "ramp": {"angle": "2 deg", "max_stepdown": "0.5 mm"}},
  "tool": 1, "depths": {"step_down": "1 mm"}}}
```

## CAM: Horizontal Finishing

`{"type": "horizontal_finish"}` finishes the level areas of the bodies,
each at its own height, after 3D Roughing (the design in
[docs/cam.md](../../../../docs/cam.md), "3-axis machining"). It is added
and edited with `cam_operation_add` and `cam_operation_edit` like the
other [3-axis operations](#cam-3-axis-operations) and has no fields of its
kind.

## CAM: Helical Bore

```json
{"cmd": "cam_operation_add", "setup": 1, "operation": {
  "kind": {"type": "helical_bore", "pitch": 1, "finish": {"stock": 0.1, "feed": 400},
           "holes": {"mode": "diameter_range", "min": 8, "max": 30}},
  "tool": 1}}
```

## CAM: Thread Milling

```json
{"cmd": "cam_operation_add", "setup": 1, "operation": {
  "kind": {"type": "thread_mill"}, "tool": 7,
  "inputs": [{"kind": "point", "at": {"body": "F1.b0", "face": "F2:hole0.wall"}}]}}
```

## CAM: Round Finishing

```json
{"cmd": "cam_operation_add", "setup": 1, "operation": {"kind": {"type": "round_finish", "pattern": "radial", "center": {"kind": "point", "at": {"sketch": "F3", "point": "p1"}}}, "tool": 3, "stepover": 0.4, "inputs": [{"kind": "face", "body": "F2.b0", "face": "F2:end(r1)"}]}}
```

Refused in words: a center that is not a point ("The Center of a Round
Finishing is a point: pick a vertex, a round edge or a sketch point."), a
stepover radius not more than 0, nothing to cut ("The round finishing has
nothing to cut within its boundary."), on a nest's sheet a center on none
of its parts, or on several copies without a boundary to tell them by.

## CAM: Slope Finishing

```json
{"cmd": "cam_operation_add", "setup": 1, "operation": {"kind": {"type": "slope_finish", "cusp": 0.03}, "tool": 3}}
```

Refused in words: a split angle outside 5 to 85 degrees, a cusp height not
more than 0 or not less than the radius of the tool's corner, a flat end
mill without both spacings, a stepover wider than the tool, nothing to
cut, and more passes than there is room for: a stepover too small for the
area, or a step down of which more than 20,000 go into the depth.

## CAM: Inlay

```json
[
  {"cmd": "cam_operation_add", "setup": 1, "operation": {"kind": {"type": "inlay", "pocket_depth": 5}, "tool": 3, "inputs": [{"kind": "region", "sketch": "F7", "region": "r{t2}"}], "depths": {"top": 0, "step_down": 1}}},
  {"cmd": "cam_operation_add", "setup": 2, "operation": {"kind": {"type": "inlay", "half": "piece", "pocket_depth": 5, "surface_gap": 1}, "tool": 3, "inputs": [{"kind": "region", "sketch": "F7", "region": "r{t2}"}], "depths": {"top": 0, "step_down": 1}}}
]
```

Code: `core/cam/src/ops/inlay.rs`, `vcarve.rs` (`InlayFit`),
`core/model-cam/src/document/cam/v_carve.rs`. Tests:
`core/cam/src/ops/inlay_tests.rs`,
`core/model-tests/cam/src/inlay_8015_tests.rs`.

## CAM: Slot Feedrate

On a Contour and a Pocket, in `cam_operation_add` and
`cam_operation_edit`:

- `slot_feedrate` (Slot Feedrate, a length per minute, more than zero: "The
  Slot Feedrate must be more than 0."): the feed where the whole leading half
  of the cutter is in material. Above the cutting feed it is the cutting feed.
  Null or left out: every cut at the cutting feed, the toolpath and its
  fingerprint as without the field.

- `feed_reduction` (Feed Reduction): `slots_only` (left out) slows only those
  cuts; `by_engagement` also those between: the cutting feed up to the
  engagement of the operation's own stepover (`acos(1 - ae / r)`; a Contour,
  which has none: of 40 % of the diameter), then down to the slot feedrate at
  180°, in eight feeds with both ends, rounded down. Not kept without a slot
  feedrate.

## CAM: Texture

```json
[
  {"cmd": "cam_operation_add", "setup": 1, "operation": {"kind": {"type": "texture", "seed": 7}, "tool": 2}},
  {"cmd": "cam_operation_add", "setup": 1, "operation": {"kind": {"type": "texture", "picked_curves": true, "min_depth": 1, "max_depth": 1}, "tool": 2, "inputs": [{"kind": "curves", "sketch": "F3", "curves": ["c1"]}]}}
]
```

Code: `core/cam/src/ops/texture.rs`,
`core/model-cam/src/document/cam/texture.rs`. Tests:
`core/cam/src/ops/texture_tests.rs`,
`core/model-tests/cam/src/texture_2036_tests.rs`.
