{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_operation_edit",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/cam_operation_edit.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/cam_operation_edit.json)

CAM: setups, operations and machines \> CAM setup and operation commands

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/cam_operation_edit.json)

## Native command JSON Schema

Changes a CAM operation's fields, and with setup moves it into another setup in the same undo step: checked there as it will be, so the changes may name that setup's tool and points profile. A points profile it followed stays behind; without another one in the changes it follows the model. Router Edge milling moved without a tool takes the bit like its Router Edge's from that setup's machine. Its reference: model\_reference \{"command": "cam\_operation\_edit"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changes ` | ` object ` | Yes | The fields to set; the optional values null to clear (model\_reference \{"section": "CAM: setups, operations and machines"\}) |  |
| ` cmd ` | ` "cam_operation_edit" ` | Yes |  |  |
| ` operation ` | ` integer ` | Yes | The operation's id | minimum: ` 0 ` |
| ` setup ` | ` integer \| string ` | No | Another setup to move it into, last there; its own when left out: its id (a number) or its name |  |


### Structure: ` changes `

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
    "changes": {
      "tabs": null,
      "tool": 2
    },
    "cmd": "cam_operation_edit",
    "operation": 4
  },
  {
    "changes": {
      "tool": 5,
      "turning": {
        "profile": 1
      }
    },
    "cmd": "cam_operation_edit",
    "operation": 4,
    "setup": 2
  },
  {
    "changes": {
      "tabs": {
        "height": "2 mm",
        "spacing": "100 mm",
        "width": "6 mm"
      }
    },
    "cmd": "cam_operation_edit",
    "operation": 4
  },
  {
    "changes": {
      "tabs": {
        "height": "2 mm",
        "positions": [
          {
            "at": {
              "point": [
                20,
                0,
                10
              ]
            },
            "kind": "point"
          }
        ],
        "shape": "triangular",
        "width": "6 mm"
      }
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
  "description": "Changes a CAM operation's fields, and with setup moves it into another setup in the same undo step: checked there as it will be, so the changes may name that setup's tool and points profile. A points profile it followed stays behind; without another one in the changes it follows the model. Router Edge milling moved without a tool takes the bit like its Router Edge's from that setup's machine. Its reference: model_reference {\"command\": \"cam_operation_edit\"}.",
  "examples": [
    {
      "changes": {
        "tabs": null,
        "tool": 2
      },
      "cmd": "cam_operation_edit",
      "operation": 4
    },
    {
      "changes": {
        "tool": 5,
        "turning": {
          "profile": 1
        }
      },
      "cmd": "cam_operation_edit",
      "operation": 4,
      "setup": 2
    },
    {
      "changes": {
        "tabs": {
          "height": "2 mm",
          "spacing": "100 mm",
          "width": "6 mm"
        }
      },
      "cmd": "cam_operation_edit",
      "operation": 4
    },
    {
      "changes": {
        "tabs": {
          "height": "2 mm",
          "positions": [
            {
              "at": {
                "point": [
                  20,
                  0,
                  10
                ]
              },
              "kind": "point"
            }
          ],
          "shape": "triangular",
          "width": "6 mm"
        }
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
    "cmd": {
      "const": "cam_operation_edit"
    },
    "operation": {
      "description": "The operation's id",
      "minimum": 0,
      "type": "integer"
    },
    "setup": {
      "description": "Another setup to move it into, last there; its own when left out: its id (a number) or its name",
      "type": [
        "integer",
        "string"
      ]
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
| `cam_operation_edit` | `operation`, `changes` (its fields; the optional values null to clear), `setup` (another setup to move it into with the changes, last there) | `{}`; undo `Edit CAM Operation`. With another `setup` the operation is checked as it will be there: `changes` may name that setup's tool and [points profile](#operations-that-follow-a-points-profile). `{"visible"}` alone is the operation's [eye](#the-setups-and-an-operations-eye). A change of `inputs` without `flipped_outlines` carries the flips by outline ([a Contour's outlines](#a-contours-outlines-and-their-sides)) |

## Turn Threading from the thread table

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

### CAM: setups, operations and machines > The setup's and an operation's eye

- An operation's: `cam_operation_edit` with `{"visible"}` alone is its
  eye: one undo step named as a body's eye (`Hide Adaptive 1`, `Show
  Adaptive 1`), nothing checked and no toolpath out of date; a hidden
  operation still posts and simulates; `cam_setups` reports it when false.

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

### CAM: an operation's fields > Automatic Bottom in milling

A saved operation without `auto_bottom_from_selection: true` keeps the
stock bottom (`legacy_stock_bottom`). Set that field in
`cam_operation_edit` to opt in; leaving it out of an edit preserves the
saved setting. A new milling Contour or Drill resolves from its picks.

### CAM: Contour > A Contour's outlines and their sides

- **Edits keep each flip on its outline.** A `cam_operation_edit` that
  changes `inputs` without giving `flipped_outlines` carries the saved
  flips by outline, not by number: each flipped outline is looked up among
  the new inputs' outlines (the same closed or open outline at the same
  height within the outlines' tolerance, 0.005 mm, whichever point it
  starts at and whichever way it runs) and keeps its flip under its
  number there; one not among them loses its flip. A reorder, an added or
  a removed pick never flips another outline. When the saved or the new
  inputs' outlines cannot be read, the edit is refused ("… The flipped
  outlines cannot be carried over to the new selection: give Flipped
  Outlines with the change."). An edit that gives `flipped_outlines`
  numbers them for its own inputs; one that changes the kind away from
  Contour clears them.

### CAM: Contour > Ramp down the contour

A Contour's `contour_ramp` `{angle, max_stepdown, feed}` (values as the
other CAM values: `angle` an angle, `max_stepdown` and `feed` lengths,
`feed` per minute) cuts each outline in one long ramp in place of the
passes at set depths and of the `entry` (which is kept as it is and not
used):

- `cam_operation_edit` with `contour_ramp: null` clears it.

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

### CAM: Drill and holes > The holes of a setup's bodies

- With a drilling, `operation` (the one edited) and/or `changes` (its
  fields as `cam_operation_edit` takes them; a new one's with `kind` and
  `tool`, as `cam_operation_auto`), the answer also has `drilled`:
  `{picked, added}` the ids of the holes it picks and its Hole Selection
  adds, or `{error}` with the rule's refusal, and its `fix` where one is
  known: `{bottom}` for a found blind hole too shallow, the deepest Bottom
  (work Z, rounded up to 0.01 mm) that keeps the tip in every found blind
  hole. The Drill panel offers it as a button.

## CAM: 3-axis operations

Three operation kinds of a setup that machine the bodies' surfaces from
their triangle meshes (each body meshed within 0.005 mm,
`CAM_SURFACE_DEVIATION`, in the setup's work coordinates), added and
edited with `cam_operation_add` and `cam_operation_edit` like the others
(the design in [docs/cam.md](../../../../docs/cam.md), "3-axis
machining").

## CAM: posts, machines and tool libraries

| Query | Fields | Result |
|---|---|---|
| `cam_post` | `setup`, `dialect` (another than the setup's), `units` (`millimetres`, `inches`), `operations` (ids of the setup's operations; all when left out: [CAM: Post Process of chosen operations](#cam-post-process-of-chosen-operations)), `after` (ids: the operations that run before them, when they are not the setup's earlier ones: [CAM: Split output by tool](#cam-split-output-by-tool)), `copies` (only these copies of the setup's toolpath patterns, numbered as Skipped Copies counts them; the others skipped for this post alone, the program named "<setup> - copy 3 only"; refused without a pattern, with none named or a number no pattern has), `check`, `write_anyway`, `resolution`, `max_nodes` ([CAM: the post gate](#cam-the-post-gate)) | `{text, extension, dialect, label, units}`: the setup's G-code, starting (after a tape mark) with four comment lines saying that MitCad CAM is highly experimental and the code is to be checked in a simulator and run with care before cutting, written even when comments are off; with a post of your own also `my_post: {name, version, base}`; `warnings` where a drill is larger than its holes (written anyway); `compare` and `record` ([CAM: a repeat post's changed lines](#cam-a-repeat-posts-changed-lines)); `selection` for some operations. Refused while an operation fails or the setup has no machine, or when MitCad does not write for the dialect (the setup's, else its machine's controller): "MitCad does not write G-code for that controller." ("lathe G-code" on a lathe); the refusals of a post of your own: [CAM: posts of your own](#cam-posts-of-your-own) |
| `cam_dialects` | | `dialects`: `[{id, label, extension}]`: the built-in milling dialects (`probes_work_zero: true` on one that probes the work zero when the setup asks: MillenniumOS), the turning dialects with `lathe: true`, then the design's posts of your own: `{id: "my:<id>", label (its name), extension, my_post: true, version}`, a turning post with `lathe: true`, one with `probe` lines with `probes_work_zero: true`, one that cannot be read with its `problem` in words |
| `cam_machines` | | `machines`: each with its `tools` and `used_by` (setup ids) |
| `cam_library` | `project` | `machines`: `[{library, id, name, controller, version, tools, path, in_design}]` of the user's library, the project's, then MitCad's example machines (`library` `examples`, `path` null, `in_design` the design's copy, if any); `posts`: `[{library, id, controller, name, version, lathe, path, in_design}]`; `folders`; `problems` |
| `cam_library_machine` | `library` (`user`, `project`, `examples`), `id`, `project` | `{library, id, version, path, machine: {id, machine, tools}}`: a library's machine whole (`path` null for an example) |
| `cam_tool_uses` | `machine` (the design's machine) | `{machine, uses: [{setup, setup_name, operation, name, tool, role (tool, rest_from), has_tool}], missing}`: the operations of the setups on it with the tool numbers they use; `missing` the numbers they use that no tool of the machine has (none for a machine the design does not keep) |
| `cam_tool_libraries` | `project` | `{libraries: [{library, id, name, version, path, tools: [{id, version, tool}]}], problems}`: the standard tool libraries of the user's folder and the project's |
| `cam_crib_changes` | `library`, `machine`, `project` | `{machine, version, tools: [{number, name, status (crib_only, up_to_date, library_changed, library_tool_gone), source, library_version, changes: [{field, now, then, own}]}]}` |
| `cam_default_tools` | `library`, `project`, `file` | `{tools: [{id, version, tool, changes, edited}]}`: what MitCad's default library `file` (`mitcad-turning-metric`, …) has that the copy in the library folder has not: tools added since it was copied, or deleted from it (`changes` null), and tools of a later version than the copy's (`changes` the fields that differ, `{field, now, then, own}`; `edited` whether the user changed the copy's tool: it is none that MitCad ever gave); none for any other library |
| `cam_crib_groups` | `library`, `project` | `{groups: [{tool, members: [{machine, machine_name, number, name, own}]}]}`: the library's cribs' tools not from a standard library (lathe tools left out) grouped by the same tool (kind and its values, diameter, shank, flute length, flutes and neck to a thousandth) of the same name (case and spaces aside), never two tools of one machine in a group; `tool` the library tool the group would make, `own` the fields a member would keep as its own |
| `cam_design_tool_changes` | `machine` (the design's), `project` | `{machine, crib: {library, id, version} or null, tools: [{number, name, status (same, crib_changed, not_in_crib), changes, used_by: [{operation, name, setup}]}]}` |
| `cam_cutting_calculate` | a tool's row: `tool` (as `cam_tool_put` takes it), `material`, `machine` (a design machine's id, or `{min_rpm, max_rpm, max_feed, max_feed_z, power_kw, rigidity}`); an operation's values: `setup`, `operation` (a new one when left out), `changes` (as `cam_operation_auto` takes them), `material` (the setup's `stock_material` when left out); a `material` is `{"material": "<id>"}`, an id, or a cutting group's word | `{spindle_rpm, feed, plunge_feed, stepdown, stepover, vc, chip_load, power_kw, notes, shop (true when a shop number was used), own_numbers (true when a number of the material's own was used, in `shop`'s place), material (its cutting group), material_id, material_name, cut}`, and for a tool `row: {material, spindle_rpm, feed, plunge_feed}` (its `material` the cutting group, or with `design_row: true` the id of a material with numbers of its own: a row of `design_cutting_data`; worked out with flood coolant for a full-width cut, so safe in every operation using the tool: the table's chip load, never raised for a light stepover), for an operation `changes` (`cutting`, and where it has them `stepover` and the whole `depths` with `step_down`, as `cam_operation_edit` takes them). The shop's numbers from the cutting data (`cam_cutting_data`'s `used`) replace the table's; an operation's own `coolant` slows steel and stainless (Mist 0.9, Air or Off 0.8, said in `notes`). Nothing is changed. Refused in words: a tool kind or operation it does not work out (slot, dovetail and lollipop mills, thread mills, counterbores, boring heads, probes, lathe tools and turning), no material, no machine |
| `cam_cutting_data` | `library` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | The shop's cutting data, the user CAM library's `cam/cutting-data.json`: `{folder, path, version (0: no file yet), mill_materials, router_materials, shop: {<material>: {carbide_vc, carbide_fz10, hss_vc, hss_fz10, carbide_drill_vc, carbide_drill_f10, hss_drill_vc, hss_drill_f10, tap_vc}}, materials: [{material, label, design_material (the built-in material shown for the group), wood, defaults: {the same keys: MitCad's own numbers}}]}`. No file: 8 mill and 6 router materials, no shop numbers; no user library folder: the same with `folder` null. A damaged file is refused in words |
| `cam_tools_place` | `machine` (whole, as it is now), `tools` (as the machines keep them), `reserved` (numbers not to give) | `{machine, placed: [{from, to, name}], left_out: [{number, name, reason}]}`: the tools added as they would be: a tool keeps its number when it is free, within the machine's slots (a lathe's turret stations, else 1 to 999) and not `reserved`, else takes the next free one above it; a lathe tool is left out on a milling machine ("it is a lathe tool and this machine takes milling tools only"), a milling tool on a lathe without live tools; a live tool's `mount` is dropped on a milling machine. Nothing is kept |
| `cam_tools_read` | `path` (a tools file, a machine file, a tool library's JSON or `.tools` file; at most 64 MB) | `{kind (tools, machine, library), machine, tools, skipped: [{number, name, reason}], to_check: [{number, name, reason}]}` (`to_check`: tools read whose record does not say all of them, a thread mill's hand): a tools file's tools (`{"format": "mitcad-cam-tools", "version": 1, …, "tools"}`), a machine file's machine (as a library keeps it, under the `id` it names, else the file's name) with its tools, or a tool library's milling tools in millimetres numbered as the records number them (0: none): flat, face and slot mills as flat end mills, ball and lollipop mills, bull nose and radius mills (`RE`), chamfer and engraving mills (twice `TA`, the `tip-diameter`), drills, spot and center drills (`SIG`); the sizes `DC`, `SFDM`, `LCF`, `LB` (else `OAL`), `NOF`, the holder's description and the first preset's `n`, `v_f`, `v_f_plunge`, converted from inches. Skipped with the reason: holders, lathe tools, tapered mills with a corner radius, a record without a cutting diameter. Refused: "The file cannot be read.", "The file is neither a tools file, a machine file nor a tool library." |
| `cam_tools_export` | `machine` (whole), `numbers` (the tools in this order; all when left out), `format` (`csv`, `tsv`, `tools`, `machine`), `version` (a machine file's) | `{text}`: a CSV table (CR LF lines, fields with a comma, a quote or a line break quoted) or a tab-separated one, their headings with the units (`Diameter (mm)`, `Point Angle (deg)`, `Spindle Speed (rpm)`, `Feed (mm/min)`; a lathe's `Station`, `Kind`, `Holder Size (mm)` and its insert columns after), the values as the machine keeps them; a tools file; or the machine file with its `id` |
| `cam_my_post_template` | `dialect` (a built-in dialect's id, or `my:<id>`), `name` (the copy's name; `My <label>` when left out) | `{id, controller, lathe, post}`: a built-in dialect copied as it writes, with an id made of its name that the design does not use; `generic` the plain post *Generic G-code* that is no controller's own; a post of your own as the design keeps it, one of revision 1 with the lines it writes its cycles by (put again unchanged, it stays as it was). Every milling dialect is copied but `haas_pre_ngc` ("MitCad cannot yet copy the post for Haas pre-NGC into a post of your own: it writes more of its program than a post of your own holds."). Refused: an unknown dialect ("MitCad does not write G-code for that controller.") |
| `cam_my_post_read` | `path` (a post file, at most 4 MB), `lathe` (the kind of machine it is for; either when left out), `project` (the project's folder) | `{id, controller, lathe, post}` for `cam_my_post_put`: the file's post, with the file's name as its id, or the next free one (`-2`, …) where the design, the user's library or the project's has another post of that id. The design is unchanged. Refused in words: no post of your own, one a newer MitCad saved, one with settings this MitCad does not know, one of the other kind (`lathe`) |
| `cam_my_post_export` | `dialect` (`my:<id>`) | `{text, file}`: the design's post as a library's file has it, and a name for the file. Refused for a built-in dialect ("Only a post of your own is exported: save the controller's post as My Post first.") |
| `cam_post_split` | `setup`, `copies` (as `cam_post`) | `{setup, files: [{number, tool, operations, names, after}]}`: a program for each tool of a milling setup, in the order they run ([CAM: Split output by tool](#cam-split-output-by-tool)) |
| `cam_timeline` | `setup`; `operations` (ids; the whole setup when left out, as `cam_post` takes them) | `{setup, work_offset ("G54"…), machine_origin ([x, y, z] or null: machine = work + it), rapid_feed, total (s), tool_changes, operator_stops, operations: [{id, name, tool: {number, name}, spindle_rpm, start, link, duration, moves: [[start, duration, kind, feed, x, y, z]]}], events: [{kind: retract (z) / tool_change (tool, name, previous, change: manual/controller/program) / spin_up (rpm) / park, start, duration}], tools: [{number, name, duration, operations}]}`, with `earlier_left_out` for a selection of operations. Seconds to the µs; move kinds `rapid`, `line`, `plunge`, `arc`; work coordinates. An operation's `duration` (its moves after the first) is `cam_generate`'s, its `link` the first rapid from where the tool was (after a tool change: from above its first point at the safe height); no acceleration, tool changes 0 s (docs/cam.md "Simulation timeline"). A lathe setup (two axes; live tools and the sub-spindle refused in words): `turning: true`, `machine_origin` null, moves at `[x radius, 0, z]` with kinds `rapid`, `line`, `arc`, `thread` and two more columns `rpm`, `per_rev` (null for a rapid), feeds per revolution timed at the spindle's speed of the move, events `reposition` (`to`, the tool change position) before each tool change and at the end, the turret's change `controller`. Refused without a machine or while an operation fails |
| `cam_playback` | `setup`; `at` (`{done, fraction}`: the moves of the program cut and the share of the next; the end when left out); `session` (the one the caller has); `operations` (ids: some of the setup's, as `cam_post` takes them; a session of their own) and `start` (`earlier`, the default: from the stock the operations left out before the last one chosen leave, as Post takes them as cut; `raw`: from the raw stock), `after` (ids, as `cam_post`), the first answer's `selection` `{operations, start, earlier, earlier_cut}`; `resolution`, `max_nodes`, `tolerance` as `cam_simulate` takes them; `per_mm` (a milling setup: the units a millimetre `heights` and `runs` are given in, 1 to 1000000; 1000, micrometres, when left out; `initial` is always in micrometres) | A new session (`session` left out, not the model's, or the design changed): `{session, full: true, setup, work, grid, moves, operations: [{id, name, first, moves}], initial, heights, part, remaining, rapid_cuts (with `index`, the move's in the program), loose_pieces (as `cam_simulate`'s, with `index`, the last move of the operation that frees the piece; not among `problems`, they hold no post), removed, keyframes: {count, interval, bytes}, at, tip}`; within it `{session, full: false, runs, at, tip}`, `runs` the nodes changed since its last answer (`0, -n` for unchanged). The stock is what a straight run to the place cuts, bit for bit; the session is built once (keyframes every 32 moves within 256 MB), reports progress and stops on cancel (docs/cam.md "Simulation playback"). A lathe setup (two axes, as `cam_timeline`): `turning: true`, `section` (the nodes' Z), `initial` and `heights` as `{inner, outer}` radii runs, `runs` the same way, `left`, `left_at`, `gouges`, `rapid_cuts` (`{message, operation, at}`), `zones` and `turret` per operation as `cam_simulate` gives them; the end is `cam_simulate`'s turned stock to the bit. Its `problems` are what the post gate checks ([CAM: the post gate](#cam-the-post-gate)) |

### CAM: points profiles for turning > Operations that follow a points profile

Turn Roughing and Turn Finishing take `turning.profile` (a profile's id;
the model's section when left out). The operation follows the profile on
its side (`outside` or `inside`) with the setup's stock and its own
limits, allowances and plunge, as it follows the model:

- **Edited into another setup** (`cam_operation_edit` with `setup`), the
  operation follows the profile `changes` name in `turning.profile`, one of
  the setup it goes into, else the model: the ids are each setup's own, and
  the profile it followed stays behind. The tool, the profile and the other
  changes are checked once, in that setup, so they may be ones the setup it
  leaves does not have. One undo step. Tests:
  `core/model-tests/cam/src/points_profile_6641_tests.rs` and the Linux UI
  test `ui-cam-turning-setup-change`.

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

## Waterline Finishing's Ramp

The operation kind `waterline_finish` takes `ramp`, `{"angle",
"max_stepdown", "feed"}` (values as the other CAM values: `angle` an
angle, `max_stepdown` and `feed` lengths, `feed` per minute): the tool
goes down round each wall in one long ramp in place of level by level.
Left out, it cuts at constant heights. Given with the whole `kind`, by
`cam_operation_add` and `cam_operation_edit`.

## CAM: Horizontal Finishing

`{"type": "horizontal_finish"}` finishes the level areas of the bodies,
each at its own height, after 3D Roughing (the design in
[docs/cam.md](../../../../docs/cam.md), "3-axis machining"). It is added
and edited with `cam_operation_add` and `cam_operation_edit` like the
other [3-axis operations](#cam-3-axis-operations) and has no fields of its
kind.

## The threads CAM reads from the design

- `thread_notice` of an operation of `cam_setups` and `cam_operations`, and
  among the `values` of `cam_operation_auto`: a `turn_thread` or a
  `thread_mill` whose thread is not the one the model has on its picks.
  `{message, changes}`; `changes` go to `cam_operation_edit` as they are and
  take the model's thread. They are left out where the operation cannot cut
  it (Threading and a thread of several starts). A fit is no difference: a
  typed diameter within 0.35 of the pitch. `cam_post` lists the message among
  its `warnings`.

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
