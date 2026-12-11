{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "cam_setup_edit",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/cam_setup_edit.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/cam_setup_edit.json)

CAM: setups, operations and machines

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/cam_setup_edit.json)

## Native command JSON Schema

Changes a CAM setup's fields; \{"visible"\} alone shows or hides its toolpaths. Its reference: model\_reference \{"command": "cam\_setup\_edit"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changes ` | ` object ` | Yes | The fields to set; each field optional, those given are set (model\_reference \{"section": "CAM: setups, operations and machines"\}) |  |
| ` cmd ` | ` "cam_setup_edit" ` | Yes |  |  |
| ` setup ` | ` integer \| string ` | Yes | The setup: its id (a number) or its name |  |


### Structure: ` changes `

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
    "changes": {
      "dialect": null,
      "work_offset": 2
    },
    "cmd": "cam_setup_edit",
    "setup": 1
  },
  {
    "changes": {
      "visible": false
    },
    "cmd": "cam_setup_edit",
    "setup": "Top"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes a CAM setup's fields; {\"visible\"} alone shows or hides its toolpaths. Its reference: model_reference {\"command\": \"cam_setup_edit\"}.",
  "examples": [
    {
      "changes": {
        "dialect": null,
        "work_offset": 2
      },
      "cmd": "cam_setup_edit",
      "setup": 1
    },
    {
      "changes": {
        "visible": false
      },
      "cmd": "cam_setup_edit",
      "setup": "Top"
    }
  ],
  "properties": {
    "changes": {
      "additionalProperties": false,
      "description": "The fields to set; each field optional, those given are set (model_reference {\"section\": \"CAM: setups, operations and machines\"})",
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
    },
    "cmd": {
      "const": "cam_setup_edit"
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
    "changes"
  ],
  "title": "cam_setup_edit",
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
| `cam_setup_edit` | `setup` (id or name), `changes` (the fields of `cam_setup_add`; `machine`, `dialect` and `placement` null to clear) | `{}`; undo `Edit CAM Setup`; `{"visible"}` alone: undo `Hide <setup>` / `Show <setup>`, none when unchanged. Refused: a `dialect` set to one MitCad does not write for ("MitCad does not write G-code for that controller."); one the design file had (another build's) stays through other changes and `cam_post` refuses it (mitcad#2531) |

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

## Reverse Z on a lathe setup

```json
{"cmd": "cam_setup_edit", "setup": 2, "changes": {
  "lathe": {"program_number": 2002, "reverse_z": true}}}
```

The direction is decided where the setup's frame is built
(`Document::turn_frame`), before anything is derived from it, so:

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

## CAM: Points profiles deleted

A lathe setup's points profile
([Points profiles edited, copied and shown](#cam-points-profiles-edited-copied-and-shown-mitcad2767))
is deleted by a `cam_setup_edit` whose `lathe` leaves it out of
`profiles` (GitHub mitcad/Mitcad#850). The application's Browser writes
that edit for its Delete (`app/COMMANDS.md`).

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

- **Eye** (`visible`, default true; the file writes it only when false):
  the setup's toolpaths drawn in the view, the Browser's eye, kept in the
  design. `cam_setup_edit` with `{"visible"}` alone is one undo step
  named as a body's eye (`Hide Setup 1`, `Show Setup 1`), checks nothing
  else and marks no toolpath out of date; `cam_setups` reports it on
  every setup.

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
