{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_setup_add",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/cam_setup_add.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/cam_setup_add.json)

CAM: setups, operations and machines \> CAM setup and operation commands

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/cam_setup_add.json)

## Native command JSON Schema

Adds a CAM setup: one clamping of the stock. Result: setup (its id). Its reference: model\_reference \{"command": "cam\_setup\_add"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "cam_setup_add" ` | Yes |  |  |
| ` library ` | ` string ` | No | The stock\_material is that library's item, copied into the design (or its copy reused) in the same undo step | enum: ` ["base", "user", "project"] ` |
| ` project ` | ` string ` | No | The project library's folder |  |
| ` setup ` | ` object ` | No | The setup's fields; left out: every default; each field optional, those given are set (model\_reference \{"section": "CAM: setups, operations and machines"\}) |  |


### Structure: ` setup `

- ` bodies ` — ` array<not specified> `: The bodies it machines: a body id ("F2.b0") or \{"body", "occurrence"\}; empty: every body but the stock body and the fixtures
- ` clamp_height ` — ` number \| string \| null `: Mill only: the Clamp Height, a work Z every move across that is not a cut goes at or above (clamps and screws that are not modeled); a number or an expression; null clears it; none by default
- ` dialect ` — ` string \| null `: The post-processor's dialect instead of the machine's; null clears it
- ` fixtures ` — ` array<not specified> `: The bodies that hold the stock (a vise, clamps, a plate), each as in bodies; never machined, and cam\_generate and cam\_playback tell where the cutter, shank, holder or spindle runs into one; \[\] clears them; not on a lathe
- ` machine ` — ` string \| null `: One of the design's machines by its id; null clears it; default the design's only machine
- ` manual_code ` — ` array ` of (` object `): A mill setup's manual G-code blocks, all of them (a lathe setup's are lathe.manual\_code); \[\] clears them; maxItems: ` 64 `
    - ` Array item ` — ` object `
        - ` after ` — ` integer `: The operation's id it follows; left out: the program's start
        - ` name ` — ` string `
        - ` text ` — ` string ` (required in this object): Its lines (at most 500)
- ` name ` — ` string `: Its name; default Setup \<n\>
- ` patterns ` — ` array ` of (` object `): Toolpath patterns (PT1, mill setups): runs of the setup's operations (standing together in its list) cut again at more places; all of them, \[\] clears them; maxItems: ` 100 `
    - ` Array item ` — ` object `
        - ` kind ` — ` object `: \{"type": "linear", "direction": \[x, y\] (work XY, default \[1, 0\]), "count" (default 2), "spacing" (left out: the stock along the direction + 10 mm)\}, \{"type": "grid", the same and "direction2" (default \[0, 1\]), "count2", "spacing2"\} or copies round an axis along the work Z \{"type": "circular", "axis", "count", "angle" (default 360, spread over it as a circular pattern), "rotate\_copies" (default true: each copy turned about the axis; false: only moved)\}. A direction may be picked in the design instead: \{"at": reference to a straight edge, sketch line, axis, plane or flat face (its normal), "occurrence", "flip"\}; an axis is \{"at": reference to a round edge, cylinder's face, axis or point, "occurrence"\} or \[x, y\] in the work. Counts, spacings and the angle are numbers or expressions
        - ` name ` — ` string `
        - ` operations ` — ` array ` of (` integer `) (required in this object): The operations' ids
            - ` Array item ` — ` integer `
        - ` order ` — ` string `: by\_operation (default): each operation on every copy before the next; preserve\_order: every operation on one copy before the next copy; by\_tool: as by\_operation, the operations sorted by tool first (as cam\_setup\_sort\_by\_tool, never one ahead of what it depends on); enum: ` ["by_operation", "preserve_order", "by_tool"] `
        - ` skipped ` — ` array ` of (` integer `): Copy numbers left out (1: the operations as they are); one past the last copy has no effect
            - ` Array item ` — ` integer `
        - ` suppressed ` — ` boolean `
        - ` work_offsets ` — ` boolean `: A work offset per copy (G55 for copy 2 of a setup in G54 ...) instead of shifted moves; not with copies that are turned
- ` placement ` — ` array \| null `: Where the work zero is in machine coordinates \[x, y, z\] (mm), for the machine check; null clears it; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` post ` — ` object `: The post settings (units: "millimetres" or "inches", canned\_cycles, comments, preload\_next\_tool, ...)
- ` probe_work_zero ` — ` boolean `: Probe the work zero before cutting
- ` safe_height ` — ` number \| string `: The safe height above the stock; default 15 mm: a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units ("0.25 in", "thickness + 1")
- ` stock ` — ` object `: \{"kind": "around\_bodies", "side", "top", "bottom"\} (margins), on a mill \{"kind": "fixed", "x", "y", "z", "top"\} (a box) or \{"kind": "round", "diameter", "length", "axis": "x", "y" or "z" (upright), "top"\} (a round bar), or \{"kind": "body", "body", "occurrence"\}
- ` stock_material ` — ` object \| string \| null `: What the stock is made of: \{"from": "body"\} (the Stock Body's material, else the setup's bodies' when they all have the same one; it follows them; a new setup's default) or \{"material": "\<id\>"\} (a material of the design or a built-in one, or with library that library's item). The operations' empty speeds take their tool's row for what it cuts like; null: not given. A cutting group's word ("steel\_1040", "steel\_4140", "stainless\_304", "stainless\_316", "aluminium\_6061", "aluminium\_7075", "brass\_c360", "copper\_c110", "plastic", "softwood", "hardwood", "mdf", "plywood", "titanium\_6al4v", "cast\_iron\_gray") means the built-in material of that group
    - ` from ` — ` string `: enum: ` ["body"] `
    - ` material ` — ` string `
- ` visible ` — ` boolean `: Its toolpaths shown (the Browser's eye); default true
- ` wcs ` — ` object `: The work coordinates: origin (\{"kind": "stock", "corner"\} or \{"kind": "point", "at"\}), z (a face, plane or axis reference), x (an axis reference), z\_occurrence, x\_occurrence; on a mill orientation (z\_and\_x, the default; z\_and\_y; x\_and\_y: the two axes given, the third follows), y (an axis reference), y\_occurrence, flip\_x, flip\_y, flip\_z (a given axis turned the other way, the axis that follows with it)
- ` work_offset ` — ` integer `: The work offset, 1-6 (G54-G59); default 1; minimum: ` 1 `; maximum: ` 6 `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "cam_setup_add",
    "setup": {
      "name": "Top",
      "safe_height": 10
    }
  },
  {
    "cmd": "cam_setup_add"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a CAM setup: one clamping of the stock. Result: setup (its id). Its reference: model_reference {\"command\": \"cam_setup_add\"}.",
  "examples": [
    {
      "cmd": "cam_setup_add",
      "setup": {
        "name": "Top",
        "safe_height": 10
      }
    },
    {
      "cmd": "cam_setup_add"
    }
  ],
  "properties": {
    "cmd": {
      "const": "cam_setup_add"
    },
    "library": {
      "description": "The stock_material is that library's item, copied into the design (or its copy reused) in the same undo step",
      "enum": [
        "base",
        "user",
        "project"
      ],
      "type": "string"
    },
    "project": {
      "description": "The project library's folder",
      "type": "string"
    },
    "setup": {
      "additionalProperties": false,
      "description": "The setup's fields; left out: every default; each field optional, those given are set (model_reference {\"section\": \"CAM: setups, operations and machines\"})",
      "properties": {
        "bodies": {
          "description": "The bodies it machines: a body id (\"F2.b0\") or {\"body\", \"occurrence\"}; empty: every body but the stock body and the fixtures",
          "type": "array"
        },
        "clamp_height": {
          "description": "Mill only: the Clamp Height, a work Z every move across that is not a cut goes at or above (clamps and screws that are not modeled); a number or an expression; null clears it; none by default",
          "type": [
            "number",
            "string",
            "null"
          ]
        },
        "dialect": {
          "description": "The post-processor's dialect instead of the machine's; null clears it",
          "type": [
            "string",
            "null"
          ]
        },
        "fixtures": {
          "description": "The bodies that hold the stock (a vise, clamps, a plate), each as in bodies; never machined, and cam_generate and cam_playback tell where the cutter, shank, holder or spindle runs into one; [] clears them; not on a lathe",
          "type": "array"
        },
        "machine": {
          "description": "One of the design's machines by its id; null clears it; default the design's only machine",
          "type": [
            "string",
            "null"
          ]
        },
        "manual_code": {
          "description": "A mill setup's manual G-code blocks, all of them (a lathe setup's are lathe.manual_code); [] clears them",
          "items": {
            "additionalProperties": false,
            "properties": {
              "after": {
                "description": "The operation's id it follows; left out: the program's start",
                "type": "integer"
              },
              "name": {
                "type": "string"
              },
              "text": {
                "description": "Its lines (at most 500)",
                "type": "string"
              }
            },
            "required": [
              "text"
            ],
            "type": "object"
          },
          "maxItems": 64,
          "type": "array"
        },
        "name": {
          "description": "Its name; default Setup <n>",
          "type": "string"
        },
        "patterns": {
          "description": "Toolpath patterns (PT1, mill setups): runs of the setup's operations (standing together in its list) cut again at more places; all of them, [] clears them",
          "items": {
            "properties": {
              "kind": {
                "description": "{\"type\": \"linear\", \"direction\": [x, y] (work XY, default [1, 0]), \"count\" (default 2), \"spacing\" (left out: the stock along the direction + 10 mm)}, {\"type\": \"grid\", the same and \"direction2\" (default [0, 1]), \"count2\", \"spacing2\"} or copies round an axis along the work Z {\"type\": \"circular\", \"axis\", \"count\", \"angle\" (default 360, spread over it as a circular pattern), \"rotate_copies\" (default true: each copy turned about the axis; false: only moved)}. A direction may be picked in the design instead: {\"at\": reference to a straight edge, sketch line, axis, plane or flat face (its normal), \"occurrence\", \"flip\"}; an axis is {\"at\": reference to a round edge, cylinder's face, axis or point, \"occurrence\"} or [x, y] in the work. Counts, spacings and the angle are numbers or expressions",
                "type": "object"
              },
              "name": {
                "type": "string"
              },
              "operations": {
                "description": "The operations' ids",
                "items": {
                  "type": "integer"
                },
                "type": "array"
              },
              "order": {
                "description": "by_operation (default): each operation on every copy before the next; preserve_order: every operation on one copy before the next copy; by_tool: as by_operation, the operations sorted by tool first (as cam_setup_sort_by_tool, never one ahead of what it depends on)",
                "enum": [
                  "by_operation",
                  "preserve_order",
                  "by_tool"
                ],
                "type": "string"
              },
              "skipped": {
                "description": "Copy numbers left out (1: the operations as they are); one past the last copy has no effect",
                "items": {
                  "type": "integer"
                },
                "type": "array"
              },
              "suppressed": {
                "type": "boolean"
              },
              "work_offsets": {
                "description": "A work offset per copy (G55 for copy 2 of a setup in G54 ...) instead of shifted moves; not with copies that are turned",
                "type": "boolean"
              }
            },
            "required": [
              "operations"
            ],
            "type": "object"
          },
          "maxItems": 100,
          "type": "array"
        },
        "placement": {
          "description": "Where the work zero is in machine coordinates [x, y, z] (mm), for the machine check; null clears it",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "post": {
          "description": "The post settings (units: \"millimetres\" or \"inches\", canned_cycles, comments, preload_next_tool, ...)",
          "type": "object"
        },
        "probe_work_zero": {
          "description": "Probe the work zero before cutting",
          "type": "boolean"
        },
        "safe_height": {
          "description": "The safe height above the stock; default 15 mm: a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units (\"0.25 in\", \"thickness + 1\")",
          "type": [
            "number",
            "string"
          ]
        },
        "stock": {
          "description": "{\"kind\": \"around_bodies\", \"side\", \"top\", \"bottom\"} (margins), on a mill {\"kind\": \"fixed\", \"x\", \"y\", \"z\", \"top\"} (a box) or {\"kind\": \"round\", \"diameter\", \"length\", \"axis\": \"x\", \"y\" or \"z\" (upright), \"top\"} (a round bar), or {\"kind\": \"body\", \"body\", \"occurrence\"}",
          "type": "object"
        },
        "stock_material": {
          "additionalProperties": false,
          "description": "What the stock is made of: {\"from\": \"body\"} (the Stock Body's material, else the setup's bodies' when they all have the same one; it follows them; a new setup's default) or {\"material\": \"<id>\"} (a material of the design or a built-in one, or with library that library's item). The operations' empty speeds take their tool's row for what it cuts like; null: not given. A cutting group's word (\"steel_1040\", \"steel_4140\", \"stainless_304\", \"stainless_316\", \"aluminium_6061\", \"aluminium_7075\", \"brass_c360\", \"copper_c110\", \"plastic\", \"softwood\", \"hardwood\", \"mdf\", \"plywood\", \"titanium_6al4v\", \"cast_iron_gray\") means the built-in material of that group",
          "properties": {
            "from": {
              "enum": [
                "body"
              ],
              "type": "string"
            },
            "material": {
              "type": "string"
            }
          },
          "type": [
            "object",
            "string",
            "null"
          ]
        },
        "visible": {
          "description": "Its toolpaths shown (the Browser's eye); default true",
          "type": "boolean"
        },
        "wcs": {
          "description": "The work coordinates: origin ({\"kind\": \"stock\", \"corner\"} or {\"kind\": \"point\", \"at\"}), z (a face, plane or axis reference), x (an axis reference), z_occurrence, x_occurrence; on a mill orientation (z_and_x, the default; z_and_y; x_and_y: the two axes given, the third follows), y (an axis reference), y_occurrence, flip_x, flip_y, flip_z (a given axis turned the other way, the axis that follows with it)",
          "type": "object"
        },
        "work_offset": {
          "description": "The work offset, 1-6 (G54-G59); default 1",
          "maximum": 6,
          "minimum": 1,
          "type": "integer"
        }
      },
      "type": "object"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "cam_setup_add",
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
| `cam_setup_add` | `setup`: `{name, bodies, stock, wcs, work_offset (1-6: G54-G59), safe_height, machine, dialect, post, probe_work_zero, notes (for the operator: on the setup sheet and as comments after the setup's name in a milling program; "" clears them), placement, visible, patterns}`, each optional (`Setup <n>`, the design's only machine, 15 mm above the stock, shown); a lathe setup's own fields in [CAM: turning on a lathe](#cam-turning-on-a-lathe) | `{"setup": id}`; undo `Add CAM Setup`. Refused: an unknown machine, a body not at the marker, a reference or value that does not resolve, an occurrence that is gone or missing (a component placed twice) |

### CAM: setups, operations and machines > Values, ids and messages

- **Program units:** the program is written in millimetres or inches by
  the setup's `post.units` (`millimetres`, `inches`). The choice is
  recorded: `post.units` is stored in the file and reported by
  `cam_setups` (and `cam_operations`' setup) only when it was given to
  `cam_setup_add` or `cam_setup_edit`; a design file that has it reads it
  as chosen. A setup without it posts in millimetres. `cam_setup_edit`
  without `post` keeps the choice; a `post` given again replaces all the
  post settings, so one without `units` leaves none chosen. The
  application's New Setup copies the last setup's units only when they
  were chosen, else it starts from the design's length unit
  (app/COMMANDS.md, "New Setup like the last setup's chosen Program
  Units").

  ```json
  {"cmd": "cam_setup_add", "setup": {"machine": "mill"}}
  {"query": "cam_setups"}
  → {"setups": [{"id": 1, "post": {"arcs": true, "arc_tolerance": 0.01, …}, …}], …}
  {"cmd": "cam_setup_edit", "setup": 1, "changes": {"post": {"units": "millimetres"}}}
  {"query": "cam_setups"}
  → {"setups": [{"id": 1, "post": {"units": "millimetres", "arcs": true, …}, …}], …}
  ```

  Code: `SetupPost` in `core/model/src/cam/setup_post.rs`
  (`CamSetup::post`, `CamSetupInput::post`). Test:
  `core/model-tests/cam/src/program_units_5152_tests.rs`.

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

### CAM: posts, machines and tool libraries > CAM: the next tool selected ahead

A milling setup's post settings (`cam_setup_add`, `cam_setup_edit`:
`post`) take `preload_next_tool` (a boolean; left out: the dialect's
default, and left out of the saved setup until given). With it on, a tool
change by the machine's controller (`tool_changer` `controller`) is
followed, after the tool length offset when one is written, by the next
different tool of the program in the posted order, its T word on a line of
its own, so that a carousel gets it ready while this tool cuts:

```
T1 M6
G43 H1
T2
```

- Programs of tools 1, 1 and 2: `T2` after the first change, none after
  the last change (no different tool follows), nothing at the repeated
  tool; programs 1, 2, 2, 1: `T2` after the first change, `T1` after the
  second.

- Never at a manual change (`manual`, or no machine) nor where the
  program's macro loads the tools (`macro`), even with the setting on.

- On by default for LinuxCNC (milling). The other milling dialects have no
  such command: `false` changes nothing, `true` is refused in words ("Mach3
  has no command for selecting the next tool ahead of its change."). The
  turning posts do not read it.

- A post of your own writes its `preload` lines ([CAM: posts of your
  own](#cam-posts-of-your-own)).

## CAM: points profiles for turning

The profiles are `lathe.profiles` of `cam_setup_add` and `cam_setup_edit`
(the whole list, as `lathe` is set):

```json
{"lathe": {"stock_diameter": 44, "stock_length": 30, "profiles": [
  {"id": 1, "name": "Step", "points": [
    {"x": 36, "z": 0},
    {"x": 36, "z": -6},
    {"x": 40, "angle": "90 deg", "corner": 1, "chamfer": true},
    {"z": -10, "angle": 180}]}]}}
```

- `id`: unique in the setup, the number operations name; `name`: shown in
  the Geometry choice. Both are kept as given through a save.

- `points`: the rows ([Points profile rows](#points-profile-rows)).

- `visible` (optional, default true; written only when false): the
  profile's eye in the Browser: it is drawn in the view while its setup is
  shown. It is display state, like a setup's `visible`: changing it puts
  no toolpath out of date.

  ```json
  {"id": 1, "name": "Pin", "points": [...], "visible": false}
  ```

- At most 64 profiles a setup, 500 rows a profile, a name each, their ids
  apart. Two profiles of one id are refused in words: "Two points profiles
  of a setup have one id."; a file that has them opens without its CAM,
  saying so (as for two operations of one id).

### CAM: points profiles for turning > A lathe setup without bodies

A setup with no bodies (none picked and none in the design) turns its bar
alone, everything given explicitly, and carries a whole job on an empty
design: `cam_setup_add` with `stock` `{"kind": "around_bodies", "top":
1}` and `lathe` `{"stock_diameter": 30, "stock_length": 60, "profiles":
[...]}`, then Turn Facing, and Turn Roughing and Turn Finishing with
`turning.profile`; `cam_generate`, `cam_post` and `cam_simulate` as for a
modeled part.

### CAM: manual G-code > Manual G-code in a lathe setup

- **In the setup:** `lathe.manual_code`, a list (at most 64) of `{"name"
  ("Manual G-code"), "after" (an operation's id; left out: the program's
  start), "text" (its lines, at most 500 besides blank ones)}`, set with
  `cam_setup_add` and `cam_setup_edit` (`changes.lathe`, which replaces
  the lathe values as a whole) and kept in the design file. Refused: a
  block without code ("The manual G-code Bar pull has no code."), one
  after an operation the setup does not have ("The manual G-code Bar pull
  follows an operation the setup does not have.").

## CAM: the stock is a material of the design

A setup's `stock_material` (`cam_setup_add`, `cam_setup_edit`,
`cam_setup_work`) is one of

Example: a setup of the body's material, then stock of another alloy on
purpose:

```json
[
  {"cmd": "set_body_material", "uid": "F1.b0", "material": "aluminum"},
  {"cmd": "cam_setup_add", "setup": {"machine": "mill"}},
  {"cmd": "cam_setup_edit", "setup": 1, "changes": {"stock_material": {"material": "aluminum_7075"}}}
]
```
