{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_generate",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/cam_generate.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/cam_generate.json)

CAM: setups, operations and machines \> CAM setup and operation commands

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/cam_generate.json)

## Native command JSON Schema

Computes the toolpaths of a setup (every setup when left out) and records each operation's fingerprint. Result: setups (each with its operations' state, cut\_length, duration, moves and error, resolved\_bottom and bottom\_source for milling contours and drilling, optional warnings, and the machine check's findings). Its reference: model\_reference \{"command": "cam\_generate"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "cam_generate" ` | Yes |  |  |
| ` operations ` | ` array ` of (` integer `) | No | Only these operations of one milling setup (their ids), each with every earlier operation of it; the later ones are not computed. Refused on a lathe setup or with an unknown operation | minItems: ` 1 ` |
| ` setup ` | ` integer \| string ` | No | The setup; every setup when left out, the one the operations are in when they are given: its id (a number) or its name |  |


### Structure: ` operations `

- ` Array item ` — ` integer `: minimum: ` 0 `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "cam_generate"
  },
  {
    "cmd": "cam_generate",
    "setup": 1
  },
  {
    "cmd": "cam_generate",
    "operations": [
      4
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Computes the toolpaths of a setup (every setup when left out) and records each operation's fingerprint. Result: setups (each with its operations' state, cut_length, duration, moves and error, resolved_bottom and bottom_source for milling contours and drilling, optional warnings, and the machine check's findings). Its reference: model_reference {\"command\": \"cam_generate\"}.",
  "examples": [
    {
      "cmd": "cam_generate"
    },
    {
      "cmd": "cam_generate",
      "setup": 1
    },
    {
      "cmd": "cam_generate",
      "operations": [
        4
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "cam_generate"
    },
    "operations": {
      "description": "Only these operations of one milling setup (their ids), each with every earlier operation of it; the later ones are not computed. Refused on a lathe setup or with an unknown operation",
      "items": {
        "minimum": 0,
        "type": "integer"
      },
      "minItems": 1,
      "type": "array"
    },
    "setup": {
      "description": "The setup; every setup when left out, the one the operations are in when they are given: its id (a number) or its name",
      "type": [
        "integer",
        "string"
      ]
    }
  },
  "required": [
    "cmd"
  ],
  "title": "cam_generate",
  "type": "object",
  "x-mitcad-restrictions": [
    "Toolpaths are not saved; the cam_toolpaths and cam_post queries compute them again.",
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
| `cam_generate` | `setup` (every setup when left out), `operations` (only these operations of one milling setup, each with every earlier operation of it, which it may follow; the later ones are not computed and go out of date where they follow them; the setup is the one they are in when left out) | `{"setups": [{id, name, operations: [{id, name, state (up_to_date, failed, suppressed), cut_length (mm), duration (minutes), moves, notes, resolved_bottom, bottom_source, warnings, error}], findings, spatial_checks_skipped, checks_partial, warnings, error}]}`; undo `Generate Toolpaths` when a fingerprint changed. A setup's `warnings`: its drills larger than their holes, left out without any. `findings`: the machine check's, then for each operation whose rapids cut the uncut stock when it runs on its own `{kind: alone, message, operation (index in the program), move, at}`, and those of a pattern's copies with `copy`; `spatial_checks_skipped` ([the machine check](#cam-posts-machines-and-tool-libraries)) on a milling setup; `checks_partial` with `operations`, or when an operation failed or the program cannot be built: the checks saw that part of the program only (Simulate and Post check it whole; [the machine check](#cam-machines-and-the-machine-check)); `error`: the setup's own (its work frame, or no machine). An operation's failure stays in `cam_setups` until its inputs change. Refused with `operations`: none named ("Name the operations to generate."), an operation not there ("There is no operation 7.", "The setup Setup 1 has no operation 7."), a lathe setup ("A lathe setup is generated whole: generate the setup.") |

### CAM: setups, operations and machines > Out of date and failed operations

- **Fingerprint:** `cam_generate` records in each operation that computes
  the fingerprint of its inputs (`generated`: its definition and its
  setup's but the setup's eye and the values as typed, its tool, the work
  frame and stock, its values as evaluated when it is computed, the
  versions of the bodies and sketches it reads and where their occurrences
  place them). Toolpaths are not saved.

- **Failed operations:** an operation that fails at `cam_generate` for
  its own reason (its tool not in the machine's tool library, nothing to
  cut, a value it cannot use) is given by `cam_setups` and
  `cam_operations` with `state` `failed` and its `error` in words, as
  long as its inputs are what they were at that Generate (its
  fingerprint). An edit or an undo that changes its inputs leaves the
  failure behind (`out_of_date` or `not_generated` again); one that brings
  them back brings it back, as Generate would fail the same way. A later
  successful Generate clears it; Generate of one setup changes only that
  setup's operations. Up to date and suppressed operations keep their
  states. The failures are runtime state of the open document (a side
  cache): not saved, not undone, not in the file. The application's
  Browser shows a failed operation's row in the error's color with
  "Generate could not compute it: …" in its tooltip, and Generate's
  message band says how many operations failed and, apart, how many
  setups could not be computed, each with the first one's reason.

- **A drill larger than its holes:** a drilling whose drill is over its
  holes' diameter, or over a tapped hole's tap drill by more than 0.1 mm,
  has a `warning` in words in `cam_setups` and `cam_operations` ("Drill 1:
  the Ø19.5 drill is over the tap drill Ø17.473 of its 1/2-14 NPT holes:
  the thread would be shallow."), whatever its state, so also in a design
  just opened; `cam_generate` gives them as the setup's `warnings`, as
  `cam_post` does. The operation is computed as it is and never changed;
  `oversize_ok` in its `kind` ends the warning. None on a lathe. The
  Browser shows the row in the warning's color with the words in its
  tooltip.

- **A setup's error:** a setup that cannot be computed at all has its own
  `error`, in `cam_setups` and in `cam_generate`'s answer alike: its
  `work`'s error (the work frame or the stock not found, a lathe's bar too
  short), or, on a setup with no machine while it has an operation that
  is not suppressed, "Choose a machine for the setup: the tools are in its
  tool library.". Generate lists its operations failed with that reason,
  but they are not marked failed in `cam_setups` (the failure is the
  setup's; the setup's `work` gives a work frame's error). The error goes
  when a machine is chosen, when every operation is suppressed or deleted,
  and with the undo of the change that took the machine away; a setup
  with no operations has none. The Browser marks the setup's row with it
  in the error's color.

### CAM: setups, operations and machines > Duplicating an operation

`cam_operation_duplicate` puts a copy of an operation right after it in
its setup (or in another setup), to change and use again:

- It is `not_generated` until the next `cam_generate`, which computes it
  from its own values.

### CAM: an operation's fields > Automatic Bottom in milling

Successful milling Contour and Drill entries in `cam_generate` and
`cam_toolpaths` include `resolved_bottom` (work Z in mm) and
`bottom_source` (`explicit`, `picked_floor`, `blind_hole`, `stock_cutout`
or `legacy_stock_bottom`). The stock-bottom rule also returns `warnings`
on that operation. Preview and posting use the same depth calculation.

#### CAM: an operation's fields > Automatic Bottom in milling > Auto Bottom of a contour on picked edges

A milling Contour with side `inside` or `outside`, every input of kind
`edges` (closed outlines or open ones), an empty `depths.bottom` and
`auto_bottom_from_selection: true` resolves its Bottom from the opening
beside the edges, the same in `cam_generate`, the toolpath queries,
`cam_auto_bottom` and `cam_operation_auto` (one function):

- The outlines are looked at in several places along each piece (one per
  5 mm, 3 to 12 a piece; the middle of each piece only when the outlines
  have more than 64 pieces). At each place a vertical line 0.05 mm to
  either side of the outline, from 0.05 mm above the edge down to below
  the stock, is crossed with every picked body, each placed by its
  occurrence in the setup's work coordinates (a placement that is not a
  rigid motion or a mirror is refused). A side is the part when it starts
  in material or meets it within 0.05 mm of the edge's height; else it is
  open, with the first material it meets as its floor, or none (through).

- One side open: its floor, which must be met at the same height 0.15 mm
  from the edge too (level; a fillet or slope at the wall's foot is
  refused), gives `picked_floor`; an opening through gives the stock's
  bottom, `stock_cutout`. The open side must be the one the contour cuts
  (inside the outline for `inside`, outside for `outside`), else "The
  opening beside the picked edges is on the other side of the contour.
  Choose the other side, or set Bottom explicitly for this selection."

- The part on both sides (the lower edge of a wall, on a floor): the
  edge's own height, `picked_floor`.

- Every place must give the same depth (within 1e-6 mm), below the cut's
  top and not below the stock's bottom; the source is `stock_cutout` when
  all places cut through, else `picked_floor`. Otherwise, and when both
  sides are open: "Auto Bottom finds no single depth under the picked
  edges. Set Bottom explicitly for this selection."

- An open outline (one edge or an open chain) has no inside: cut
  `outside`, the tool runs on its side away from the part, the opening's,
  and takes the depth there; cut `inside`, it runs on the part's side and
  is refused with the other-side message. Each outline is checked on the
  side it is cut on, a flipped one (`flipped_outlines`) on its flipped
  side; a lone outline's own side decides, so a flipped exterior is no
  cut-out.

- On the Line, faces, sketch picks and mixed picks follow the general
  rules above; an explicit Bottom, the Drill's rule and saved operations
  without `auto_bottom_from_selection` are not affected.

## CAM: 2D Chamfer

**Along a sloped edge chain.** A 2D Chamfer's `edges` inputs may chain
into an outline whose height varies along it (a wall's top edge up a
ramp): the chamfer mill runs beside it at every point at that point's
height, the chamfer as wide across the edge as asked (docs/cam.md
"Operations", "Along a sloped edge chain"). The operation's fields are
those of a level one, and `cam_generate`, `cam_toolpaths`,
`cam_simulate`, `cam_post` and `cam_contour_outlines` (the arrow at the
chain's height halfway along its longest segment) take it as they take a
level one.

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

- `optimal_load` (Optimal Load): the engagement set as a width of cut
  (mm, a value or an expression, as the other CAM lengths): the width of
  a straight cut with that arc, so `cam_generate` passes the engine
  `acos(1 - 2 optimal_load / D)` degrees for the operation's tool of
  diameter `D` (1.2 mm, 10 % of a 12 mm tool, is about 37 degrees).
  Refused not more than 0 or not less than the tool's diameter: "The
  Optimal Load must be more than 0 and less than the tool's diameter."
  (generation too, when the tool or a parameter later takes it out of
  range); with `max_engagement`: "Set the Optimal Load or the Maximum
  Engagement, not both."

## CAM: Rest Machining

Rest Machining (`{"type": "rest", "from_tool", "source"}`) cuts what
earlier cutting left (docs/cam.md, "Rest clean-up"). It has no stepover.
The kind's `source`:

- **The cut** (from earlier operations): those operations' toolpaths,
  computed as `cam_generate` computes them, are cut into the setup's stock
  on the stock simulation's height map (`cam_simulate`'s, an eighth of the
  smallest tool's diameter, this one's too); the rest cuts its pocket
  loops at each level only where its tool meets material left above the
  level within its areas (more than 0.01 mm). Its areas, depths and stock
  to leave stay its own. Nothing left: no moves.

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

### CAM: posts, machines and tool libraries > CAM: machines and the machine check

- **The milling machine check:** an assigned machine's spindle and feed
  limits are checked for computed programs. On a machine with a
  `max_feed_z` a move that goes up or down faster is a finding too, a
  ramp's or a helix's feed counted by its height over its length ("Contour 1:
  a move goes up or down faster than the machine's maximum Z feed."); in
  Simulate and Post Process it is a problem of the kind `feed`. The feeds are
  never changed for it. With the setup's optional
  `placement` (`[x, y, z]`, the machine position of work zero in mm), the
  check also covers the travel and the keep-out zones. `cam_generate` and
  `cam_toolpaths` report `spatial_checks_skipped` for milling setups: true
  when an assigned milling machine has no setup placement. The setup's
  `wcs` places the work frame in the design. An operation's own name leads
  the check's findings.

- **A failed operation:** the checks (in `cam_generate` the machine
  check, the run-alone check and the fixture check; in `cam_toolpaths` the
  machine check) run on the operations that computed, the failed one left
  out as a suppressed one is (a finding's `operation` is its index among
  the operations that computed; manual G-code after the failed one keeps
  its place), and the setup says `checks_partial: true`: `findings` cover
  that part of the program only, so no finding is no clean bill until
  every operation computes. A program that cannot be built for another
  reason (a pattern's refusal) gives `findings: []` with `checks_partial:
  true` too. A setup's own failure (its work frame, no machine) stays the
  setup's `error` without `checks_partial`; Post Process still refuses a
  program with a failed operation.

### CAM: posts, machines and tool libraries > CAM: the post gate

- **A rack changer's own moves** (`tool_changer` of `kind` `macro`): read
  back from the program as posted and checked against the setup's
  fixtures, the machine's keep-out zones and the stock, with the travel
  after each change. A contact is a problem of `kind` `tool_change` in
  `checks` and in `cam_playback`'s `problems`: `message`, `operation` (the
  one the change is for), `move` 0, `index` and `last` (its first move in
  the program), `at`, and `change` (`{step: unload | load, line}`, the line
  in the changer's list from 1, or `{step: travel}`). The checked `cam_post`
  answer and `cam_playback`'s first one then have `spatial_checks_skipped`:
  true when the setup has no `placement`, and nothing of the changer was
  checked. `tool_changes_not_checked` says why in words, for that and for a
  program with a line the check does not follow. It also says, beside the
  contacts found, before which operations some of the changer's moves were
  not checked and why, a line (`\n` between) for each reason: the program's
  first way to the rack, before it gives X and Y; the way there after manual
  G-code; a line of the changer's that homes, probes, changes the tool (T
  alone too, on RepRapFirmware, MillenniumOS and RichAuto DSP; not `T1 P0`
  on the first two, which runs no macro) or calls a subprogram. Without the field every one of the changer's moves was
  checked. None of these holds the program. With a manual or a controller's changer there are no such
  problems and neither field. `cam_generate` does not check tool changes.

### CAM: turning on a lathe > Turning operations

| Kind (`kind`) | Fields | What it does |
|---|---|---|
| `{"type": "turn_face"}` | `depth_of_cut` (Z per pass), feed 0.2 mm/rev; `limit_x` | The front from the stock's face to the part's, from outside the stock to the centre (or into the stock's bore, or to `limit_x` and out along the face) |
| `{"type": "turn_rough", "side": "outside" \| "inside", "plunge"}` | `depth_of_cut` (2 mm or the insert's), `stock_to_leave` 0.2 (`stock_to_leave_z` half of it), feed 0.25; `plunge` `"none"` when left out | Passes along Z, backing off at 45 degrees, then once along the contour; grooves are bridged (left to grooving), a wall leaning back taken as a shoulder; the cycle G71. `plunge` (`"none"`, `"tool"`, `"free"`): into undercuts pocket by pocket, written as moves ([Turn Roughing into undercuts](#turn-roughing-into-undercuts)) |
| `{"type": "turn_finish", "side", "plunge"}` | feed 0.1; `plunge` `"none"` when left out | Once along the contour; G70 over the blocks of an earlier roughing of the same contour. `plunge` (`"none"`, `"tool"`, `"free"`): into undercuts ([Turn Finishing into undercuts](#turn-finishing-into-undercuts)), deeper than the insert cuts after a roughing that leaves less ([Turn Roughing into undercuts](#turn-roughing-into-undercuts)) |
| `{"type": "turn_drill", "cycle", "depth", "tip", "peck"}` | `depth` from the part's face; left out, for the part's own bore: through it, 2 mm past the part's back, or the tip at the bottom of a blind one; `tip` true: the tip gets to the depth, false (left out): the full diameter does, the point deeper; `peck` `"none"`, `"chip_break"` or `"full_retract"`, left out: `"full_retract"` for a twist drill deeper than 3 times its diameter, else `"none"`; `turning.peck` the depth of a peck (the drill's diameter) | A hole on the spindle's axis, the part turning at a constant speed (`G97`), the drill at X0 in a holder that stands still: a drill, a spot drill, a countersink or a reamer, on a lathe without live tools too. Written as plain moves. A note (`cam_generate`'s `notes`, `cam_post`'s `warnings`) says a spindle that turns counterclockwise and a drill that comes out behind the stock, inside the chuck. `turn_rough` and `turn_finish` inside after it start in its hole when the stock has no bore, and are refused when its full diameter is not deep enough |
| `{"type": "turn_drill", "cycle": "tapping", "depth"}` | `cycle` left out: `"tapping"` with a tap, else `"drilling"`; `depth` from the part's face to the tap's end, left out only for a bore through the part (2 mm past its back); the pitch and the hand are the tap's, `cutting.spindle_rpm` the speed (6 m/min at the tap's diameter); no feed, no pecks | A thread tapped in the hole on the spindle's axis, the part turning at a constant speed, the right way for the tap's hand. Written by the LinuxCNC turning dialects as one `G33.1 Z K`, refused in words by the others: a tap is never written as plain moves. Without a drilling, a boring or the stock's own bore before it, or after a hole too narrow or not deep enough, `cam_generate` has a finding (`"kind": "hole"`) and `cam_post` a `warnings` entry; it is generated and written all the same. Too narrow is narrower than the tap's `tap_drill`, else its diameter less the pitch (less half of it for a forming tap); a cutting tap without a `tap_drill` in a hole on the axis whose Hole feature has a taper pipe thread of its size goes by that thread's `tap_drill` of the `thread_sizes` query (17.473 for 1/2-14 NPT). One that ends inside the stock has a note in `cam_generate`: `G33.1` runs on past its end until the spindle has turned back |
| `{"type": "turn_groove", "side", "z_from", "z_to"}` | the groove's Z, or the groove's bottom face as the input; `peck`, feed 0.05 | Plunges as wide as the insert between the Z, down to the profile there |
| `{"type": "turn_part_off", "z"}` | `z` the part's back when left out; `peck`, feed 0.05 | The blade's side towards the face cuts at the back, down to the axis |
| `{"type": "turn_thread", "side", "pitch", "diameter", "diameter_end", "z_start", "z_end", "depth", "tip_radius"}`, `thread` | the diameter (major outside, minor inside) and the Z, or the threaded face as the input; `depth` 0.6134 of the pitch outside, 0.5413 inside, for a partial-profile insert corrected for its tip (`tip_radius`, the operation's Insert Tip Radius, else the tool's); `depth_of_cut` the first pass (a third of the depth) | Passes at a constant spindle speed, each the square root of its number deeper, then a finishing pass; the cycle G76. `diameter_end` (X2 at `z_end`; `diameter` is X1 at `z_start`): a tapered thread when X2 is not X1, every pass along the cone, written as moves (no G76). `thread` `{"standard", "designation"}`: a standard thread's form sets the depth left out, and a taper pipe thread's 1:16 an X2 left out ([Turn Threading from the thread table](holes-machine-elements.md#turn-threading-from-the-thread-table)) |

### CAM: turning on a lathe > Lathe toolpaths, programs and simulation

- **`cam_generate`, `cam_toolpaths`:** as for milling, with `"turning":
  true`. A toolpath's `toolpath.moves` lie in the section's plane in work
  coordinates (`[x, 0, z]`, x a radius, arcs as short lines, feeds per
  revolution) for the view; `turn_path` holds the moves as computed
  (`[x, z]`, arcs about `center` with `cw`, threading moves with their
  `lead`, a tapping's way in and way out with its `pitch`, and the `cycle` a post may write).

### CAM: points profiles for turning > A lathe setup without bodies

A setup with no bodies (none picked and none in the design) turns its bar
alone, everything given explicitly, and carries a whole job on an empty
design: `cam_setup_add` with `stock` `{"kind": "around_bodies", "top":
1}` and `lathe` `{"stock_diameter": 30, "stock_length": 60, "profiles":
[...]}`, then Turn Facing, and Turn Roughing and Turn Finishing with
`turning.profile`; `cam_generate`, `cam_post` and `cam_simulate` as for a
modeled part.

## CAM: live tools on a lathe's C axis

- **`cam_generate`, `cam_toolpaths`:** a live operation's `toolpath` is in
  the setup's work coordinates (the diameter's moves wrapped round the
  axis, as short lines); `live` `{side, path}` is the path as computed:
  `side` `{"kind": "face"}`, `{"kind": "diameter", "radius"}` (the
  cylinder it is unrolled on) or `{"kind": "plane", "c", "b"}`, `path` a
  milling toolpath (feeds per minute) in its frame: on the face the work
  coordinates, on the diameter `[length round the cylinder, work Z,
  distance from the axis]`, on a plane the plane's frame. The lathe check
  (`findings`) also finds a lathe without the C axis and live tools, a
  live speed beyond the live spindle's and a feed beyond `max_feed`, with
  the travel, the zones and the chuck at each point's distance from the
  axis.

### CAM: the sub-spindle > Handing the part over to the sub-spindle

- **The lathe check** (`cam_generate`'s and `cam_toolpaths`' `findings`
  with the setup's `placement`): the hand-over's jaws' face where it grips
  and where it pulls the part back to within the sub-spindle's `travel`
  ("The hand-over before Parting Off 1: the sub-spindle goes beyond its
  travel.") and the synchronized speed within both spindles' ("… the
  synchronized speed is outside what the spindles can do."); the
  sub-spindle's turning at its speeds ("Turn Facing 2: the spindle limit
  is above what the sub-spindle can do."), and the main spindle's part-off
  the hand-over grips before at both spindles' speeds.

### CAM: the sub-spindle > The sub-spindle's body and its moving zones

- **The lathe check** (`cam_generate`'s and `cam_toolpaths'` `findings`
  with the setup's `placement`): every operation's tool clear of the
  sub-spindle's chuck, housing and profile and of its zones where the
  sub-spindle is as it cuts: where the hand-over left it for its own
  operations, gripping for the parting off it holds the part through,
  waiting for the main spindle's. "Drill 1: the tool runs into the
  sub-spindle's chuck.", "Drill 1: the tool runs into the sub-spindle's
  housing.", "Drill 1: the tool runs into the sub-spindle's body.", "Turn
  Facing 2: the tool runs into Sub guard, which moves with the
  sub-spindle."; with a turret's body also the turret against them
  ([CAM: turret and zones in the lathe
  check](#cam-turret-and-zones-in-the-lathe-check)). Their
  places in `at` where the view draws the moves. The findings come by
  operation, the hand-over's before its operation's own.

### CAM: the sub-spindle > Main spindle after the sub-spindle

An operation on the main spindle after the sub-spindle's operations (its
first not suppressed one) is refused at Generate: `cam_generate` gives it
`state` `failed` with the `error` "It is on the main spindle after the
sub-spindle's operations: move it before them." and computes the others;
`cam_setups` and `cam_operations` give it a `problem` with the same words;
`cam_post` and `cam_simulate` refuse the setup with it ("Turn Facing 3:
It is on the main spindle after …"). Such a roughing does not count for a
plunging finish ([Turn Roughing into
undercuts](#turn-roughing-into-undercuts)).

## CAM: turret and zones in the lathe check

The lathe check (`findings` of `cam_generate` and `cam_toolpaths`, with
the setup's `placement`) checks the tool's points, and with a turret's
body the turret round them, against the machine. The design is
[docs/cam.md](../../../../docs/cam.md), "The zones and the turret drawn,
the turret against the main chuck and the fixed zones".

## CAM: tool shapes, holders and fixtures

| Query | Fields | Result |
|---|---|---|
| `cam_tool_shape` | `tool` (as `cam_tool_put`'s) | `{tool, back_angle, insert, holder, nose_radius_from_code, outline: {insert, holder}}`: the tool as `cam_tool_put` would keep it, resolved by the same rules and refused in the same words; for a turning tool or boring bar with an insert, its back angle (180 − approach − tip, degrees: the steepest wall falling towards the chuck it can follow down without its trailing edge cutting the wall behind it), the codes as read (`insert`: `{text, shape, shape_name, tip_angle, clearance, edge_length, inscribed_circle, thickness, nose_radius}`, `holder`: `{text, bar, clamping, shape, style, approach_angle, hand, size}`, null without a code), whether the nose radius is the insert code's, and the outline of the insert and of its holder as `[x, z]` polygons from the controlled point: a boring bar below the axis (the bore's side), a left-hand tool towards −Z ([CAM: a turning tool's insert and holder](#cam-a-turning-tools-insert-and-holder)). For a grooving, parting or threading tool `tool` and `outline`: its insert and holder from the same point (a grooving or parting insert's corner towards the chuck, a threading insert's tip), to size in the insert's width and corners or the thread's angle and tip, the depth of cut and the holder's size, the rest in usual proportions; right hand, or left hand when the part number (without one, the name) starts with a left-hand holder's or insert's code such as MGEHL, SEL or 16EL. For a turning tool or boring bar without an insert only `tool`, and for a milling tool `profile`: its revolved outline as `[r, h]` points in millimetres from the tip up (tip, neck, shank; null for a router bit), `tool_holder`: its holder of the holder library as `cam_holders` gives it (null without one) and `holder_note`: a shank outside what the holder grips ("BT40-ER16-70 grips shanks of 1 to 10 mm, not 12 mm.") or a holder named in words ("Shrink fit is not in the holder library: the simulation draws the machine's spindle nose above the tool."), null otherwise. Nothing is kept, and the design is unchanged |
| `cam_lathe_code` | `code` | `{code}`: what the holder's or insert's code of a grooving, parting or threading tool says, or both with a semicolon between them (docs/cam.md "Standard tool libraries and tool cribs"): `{kind ("grooving", "parting", "threading"), hand, inside, size (the shank or the bar), width, nose_radius, min_bore, angle, full_profile, pitch}` in mm and degrees, what the codes do not say left out; null when it is no such code or the two do not go together. `MGEHR 2020-3`, `MGIVR 2520-3`, `SPB26-3`, `SMBB2026`, `SER 2020K16`, `SNR0016Q16`, `MGMN300`, `MRMN300`, `SP300`, `16ER AG60`, `16ER 1.5 ISO`, `16IR 14 W` are read. A parting insert's `width` is its real one (`SP200` 2.2, `SP300` 3.1, `SP400` 4.1 mm); another size and a blade alone (`SPB26-3`) give none. Turning tools' and boring bars' ISO codes are read by `insert` of `cam_tool_put` |
| `cam_tool_bodies` | `setup` | What Simulate's player draws for each operation's tool: `{setup, operations: [{id, tool, body}]}`. `body` of a milling tool: `{kind: "mill", profile, flute_length, stick_out, holder, spindle}`: its revolved outline (`[r, h]` mm from the tip up, as `cam_tool_shape`'s `profile`), its holder of the holder library as `cam_holders` gives it (its outline from the holder's nose, which sits at the stick-out) or null (a holder of the user's own: `{name, profile, gauge_length, nose_length, own: true, mesh: {vertices, triangles}}`, its picture the part's mesh as flat lists, `[x, y, h]` per vertex up from the nose's face, and no spindle nose), and without one the machine's spindle nose `{diameter, length}` (null when the machine has none). A turning tool or boring bar: `{kind: "turn", outline: {insert, holder}, inside, thickness, holder_size}`: the outlines as `cam_tool_shape`'s (`[x, z]` from the controlled point; an 80° insert in a 95° holder without codes), the insert's thickness (its code's, else 4.76 mm) and the holder's size (the tool's diameter). A grooving, parting or threading tool the same way from its own values. An operation whose tool is not in the library: null. Refused without a machine. Nothing is computed but the outlines |
| `cam_holders` | `name` (optional), `all` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | The holder library (docs/cam.md "The holder library"): `{holders, tapers, systems, max_gauge_length}`: the common holders, each `{name, taper, system, kind ("collet_chuck", "drill_chuck"), gauge_length, grips: [min, max], nose_length, profile}` (`profile`: the revolved outline, `[r, h]` mm from the holder's nose up to the gauge line, starting and ending on the axis), the tapers `{name, flange_diameter, flange_height, systems: [{name, min_gauge_length}]}` and the nose systems `{name, kind, nose_diameter, nose_length, grips}`. With `name` (`BT40-ER32-70`, any spelling): `{holder}`, the holder it makes; refused in words when the library cannot make it ("A BT40 ER32 holder needs a gauge length of 63.5 to 400 mm.") or the name is not written as taper, system and gauge length. `cam_tool_put` keeps such a name as the library writes it and refuses one the library cannot make ("Tool 1: The holder library has no ER50 on BT30: …"); any other holder name is kept as given. `own`: the holders of the user's own saved from bodies, the design's, the project's library's and the user's library's, one of a name, each `{name, id, gauge_length, diameter, in_design, library ("design", "project" or "user"), path}` (`all`: every one, a library's with `shadowed`, `revision` and its `profile`); `own_folder`: the user's library's holders folder (`cam/holders`, made when the first is saved; null without a user library); with `name` one of them is given first (`{holder: {name, profile, gauge_length, own: true}}`, the name case and spaces free) |
| `cam_holder_from_body` | `body`, `deviation` (optional, mm) | `{name, gauge_length, diameter, outline, triangles}` (Save as Holder…): the holder a body makes, modelled as it sits in the spindle (its axis on Z, the gauge line on the XY plane, the holder down along −Z; one drawn standing nose up on XY is turned over): `outline` its revolved outline below the gauge line, `[r, h]` mm up from the nose's face, starting and ending on the axis; `name` the body's. Meshed within `deviation`, else the finest of 0.01 to 0.2 mm whose mesh has at most 20,000 triangles. Refused in words when nothing is below the gauge line, it is not round about Z, or its mesh has more than 100,000 triangles. The design is unchanged |
| `cam_table` | `setup` | The table of a milling setup's machine as Simulate draws it: `{setup, table}`, `table` null when the machine has none, else `{kind, origin, placed, boxes, holes, hole_diameter, counterbore, mesh}` in the setup's work coordinates (mm): `kind` "t_slot", "grid_plate", "bed" or "part"; `origin` the top's front left corner; `placed` "position" (the table's `position` and the setup's `placement` both known) or "under_stock" (centered under the stock, touching its bottom); `boxes` its material as `{min, max}`; `holes` a grid plate's, `{name, at: [x, y]}`, named by column letter and row number ("A1" front left); `hole_diameter` and `counterbore` (`[diameter, depth]`) or null. `mesh` a part file's own shape (its `boxes` empty): `{vertices, triangles}`, or null. Nothing is checked against the table |
| `cam_table_from_file` | `path`, `up` ("z", the default, "y" or "x": the axis that is up in the file) | The table a part file makes (docs/cam.md "The machine's table"): `{table, bodies, triangles}`, `table` as a machine's `table` with `kind` "part", `file` (the file's name), `size` and `mesh` (`{vertices, triangles}`, base64 of little-endian f32 and u32), its top's front left corner the origin. Reads a MitCad design or a STEP, IGES, BRep, STL or OBJ file; refused in words when the part has no flat face looking up or too much detail |
| `cam_fixtures` | `setup` | A milling setup's fixtures as Simulate draws them (the setup's `fixtures`, a list of bodies as its `bodies`): `{setup, fixtures: [{body, name, mesh: {vertices, triangles}}]}`, `name` as the findings name it (its component's placement, "Vise:1", else the body's name), the mesh as flat lists in the design's coordinates (mm). The tools are checked against them by `cam_generate` (`findings` of `kind` "fixture") and `cam_playback` (`problems` of `kind` "fixture"), each with `message`, `operation`, `move` and `at`; no toolpath and no program depends on them |
| `cam_fixture_library` | `name` (optional), `library` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | The user's fixture library (docs/cam.md "The fixture library"): `{folder, fixtures: [{name, path}]}`, the design files of `cam/fixtures` in the user's CAM library by name. With `name` (case and spaces free) also `fixture`: `{name, min, max, bodies: [{name, mesh: {vertices, triangles}}]}`, its visible bodies in its own coordinates (mm); refused in words when there is none or it cannot be read |
| `cam_templates` | `template` (optional, an id), `library` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | The user's CAM templates (idea C1, docs/cam.md "Templates"): `{folder, templates: [{id, name, description, kind: operations \| setup, operations, made_on, version, path}], problems}`, the files `cam/templates/<id>.json` of the CAM library's folder, by name; with `template`, also `template`: its summary with `operations: [{name, kind, tool, picks: stock \| holes \| needs_picks \| none}]`, `tools: [{number, name, words}]`, `setup` and `machine` |
| `cam_template_plan` | `template`, `setup` (the setup its operations would go into; none for a setup's template), `library` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | What `cam_template_insert` would do, nothing changed (idea C1): `{template, machine_added, tools: [{tool, name, words, same} or {tool, name, words, make_number, closest: [{number, name, words, differences, warnings}]}], operations: [{name, kind, tool, picks, holes_found, holes_error}]}`: per template tool the machine's same tool (cutter, holder, stick-out), else the number the exact tool would get and the closest tools with what differs and what may crash or cut otherwise; per operation what it picks on this part (`needs_picks`: the user picks again; `needs_operation`: the operation it follows, a V-Carve Clearance's V-Carve, is not in the template and is chosen again) and `already_drilled` where that is ticked. `manual_code: [{name, after, lines}]`: a setup's template's manual G-code, `after` the operation's name or null at the start; `tool_change`: `{unload, load}`, the lines of the changer of a machine that comes along, else null |

## CAM: Trace

- Its notes (`cam_generate`'s `notes`) tell of an outline font cut round
  both sides of its strokes, of letters whose lines run together, of lines
  at or over Top and of a cut deeper than the flutes.

## CAM: V-Carve

- Its notes (`cam_generate`'s
  `notes`) say where strokes were narrower than the tip, where the path
  was lifted to keep the cone inside the outlines, where the cone or the
  flutes ended before the outlines' width (the floor cut flat there), and
  the height of the ridges a pointed tip leaves on a flat floor.

## CAM: Slope Finishing

`{"type": "slope_finish", "areas", "slope", "overlap", "exclude_flats", "contact_only",
"slope_from", "slope_to", "cusp", "order", "by_depth", "spiral_steep",
"shallow", "spiral_shallow", "angle", "both_ways",
"no_engagement_feed", "avoid_clearance"}`:

- It cuts everywhere, whatever the operations before it left, and does
  not go out of date with them. Where more than half the tool's diameter
  of stock stands in its way, `cam_generate` says so with a finding of the
  kind `stock` before the other findings ("Slope Finishing 1: not roughed
  before it: more than 3 mm of stock stands over the tool, the most at X12
  Y5 (9.4 mm). It is cut all the same."; behind a roughing "the roughing
  before it leaves more than 3 mm of stock over the tool, ..."), with the
  place, `at`, and `cam_post` with the same words in its `warnings`. In a
  pattern only the operations before it in that pattern count, as no other
  cuts at the copies ("not roughed before it in the pattern Plates: ...").
  It changes no toolpath and holds no program. Not on a lathe.

## The threads CAM reads from the design

- `holes_notice` of an operation: a Hole Selection by `same_thread` that was
  saved by an earlier version, which did not read these threads, and finds
  other holes now: `{message, before, after}`, the numbers of its holes,
  until `cam_generate` has computed it. The
  file keeps `threads_told` on an operation that has nothing to tell.
