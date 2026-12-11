{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "cam_setup_add",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/cam_setup_add.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/cam_setup_add.json)

CAM: setups, operations and machines

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/cam_setup_add.json)

## Native command JSON Schema

Adds a CAM setup: one clamping of the stock. Result: setup (its id). Its reference: model\_reference \{"command": "cam\_setup\_add"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "cam_setup_add" ` | Yes |  |  |
| ` setup ` | ` object ` | No | The setup's fields; left out: every default; each field optional, those given are set (model\_reference \{"section": "CAM: setups, operations and machines"\}) |  |


### Structure: ` setup `

- ` bodies ` — ` array<not specified> `: The bodies it machines: a body id ("F2.b0") or \{"body", "occurrence"\}; empty: every body but the stock body
- ` dialect ` — ` string \| null `: The post-processor's dialect instead of the machine's; null clears it
- ` machine ` — ` string \| null `: One of the design's machines by its id; null clears it; default the design's only machine
- ` name ` — ` string `: Its name; default Setup \<n\>
- ` placement ` — ` array \| null `: Where the work zero is in machine coordinates \[x, y, z\] (mm), for the machine check; null clears it; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` post ` — ` object `: The post settings (units: millimetres or inches, canned\_cycles, comments, preload\_next\_tool, ...)
- ` probe_work_zero ` — ` boolean `: Probe the work zero before cutting
- ` safe_height ` — ` number \| string `: The safe height above the stock; default 15 mm: a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units ("0.25 in", "thickness + 1")
- ` stock ` — ` object `: \{"kind": "around\_bodies", "side", "top", "bottom"\} (margins) or \{"kind": "body", "body", "occurrence"\}
- ` stock_material ` — ` string \| null `: What the stock is made of: the operations' empty speeds take their tool's cutting\_data row for it; null clears it; enum: ` ["steel_1040", "steel_4140", "stainless_304", "stainless_316", "aluminium_6061", "aluminium_7075", "plastic", "softwood", "hardwood", "mdf", "plywood", null] `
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
    "setup": {
      "additionalProperties": false,
      "description": "The setup's fields; left out: every default; each field optional, those given are set (model_reference {\"section\": \"CAM: setups, operations and machines\"})",
      "properties": {
        "bodies": {
          "description": "The bodies it machines: a body id (\"F2.b0\") or {\"body\", \"occurrence\"}; empty: every body but the stock body",
          "type": "array"
        },
        "dialect": {
          "description": "The post-processor's dialect instead of the machine's; null clears it",
          "type": [
            "string",
            "null"
          ]
        },
        "machine": {
          "description": "One of the design's machines by its id; null clears it; default the design's only machine",
          "type": [
            "string",
            "null"
          ]
        },
        "name": {
          "description": "Its name; default Setup <n>",
          "type": "string"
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
          "description": "The post settings (units: millimetres or inches, canned_cycles, comments, preload_next_tool, ...)",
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
          "description": "{\"kind\": \"around_bodies\", \"side\", \"top\", \"bottom\"} (margins) or {\"kind\": \"body\", \"body\", \"occurrence\"}",
          "type": "object"
        },
        "stock_material": {
          "description": "What the stock is made of: the operations' empty speeds take their tool's cutting_data row for it; null clears it",
          "enum": [
            "steel_1040",
            "steel_4140",
            "stainless_304",
            "stainless_316",
            "aluminium_6061",
            "aluminium_7075",
            "plastic",
            "softwood",
            "hardwood",
            "mdf",
            "plywood",
            null
          ],
          "type": [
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
| `cam_setup_add` | `setup`: `{name, bodies, stock, wcs, work_offset (1-6: G54-G59), safe_height, machine, dialect, post, probe_work_zero, placement, visible}`, each optional (`Setup <n>`, the design's only machine, 15 mm above the stock, shown) | `{"setup": id}`; undo `Add CAM Setup`. Refused: an unknown machine, a body not at the marker, a reference or value that does not resolve, an occurrence that is gone or missing (a component placed twice) |

## CAM: manual G-code in a lathe setup

- **In the setup:** `lathe.manual_code`, a list (at most 64) of `{"name"
  ("Manual G-code"), "after" (an operation's id; left out: the program's
  start), "text" (its lines, at most 500 besides blank ones)}`, set with
  `cam_setup_add` and `cam_setup_edit` (`changes.lathe`, which replaces the
  lathe values as a whole) and kept in the design file. Refused: a block
  without code ("The manual G-code Bar pull has no code."), one after an
  operation the setup does not have ("The manual G-code Bar pull follows
  an operation the setup does not have."). `cam_operation_delete`, and
  `cam_operation_move` into another setup, leave the operation's blocks
  after the operation before it (left out when it was the first); a move
  within the setup takes them along. A suppressed operation's blocks stay
  where it would be.

## CAM: Points profiles for turning

**The profiles** are `lathe.profiles` of `cam_setup_add` and
`cam_setup_edit` (the whole list, as `lathe` is set):

```json
{"lathe": {"stock_diameter": 44, "stock_length": 30, "profiles": [
  {"id": 1, "name": "Step", "points": [
    {"x": 36, "z": 0},
    {"x": 36, "z": -6},
    {"x": 40, "angle": "90 deg", "corner": 1, "chamfer": true},
    {"z": -10, "angle": 180}]}]}}
```

- `id`: unique in the setup, the number operations name; `name`: shown
  in the Geometry choice. Both are kept as given through a save.

- Each row is a point the contour runs through in order, with straight
  lines: `x` a diameter, `z` from the work zero (minus towards the
  chuck). A row may leave out `x` or `z` and give `angle`, the angle of
  the line from the row before (degrees from +Z, counterclockwise with X
  up: 180 along the axis towards the chuck, 90 straight out, 270
  straight in): the missing coordinate is where that line meets the one
  given. The first row gives both. An angle given with both coordinates
  must be the line's own (within 0.01 degrees).

- `corner`: a radius at that row's point, tangent to both lines; with
  `chamfer` true a chamfer, that far back along both lines. The first
  and last rows have none.

- Every value is the design's: a number (millimetres, degrees) or an
  expression with units and parameters (`"d"`, `"-6 mm"`, `"90 deg"`),
  kept as typed; a parameter a profile uses is not deleted and follows
  its new name.

- At most 64 profiles a setup, 500 rows a profile, a name each, their
  ids apart. Two profiles of one id are refused in words: "Two points
  profiles of a setup have one id."; a file that has them opens without
  its CAM, saying so (as for two operations of one id).

## CAM: A lathe job without a model end to end

The setup without bodies of [Points profiles for
turning](#cam-points-profiles-for-turning-mitcad2766) carries a whole job
on an empty design (GitHub mitcad/Mitcad#853): `cam_setup_add` with
`stock` `{"kind": "around_bodies", "top": 1}` and `lathe`
`{"stock_diameter": 30, "stock_length": 60, "profiles": [...]}`, then
Turn Facing, and Turn Roughing and Turn Finishing with `turning.profile`;
`cam_generate`, `cam_post` and `cam_simulate` as for a modeled part.

## CAM: the next tool selected ahead of its change

A milling setup's post settings (`cam_setup_add`, `cam_setup_edit`:
`post`) take `preload_next_tool` (a boolean; left out: the dialect's
default, and left out of the saved setup until given). With it on, a
tool change by the machine's controller (`tool_changer` `controller`)
is followed, after the tool length offset when one is written, by the
next different tool of the program in the posted order, its T word on a
line of its own, so that a carousel gets it ready while this tool cuts:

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

- On by default for LinuxCNC (milling). The other milling dialects have
  no such command: `false` changes nothing, `true` is refused in words
  ("Mach3 has no command for selecting the next tool ahead of its
  change."). The turning posts do not read it.

- A post of your own (`cam_my_post_template`, `cam_my_post_put`): a
  milling post's `preload` lines (`{tool}`, `{name}`, `{name_q}`,
  `{length}`, `{diameter}` of the next tool; left out of the post when
  empty). A new copy of LinuxCNC has `["T{tool}"]` and writes as the
  dialect; the other copies and LinuxCNC copies saved before have none,
  write what they wrote and refuse `true` ("This post has no command for
  selecting the next tool ahead of its change."). The post editor's
  *Next tool* row (`camMyPostPreload`) edits it.

## CAM: setups, operations and machines

| Query | Fields | Result |
|---|---|---|
| `cam_setups` | | `setups`: each setup's fields (`visible` always) with `operations` (each with its `state`), `work` (`{origin, x, y, z}` in model coordinates, `stock_min`, `stock_max`, `bodies_top`, `safe_z` in work coordinates; or `{error}`), `effective_dialect` and, when the setup cannot be computed, its own `error` (its work's, or no machine while it has an operation to compute; mitcad#2891); `machines`: `[{id, name, controller, tools}]` |
| `cam_setup_work` | `setup` (id or name; a new setup when left out), `changes` (the fields of `cam_setup_add` / `cam_setup_edit`) | `work`: the work that setup would have with those fields, as `cam_setups` gives it (`{error}` where a setup kept with them cannot be machined: a bar shorter than the part, no spindle axis), or `{error, refused: true}` with the reason the fields would be refused; the design is unchanged (the setup panel draws its work zero from it and warns with the `error`, mitcad#2837) |
| `cam_operations` | `setup` | `{setup, operations}` as above |
| `cam_toolpaths` | `setup`, `operations` (ids; all when left out) | `{setup, work, operations: [{id, name, state, toolpath: {moves: [{kind: rapid \| line \| arc, to, feed, center, ccw}]}, tool, spindle_rpm, cut_length, duration, bounds, error}], findings, spatial_checks_skipped}`: computed now, in work coordinates (`work` places them in the model); `findings` the machine check's (`{message, operation, at}`) when every operation computed |
| `cam_post` | `setup`, `dialect`, `units` (`millimetres`, `inches`), `operations` (ids of the setup's operations; all when left out, mitcad#2806: [Post Process of some of a setup's operations](commands.md#cam-post-process-of-some-of-a-setups-operations-mitcad2806)) | `{text, extension, dialect, label, units}`: the setup's G-code, starting (after a tape mark) with four comment lines saying that MitCad CAM is highly experimental and the code is to be checked in a simulator and run with care before cutting, written even when comments are off. Refused while an operation fails or the setup has no machine, or when MitCad does not write for the dialect (the setup's, else its machine's controller): "MitCad does not write G-code for that controller." ("lathe G-code" on a lathe) |
| `cam_points_path` | `setup` (a lathe setup), `points` (a points profile's rows, as `lathe.profiles` keeps them) | `{work, toolpath: {moves}}`: the contour the rows make, as Points Profile draws it while its panel is open: a rapid to the first point, then lines and arcs along the rows with their corners, in work coordinates (`work` as `cam_setups` gives it); `{error}` in words when the rows cannot be made ("The first point needs both X and Z."). The design is unchanged. Refused for a setup not on a lathe |
| `cam_machines` | | `machines`: each with its `tools` and `used_by` (setup ids) |
| `cam_dialects` | | `dialects`: `[{id, label, extension}]` |
| `cam_library` | `project` | `machines`: `[{library, id, name, controller, version, tools, path, in_design}]`, `folders`, `problems` |
