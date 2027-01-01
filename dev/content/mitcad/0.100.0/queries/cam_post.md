{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_post",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/cam_post.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/cam_post.json)

CAM: posts, machines and tool libraries

## Upstream example (not replay-verified)

```json
{
  "query": "cam_post",
  "setup": 1,
  "units": "millimetres"
}
```

## Native reference text

CAM: posts, machines and tool libraries

| Query | Fields | Result |
|---|---|---|
| `cam_post` | `setup`, `dialect` (another than the setup's), `units` (`millimetres`, `inches`), `operations` (ids of the setup's operations; all when left out: [CAM: Post Process of chosen operations](#cam-post-process-of-chosen-operations)), `after` (ids: the operations that run before them, when they are not the setup's earlier ones: [CAM: Split output by tool](#cam-split-output-by-tool)), `copies` (only these copies of the setup's toolpath patterns, numbered as Skipped Copies counts them; the others skipped for this post alone, the program named "<setup> - copy 3 only"; refused without a pattern, with none named or a number no pattern has), `check`, `write_anyway`, `resolution`, `max_nodes` ([CAM: the post gate](#cam-the-post-gate)) | `{text, extension, dialect, label, units}`: the setup's G-code, starting (after a tape mark) with four comment lines saying that MitCad CAM is highly experimental and the code is to be checked in a simulator and run with care before cutting, written even when comments are off; with a post of your own also `my_post: {name, version, base}`; `warnings` where a drill is larger than its holes (written anyway); `compare` and `record` ([CAM: a repeat post's changed lines](#cam-a-repeat-posts-changed-lines)); `selection` for some operations. Refused while an operation fails or the setup has no machine, or when MitCad does not write for the dialect (the setup's, else its machine's controller): "MitCad does not write G-code for that controller." ("lathe G-code" on a lathe); the refusals of a post of your own: [CAM: posts of your own](#cam-posts-of-your-own) |

### Files and version history > Comparison of versions

| Field | Content |
|---|---|
| `identical`, `summary` | nothing differs; one line, `d3 20 mm -> 25 mm, +1 feature, 2 features modified` |
| `document` | field changes: `field`, `from`, `to` (null: not there), `text` |
| `parameters` | `kind` (`added`, `deleted`, `modified`), `name`, `renamed_from`, `owner`, `owner_name`, `from` and `to` (`expression`, `unit`, `value`, `text`, `comment`, `kind`, `owner`, `published`, `type`, `group` when the parameter is in one), `fields` (what differs; `form`: its form fields), `text` |
| `features` | in `to`'s order, deleted ones where they were: `kind` (also `moved`), `uid`, `name`, `type`, `from_index`, `to_index`, `moved`, `fields` (field changes), `values` (`slot`, `label`, `from_parameter`, `to_parameter`, `from`, `to` in mm or rad, `from_text`, `to_text`, `text`), `sketch` (`entities`, `constraints`, `dimensions`: `from`, `to` counts and `added`, `deleted`, `modified` ids; `moved`), `text` |
| `components`, `occurrences`, `bodies`, `groups`, `views`, `analyses`, `appearances`, `flat_patterns` | `kind`, `uid` (not for groups, views and analyses; the body's for Flat Patterns), `name`, `fields`, `text` |
| `cam` | left out when nothing of the CAM differs: `setups` (in `to`'s order, deleted ones where they were), `machines`, `nests`, `posts` and `holders`. Each change: the item's id (`cam_setup`, `cam_operation`, `cam_pattern` with one of its operations' ids, `cam_machine` with its name, `cam_tool` with its number, `cam_nest`, `cam_post`, `cam_holder`), `kind` (also `moved`), `name`, `moved`, `place` (`added after Pocket 1`), `fields` (`field`, `label`, `from`, `to`, `from_text`, `to_text`, `text`), `items` (a setup's operations and patterns, a machine's tools), `text` |
| `geometry` | with the geometry: `bodies` (those that differ: `kind`, `uid`, `name`, `volume` and `area` as `from`, `to`, `change`, `relative`, `text`), `volume`, `area` (sums), `errors` |

### CAM: setups, operations and machines > Out of date and failed operations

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

### CAM: setups, operations and machines > CAM setup and operation commands

| Command | Fields | Result |
|---|---|---|
| `cam_setup_add` | `setup`: `{name, bodies, stock, wcs, work_offset (1-6: G54-G59), safe_height, machine, dialect, post, probe_work_zero, notes (for the operator: on the setup sheet and as comments after the setup's name in a milling program; "" clears them), placement, visible, patterns}`, each optional (`Setup <n>`, the design's only machine, 15 mm above the stock, shown); a lathe setup's own fields in [CAM: turning on a lathe](#cam-turning-on-a-lathe) | `{"setup": id}`; undo `Add CAM Setup`. Refused: an unknown machine, a body not at the marker, a reference or value that does not resolve, an occurrence that is gone or missing (a component placed twice) |
| `cam_setup_edit` | `setup` (id or name), `changes` (the fields of `cam_setup_add`; `machine`, `dialect` and `placement` null to clear; `patterns` all of them, `[]` clears them) | `{}`; undo `Edit CAM Setup`; `{"visible"}` alone: undo `Hide <setup>` / `Show <setup>`, none when unchanged. Refused: a `dialect` set to one MitCad does not write for ("MitCad does not write G-code for that controller."); one the design file had (another build's) stays through other changes and `cam_post` refuses it |
| `cam_setup_delete` | `setup` | `{}`; with its operations; undo `Delete CAM Setup` |
| `cam_setup_move` | `setup`, `index` | `{}`; undo `Move CAM Setup` |
| `cam_setup_sort_by_tool` | `setup` (a mill setup) | `{changed, tool_changes, tool_changes_before, kept: [{operation, after, why}], seconds_before, seconds_after}` ([Sort by Tool](#sort-by-tool)); undo `Sort CAM Operations by Tool`, none when the order stays. Refused on a lathe setup ("Sort by Tool sorts a mill setup's operations: a lathe setup keeps its order.") and when an operation's toolpath fails ("Sort by Tool needs the setup's toolpaths: …") |
| `cam_operation_add` | `setup`, `operation` (`kind` and `tool` needed; [the operation's fields](#cam-an-operations-fields)), `index` (last when left out) | `{"operation": id}`; named `Pocket 2` and the like unless `name`; undo `Add CAM Operation`. Refused: a tool the setup's machine lacks, an input whose body or sketch is not at the marker, a field on an operation it is not for (in the words of its section), a ramp or helix on facing or drilling |
| `cam_operation_edit` | `operation`, `changes` (its fields; the optional values null to clear), `setup` (another setup to move it into with the changes, last there) | `{}`; undo `Edit CAM Operation`. With another `setup` the operation is checked as it will be there: `changes` may name that setup's tool and [points profile](#operations-that-follow-a-points-profile). `{"visible"}` alone is the operation's [eye](#the-setups-and-an-operations-eye). A change of `inputs` without `flipped_outlines` carries the flips by outline ([a Contour's outlines](#a-contours-outlines-and-their-sides)) |
| `cam_operation_delete` | `operation` | `{}`; undo `Delete CAM Operation` |
| `cam_operation_move` | `operation`, `index`, `setup` (another setup to move it into) | `{"needs_picks": [name]}`: the operation when it left its [points profile](#operations-that-follow-a-points-profile) behind in the other setup, else empty; undo `Move CAM Operation`. Refused: a move that splits a toolpath pattern's run |
| `cam_operation_duplicate` | `operation`, `setup` (another setup to put the copy in), `index` (its place there; past the end: last) | `{"operation": id}`: [a copy](#duplicating-an-operation) right after it, or in `setup` at `index`; undo `Duplicate CAM Operation` |
| `cam_generate` | `setup` (every setup when left out), `operations` (only these operations of one milling setup, each with every earlier operation of it, which it may follow; the later ones are not computed and go out of date where they follow them; the setup is the one they are in when left out) | `{"setups": [{id, name, operations: [{id, name, state (up_to_date, failed, suppressed), cut_length (mm), duration (minutes), moves, notes, resolved_bottom, bottom_source, warnings, error}], findings, spatial_checks_skipped, checks_partial, warnings, error}]}`; undo `Generate Toolpaths` when a fingerprint changed. A setup's `warnings`: its drills larger than their holes, left out without any. `findings`: the machine check's, then for each operation whose rapids cut the uncut stock when it runs on its own `{kind: alone, message, operation (index in the program), move, at}`, and those of a pattern's copies with `copy`; `spatial_checks_skipped` ([the machine check](#cam-posts-machines-and-tool-libraries)) on a milling setup; `checks_partial` with `operations`, or when an operation failed or the program cannot be built: the checks saw that part of the program only (Simulate and Post check it whole; [the machine check](#cam-machines-and-the-machine-check)); `error`: the setup's own (its work frame, or no machine). An operation's failure stays in `cam_setups` until its inputs change. Refused with `operations`: none named ("Name the operations to generate."), an operation not there ("There is no operation 7.", "The setup Setup 1 has no operation 7."), a lathe setup ("A lathe setup is generated whole: generate the setup.") |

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

## CAM: Deburr

- A `lollipop` (no `tip_offset`) or a `dovetail_mill` breaks the edges
  underneath instead, from below: the lower rims of through holes, down the
  hole's middle, and what it reaches from beside the part. The tool needs a
  `neck` (or a shank narrower than its head), which says how far it reaches.
  Nothing is assumed cut: a way down through what the setup's stock still has
  after its earlier operations is left out and told, and so is one whose head
  would go into stock left on a wall, and an edge with stock under it. The
  notes say how far the tip goes below the part; where that is into the
  machine's table (its `position` and the setup's `placement` given),
  `cam_playback` has a problem of `kind` `table`, which holds a checked
  `cam_post`.

### CAM: toolpath patterns and Sort by Tool > Toolpath patterns

- Output: shifted coordinates in the setup's work offset; with
  `work_offsets` copy k is written in G54 + k − 1 (refused past G59, and
  by posts that change no work offset: Estlcam, MillenniumOS, posts of
  your own without `work_offset_per_copy`) with copy 1's coordinates, the post going up to the safe
  height before each change and back to the setup's work offset at the
  end (the simulation and the checks still place the copies at their
  spacing). `cam_post`'s `copies` posts some copies only
  ([CAM: posts, machines and tool libraries](#cam-posts-machines-and-tool-libraries)).

## CAM: posts, machines and tool libraries

| Command | Fields | Result |
|---|---|---|
| `cam_machine_put` | `machine`: `{id (letters, digits, _ and -), machine: {name, controller, travel {min, max} (mm, machine coordinates), spindle {min_rpm, max_rpm, spin_up_seconds, nose_diameter, nose_length, power_kw}, max_feed, rapid_feed (mm/min), max_feed_z (mm/min) and acceleration_z (mm/s², the times only) of a mill or a router whose Z axis is slower (left out: as max_feed and acceleration; above zero, refused on a lathe), rigidity (router, small, medium, heavy: the cut sizes of the speeds and feeds calculator), zones, tool_changer, park, table (drawn in the simulation only: a `t_slot` table with slots, pitch, width; a `grid_plate` with pitch, first [x, y], hole_diameter, counterbore [diameter, depth]; or a `bed`; its size [x, y, thickness] and the position [x, y, z] of its top front left corner in machine coordinates), lathe}, tools: {tools}, origin}`. `controller` a milling dialect's id (grbl, grblhal, reprapfirmware, millenniumos, mach3, mach4, linuxcnc, carvera, carvera_air, estlcam, haas_pre_ngc, masso, richauto_dsp, twotrees_ttc6050, centroid), on a lathe a turning dialect's ([CAM: turning on a lathe](#cam-turning-on-a-lathe)), or a post of your own `my:<id>`, taken whether or not the design keeps that post (posting refuses it then) | `{"machine": id}`; replaces the machine of its id; undo `Set CAM Machine`. Refused: a controller MitCad does not write for ("The machine Router has a controller MitCad does not write for."), a dialect of the other kind of machine ("The machine Router is a milling machine; Fanuc (turning) writes for lathes.", "The lathe Lathe needs a lathe controller; grbl writes for milling machines."), two tools of one number. A design file's machine whose controller MitCad does not write for (a design made in another build) is read and kept as it is: the design opens with its setups and toolpaths, and `cam_post` refuses in words |
| `cam_machines_put` | `machines` (at least one, each as `cam_machine_put` takes it: `{id, machine, tools, origin}`), `renumbered` (`[{machine, from, to}]`: tools given another number), `take_waiting` (numbers whose operations wait for a tool, none having the number, and take the tool renumbered to it) | `{machines: [ids]}`: every machine put, each replacing the one of its id, as one undo step `Set CAM Machines`, or none when one is refused. The operations of the setups on a machine that cut with a renumbered tool (`tool`, a rest machining's `from_tool`) follow it to its new number. Refused: a renumber whose new number an operation uses that does not follow ("An operation uses a number a renumbered tool would take: it would then cut with that tool. Choose other numbers."), unless that number is in `take_waiting` (the user was asked); a `to` the machine has no tool of; one tool renumbered twice; the same machine twice |
| `cam_machine_delete` | `machine` | `{}`; undo `Delete CAM Machine`. Refused while a setup uses it |
| `cam_tool_put` | `machine`, `tool`: `{number (1-999), name, shape, diameter, shank_diameter, flute_length (three diameters when left out), length (the stick-out; the flute length and 5 mm when left out), flutes, holder, cutting: {spindle_rpm, feed, plunge_feed} (a feed a length per minute), cutting_data ([{material, spindle_rpm, feed, plunge_feed}] in rpm and mm/min, as `cam_cutting_calculate` gives a tool's `row`; left out, the tool it replaces keeps its own), neck: {diameter, length}, tool_material ("hss" \| "cobalt" \| "carbide" \| "insert"), catalog: {vendor, part_number, notes}, insert, min_bore (the smallest bore, a diameter, a boring bar or an inside grooving or threading tool goes into; refused on other tools), offset}`, lengths and angles as values with units. A milling `shape`: `{"kind": "flat" \| "ball" \| "bull" (corner_radius) \| "drill" (point_angle) \| "chamfer" (angle, tip_diameter) \| "engraver" (angle, tip_diameter) \| "spot_drill" (point_angle) \| "countersink" (angle, tip_diameter) \| "tapered" (taper_angle, tip, tip_diameter) \| "face_mill" (corner_radius) \| "slot_mill" (corner_radius) \| "dovetail_mill" (angle) \| "lollipop" \| "tap" (pitch, left_hand, forming, tap_drill) \| "thread_mill" (angle, pitch, tip_radius, left_hand) \| "reamer" \| "counterbore" (pilot_diameter, pilot_length) \| "boring_head" (min_diameter, max_diameter) \| "probe" \| "router" (profile, radius, angle, quirk, tip_diameter, bearing, points)}` (the kinds: docs/cam.md "More milling kinds"; a router bit: [Router Edge: `router_edge`](#router-edge-router_edge)). Milling tools go on a mill, lathe tools on a lathe (their shapes, the turret station as `number`, `insert` and `offset`: [CAM: turning on a lathe](#cam-turning-on-a-lathe)). A `holder` naming a holder of the user's own brings a copy of it into the design (`cam.holders`), which the tool then uses before the library's | `{"tool"}` as kept, in mm and degrees; replaces the tool of its number; undo `Set CAM Tool` |
| `cam_tool_delete` | `machine`, `number` | `{}`; undo `Delete CAM Tool` |
| `cam_machine_from_library` | `library` (`user`, `project` or `examples`), `id`, `project` (the project's folder), `as_id` | `{"machine": id}`: the library's machine with its tools copied into the design, with its `origin` (`{"library", "id", "version"}`); undo `Set CAM Machine`. When the design does not keep the post of your own its controller names, the post comes from the same library. An unknown example is refused ("MitCad has no example machine of that id.") |
| `cam_machine_to_library` | `machine`, `library` (`user`, `project`), `project`, `as_id` | `{path, version}`: the design's machine written as the next version of its file; the copy names it as its `origin`; undo `Save CAM Machine` (the file stays) |
| `cam_library_put` | `library`, `project`, `machine` (as `cam_machine_put` takes it; its `origin` is not kept), `new`, `expected_version` | `{path, version}`: the machine with its tools written as the next version of its file (version 1 of a new one), checked as `cam_machine_put` checks it, its tools kept by number. With `new` refused when the library has a machine of that id ("The library has a machine of that id already: replace it or add it as a copy.") |
| `cam_library_delete` | `library`, `project`, `id`, `expected_version` | `{}`: the machine's file taken out. Refused: "The library has no such machine." |
| `cam_library_tool_put` | `library`, `project`, `machine` (the library machine's id), `tool` (as `cam_tool_put` takes it, lengths with units), `expected_version` | `{tool, version}`: the tool as kept, replacing the one of its number; refused as `cam_tool_put` refuses (a lathe tool on a milling machine: "The machine Router takes milling tools only.") |
| `cam_library_tool_delete` | `library`, `project`, `machine`, `number`, `expected_version` | `{version}`. Refused: "The machine has no tool 7." |
| `cam_tool_library_put` | `library`, `project`, `id`, `name`, `new`, `expected_version` | `{path, version}`: a new, empty standard tool library (`new`; refused when it exists: "The tool library shop exists already.") or the library renamed |
| `cam_tool_library_delete` | `library`, `project`, `id` | `{}`: the standard library's file taken out; crib entries from it work on (`library_tool_gone`) |
| `cam_tool_library_tool_put` | `library`, `project`, `file`, `tool_id` (the tool replaced; a new tool with a new id when left out), `tool` (as `cam_tool_put` takes it; the number is not kept), `expected_version` | `{tool: {id, version, tool}, version}`: the tool's version counts up when it changed; milling and lathe tools |
| `cam_tool_library_tool_delete` | `library`, `project`, `file`, `tool_id`, `expected_version` | `{version}` |
| `cam_default_tools_add` | `library`, `project`, `file`, `tools` (ids of `cam_default_tools`; every one but those `edited` when left out), `expected_version` | `{added, changed, version}` (tool ids): tools of MitCad's default library put into the user's copy of it as MitCad has them; the copy's other tools stay, and a tool the user changed is replaced only when `tools` names it. Refused: a tool with nothing new ("MitCad's default tools have nothing new for t-… in this library.") |
| `cam_crib_add` | `library`, `project`, `machine` (the library machine), `from: {library, file, tool}`, `number` (the next free one when left out), `expected_version` | `{number, version}`: the library tool as a numbered entry of the machine's crib naming it (`source`). Refused: "The machine has a tool 2 already." |
| `cam_crib_update` | `library`, `project`, `machine`, `numbers` (every entry whose library tool changed when left out), `expected_version` | `{updated, version}`: the entries' fields they do not keep as their own copied from their library tools |
| `cam_crib_back_to_library` | `library`, `project`, `machine`, `number`, `field` (every field that differs when left out), `expected_version` | `{version}`: the entry takes the library tool's value for `field` and stops keeping it as its own |
| `cam_tool_library_from_cribs` | `library`, `project`, `file`, `name` and `new` (a new library), `groups` (each `[{machine, number}]`: the same tool in the cribs, none from a library yet), `expected_version` | `{file, version, tools: [id], linked, machines: [{machine, version}]}`: one library tool per group (the first member's values, the name most members have, the holder and speeds only when all agree) and every member linked to it, its values unchanged and the fields where it differs kept as its own. Refused: a member missing, from a library already, in two groups, two of one machine in a group, or not the same tool as its group |
| `cam_design_tool_update` | `machine` (the design's), `numbers`, `field` (optional: that field of the tools alone, `other` for the values that are no tool field), `project` | `{updated}`: the design's tools copied from the crib its machine came from; undo `Update CAM Tools` |
| `cam_cutting_data_put` | `data: {mill_materials, router_materials, shop}`, `expected_version` (the version read; 0: there is none yet), `library` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | `{path, version}`: the user CAM library's `cam/cutting-data.json` written as the next version; the design is unchanged (no undo step). Refused: another save came in since the version read, an empty list, a material twice in a list, a shop number not above zero, no user library folder |
| `cam_holder_save` | `body`, `name`, `deviation` (optional), `replace` (optional), `expected_revision`, `library` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | `{id, name, path, gauge_length, diameter, replaced}`: the body saved as a holder of the user's own to `cam/holders/<id>.json` of the user's library (`format: mitcad-cam-holder`: the name, the gauge length, the outline and the body's mesh as `cam_holder_from_body` makes them; the mesh `{vertices, triangles}` packed as a point cloud's points are, base64 of little-endian f32 `x, y, h` and u32 corners), the id made from the name. A holder of that name (case and spaces aside) is replaced only with `replace`; refused in words otherwise. The design is unchanged; a tool whose holder names it (`cam_tool_put`, a machine from a library) brings a copy into the design (`cam.holders`), which it then uses before the library's |
| `cam_fixture_save` | `bodies` (as a setup's) and `occurrences` (placed components' paths: their visible bodies), at least one body in all, `name`, `replace` (optional), `expected_revision`, `library` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | `{name, path, bodies, replaced}`: the solid and mesh bodies saved as a design of their own, `cam/fixtures/<name>.mitcad` in the user's CAM library, without their features; the design is unchanged. Bodies that are fixtures of a setup keep their place to its stock (origin: the middle of the stock's underside, the setup's axes); others keep their component's coordinates, or the design's when they are of several components. A fixture of that name is replaced only with `replace` |
| `cam_fixture_insert` | `name`, `setup` (optional), `library` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | `{name, component, component_name, occurrence, bodies, setup, machined_by}`: the user's fixture of that name copied into the design as a component of its own (no link). With `setup` its origin is put on the middle of the underside of that setup's stock, its axes along the setup's, and its visible bodies join the setup's `fixtures`; without, at the design's origin. One undo step. `machined_by`: the other milling setups that name no bodies, which therefore machine it too. Refused in words: a lathe setup, a setup whose work zero cannot be found, a name the library does not have |
| `cam_template_save` | `name`, `description` (optional), `setup` (a whole setup) or `operations` (ids of one setup's operations), `replace` (optional: the id of the template it replaces) and `version` (optional: the version of it read), `library` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | `{id, name, path, version, kind, operations, needs_picks, patterns_left_out}` (idea C1): the operations, or the setup with everything in it, written as a template of the user's library (`cam/templates/<id>.json`): no bodies, faces or sketches; picks kept only where they are a rule (the stock, Hole Selection, the picked holes' diameter, thread and depth for Same Diameter and Same Thread); each tool whole (holder, stick-out); `needs_picks` the operations whose other picks are left out, and after them the setup's toolpath patterns whose picked direction cannot be found (they go along the work X or Y); `patterns_left_out` the patterns whose picked axis cannot be found, which are not kept; a picked direction or axis that is found is kept in the numbers it comes to. A new template of a name the library has is refused; a replace whose version was saved since is refused. Not on a lathe. The design is unchanged |
| `cam_template_insert` | `template` (an id), `setup` (its operations' setup; none for a setup's template), `index` (optional, their place; last when left out), `tools` (`[{tool, choice: "make" \| {"use": n} \| "leave"}]`, for each template tool the machine has not got the same of), `library` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | `{setup, operations, tools_added, machine_added, left_out, needs_picks}` (idea C1): the template's operations as new operations of the setup, or a setup's template as a new setup (its machine added with its tools when the design keeps none of its id; its patterns and manual code following the new operations). A tool the machine has the same of is used; any other needs its answer (refused without): `make` puts the template's tool on the machine as it is (its number, the next free one when taken), `use` cuts with the machine's tool `n`, `leave` leaves its operations out. Hole Selection's seeds are picked on this part's holes; other picks are the user's to make (`needs_picks`), as is the operation a rest machining follows when the template has not got it (else it follows its copy). One undo step, `Insert Template <name>` |
| `cam_template_delete` | `template` (an id), `library` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | `{}`: the template's file taken out of the user's library (idea C1). The design is unchanged |
| `cam_my_post_put` | `id` (letters, digits, `_`, `-`), `post` (as `cam_my_post_template` gives it: `{format: "mitcad-cam-post", revision, version, name, base, milling \| turning}`) | `{controller: "my:<id>", version}`: kept in the design, replacing the post of that id; its version one up when it changed, the same when it did not; undo `Set CAM Post`. Refused in words: a post a newer MitCad saved ("This post was saved by a newer MitCad, which writes programs in ways this MitCad does not know: it refuses to post with it rather than write the program differently."), settings this MitCad does not know, a value in braces its part does not have, a character a controller does not read, a tape mark inside a line, more than 64 posts, and the refusals of a milling post's own keys ([CAM: posts of your own](#cam-posts-of-your-own)) |
| `cam_my_post_delete` | `id` | `{}`; undo `Delete CAM Post`. Refused while a machine or a setup writes with it |
| `cam_my_post_from_library` | `library` (`user`, `project`), `id`, `project` (the project's folder) | `{controller}`: the library's post copied into the design as it is |
| `cam_my_post_to_library` | `id`, `library`, `project` | `{path}`: the design's post written to `cam/posts/<id>.json` of the library; the design is unchanged |
| `cam_post_record` | `setup` (id or name), `record` (`cam_post`'s `record`: `{dialect, units, program, choices, mitcad}`, with `text`, the program written, and `date`, `2026-12-01`) | `{}`: the program the setup's next `cam_post` compares with, replacing the earlier one (a text over 2 MB is kept by its fingerprint only); undo `Record Posted Program`. It writes no file and is no input of the toolpaths: they stay up to date |

### CAM: posts, machines and tool libraries > CAM: Post Process of chosen operations

`cam_post` with `operations` (ids of the setup's operations) posts only
those, for a lathe finish run again after measuring, or one new operation
proved out in a program that is otherwise known good. Left out, or naming
every operation of the setup, it is the whole program.

### CAM: posts, machines and tool libraries > CAM: Split output by tool

`cam_post_split` plans a program of its own for each tool of a milling
setup, for a machine whose tool is changed and its Z zero set
between programs. It writes no G-code: each file is posted by `cam_post`
with the `operations` and the `after` it gives.

- **The answer**: `{setup, files: [{number, tool, operations, names,
  after}]}`, the files in the order they run. `operations` are the ids of
  the tool's operations in the setup's order, `names` their names, `after`
  the ids of the operations in the files before it. A suppressed operation
  is in no file and holds none back. With one tool the file has every
  operation of the setup, so `cam_post` gives the whole program.

- **`after`** (`cam_post`, `cam_playback`; with `operations` only): the
  operations that have run before the program, in place of the setup's
  earlier ones. The program's name counts them and the check starts from
  the stock they leave.

```json
{"query": "cam_post_split", "setup": 1}
{"query": "cam_post", "setup": 1, "operations": [3, 4], "after": [2]}
```

The app: **Split output by tool** in Post Process… (app/COMMANDS-3.md "The
CNC group"). Code: `core/model-cam/src/document/cam/tool_split.rs`. Tests:
`core/model-tests/cam/src/tool_split_8006_tests.rs`,
`tools/ui-cam-post-split-test.sh`.

### CAM: posts, machines and tool libraries > CAM: the post gate

`cam_post` takes `check` (true: a milling program is checked first as
Simulate checks it, on the grid of `resolution` and `max_nodes` as
`cam_playback`'s; Post Process asks for it) and `write_anyway` (never the
default).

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

### CAM: posts, machines and tool libraries > CAM: a repeat post's changed lines

Post Process keeps the program it last wrote to a file for each setup (the
file's `cam.posted`, through `cam_post_record`), and `cam_post` compares a
repeat post with it:

- `compare`: `{"state": "first"}` without a recorded program; else `state`
  (`same`: the same text; `post_changed`: the same program and choices,
  another text; `toolpaths_changed`; `choices_changed`), `posted` (its
  date), `mitcad`, `dialect`, `units`, `lines`, `toolpaths_changed`,
  `choices_changed`, and with `post_changed` the changed lines: `changed`
  (per run the longer side), `removed`, `added`, `changes: [{old_line,
  new_line, old, new}]` (lines 1-based; at most 2000 lines carried) and
  `complete`.

- `record` is what `cam_post_record` keeps once the text is written.

### CAM: posts, machines and tool libraries > CAM: posts of your own

A post of your own ("My Post") is a copy of a built-in dialect as data,
written by its own code: later revisions of the built-in dialect never
change what it writes, and what it cannot write is refused in words, never
written differently. The design keeps the posts its machines use (the
file's `cam.posts`); a machine's `controller`, a setup's `dialect` and
`cam_post`'s `dialect` name one as `my:<id>`. What a post holds, its lines
and values in braces: [docs/cam.md](../../../../docs/cam.md), "Posts of
your own"; how the start of a milling post's settings combine: docs/cam.md
"The start of a milling post of your own".

A milling post (`milling`) holds, besides its other lines (docs/cam.md),
these keys; each optional one is left out of the post when not used:

| Field | Meaning |
|---|---|
| `preload` | Lines selecting the next tool ahead of its change ([CAM: the next tool selected ahead](#cam-the-next-tool-selected-ahead)): `{tool}`, `{name}`, `{name_q}`, `{length}`, `{diameter}` of the next tool. A new copy of LinuxCNC has `["T{tool}"]` and writes as the dialect; the other copies have none. A post without them writes no such line and refuses a setup's `preload_next_tool` `true` ("This post has no command for selecting the next tool ahead of its change."). The post editor's *Next tool* row (`camMyPostPreload`) |
| `first_retract` | Lines of the move up before the first tool change: `["G53 G0 Z0"]` in a new copy of LinuxCNC (which writes no `G49`), Mach3 or Mach4, `["G53 G0 Z{change_z}"]` in one of Centroid CNC12: the machine's `tool_change_z` (none: 0), refused on a line that does not start with `G53`. Empty or missing (the other copies): the move up to the safe height in the work offset. The post editor's *First move up* row (`camMyPostFirstRetract`) |
| `first_retract_disabled` | `true`: no move at all before the first tool change, not even to the safe height. A post with it and `first_retract` lines is refused ("The post's first move up is disabled but has lines: clear its lines or turn Disabled off."). The post editor's *Disabled* beside *First move up* (`camMyPostFirstRetractDisabled`; the lines unavailable and not saved while it is ticked) |
| `length_offset` | The tool length offset's lines. The post editor's *Tool length offset* (`camMyPostLengthOffset`) |
| `offset_clearance` | A number, mm in the work offset: the height the tool length offset takes the tool to, filled into its lines as `{clearance}` in the program's units. After the first tool's length offset the program writes no move to the safe height: the first operation's first rapid goes across at that height, then down to its entry height. Later tool changes go up to the safe height. Refused: `{clearance}` in the length offset without the key ("A line of the post's tool length offset names a value in braces that this part does not have."), the key with no code line of the length offset naming `{clearance}` ("The post's length offset height is where its tool length offset takes the tool: name {clearance} in a code line of the tool length offset."), and `{clearance}` in any other part. The post editor's *Length offset height* (`camMyPostOffsetHeight`, mm; empty: none; anything but a number is refused in words before saving) |
| `tool_table` | Lines written once per tool of the program where a line of `header` is `{tool_table}`: `{tool}`, `{name}`, `{name_q}`, `{length}`, `{diameter}`, `{radius}` (MillenniumOS: `M4000 P{tool} R{radius} S"{name_q}"`) |
| `probe` | Probing the work zero, written where a line of `header` is `{probe}` when the setup's `probe_work_zero` asks for it: `{work_offset}` (`G55`), `{work_offset_number}` (`2`). Empty: the post has no command for it, and a setup that asks is refused ("This post has no command for probing the work zero."). With it, `cam_dialects` gives the post `probes_work_zero: true` and the setup panel shows *Probe the Work Zero First* |
| `one_work_zero` | `true`: the controller has one work zero; a setup with another work offset than G54 is refused ("This post has one work zero, set in its controller; choose G54 as the setup's work offset.") |
| `millimeters_only` | `true`: a program in inches is refused ("This post takes programs in millimeters only: choose Millimeters as the program's units."). The post editor's *Programs in millimeters only* (`camMyPostMillimetersOnly`) |
| `no_manual_change` | `true`: a program that needs another tool put in by hand after its start, or a tool a rack has no slot for, is refused ("This post cannot stop a program for a tool change by hand: post the operations of each tool as a program of their own."). The post editor's *No stop for a tool change by hand* (`camMyPostNoManualChange`) |
| `flat_arcs` | `true`: an arc that also moves Z is written as short lines within the arc tolerance. The post editor's *Helix turns as short lines* (`camMyPostFlatArcs`) |
| `no_tool_changer` | `true`: a machine whose `tool_changer` is not `manual` is refused. The post editor's *No tool changer* (`camMyPostNoToolChanger`) |
| `no_dwell` | `true`: no dwell for the spindle's spin-up, whatever `dwell` holds, and a program with an operation that waits is refused. The post editor's *No dwell* (`camMyPostNoDwell`) |
| `work_zero_end` | `true`: before `program_end` the tool goes across to X0 Y0 at the safe height, checked by `cam_post` ([CAM: TwoTrees TTC6050](#cam-twotrees-ttc6050)); a machine with a `park` is refused. The post editor's *End above the work zero* (`camMyPostWorkZeroEnd`) |
| `drilling` | `{drill, dwell, peck, chip_break, ream, bore}` (G81, G82, G83, G73, G85, G89), each a list of up to two lines: the cycle at a hole (`"G83 X{x} Y{y} Z{z} R{retract} Q{peck} F{feed}"`; `{dwell}` in `dwell` and `bore`) and what a modal cycle writes at each later hole (none: its X and Y). A missing list: that cycle is written as moves. A post without the key (revision 1): MitCad's words. Refused: no `{z}`, `{feed}`, `{peck}` or `{dwell}` where the cycle has it ("The post's drilling cycle does not name {z}: without it the hole would be cut wrong."), `G80`, `G98` or `G99` (MitCad writes them), a comment. The post editor's *Drill (G81)* … *Bore with dwell (G89)* (`camMyPostDrill`, `camMyPostDrillDwell`, `camMyPostDrillPeck`, `camMyPostDrillChipBreak`, `camMyPostReam`, `camMyPostBore`) |
| `tapping` | `{right, left, rigid_right, rigid_left, synchronised}`: the lines of a tapping by its hand, in a floating holder or with the operation's `rigid_tapping`, as `drilling`'s, with `{x}`, `{y}`, `{depth}` (the Z of the bottom), `{retract}`, `{pitch}`, `{dwell}`, `{feed}`, `{rpm}`; the word with `{dwell}` (`P{dwell}`) is left out without a dwell, and a line that joins `{dwell}` to another value or code is refused. Written in the post's `canned_cycles` style, with `none` a whole line per hole. `synchronised` `true`: rigid taps by `G33.1` (LinuxCNC), without rigid lines. A tap without lines is refused, and one that waits when its first line has no `{dwell}`. The post editor's *Tap (G84)*, *Left-hand tap (G74)*, *Rigid tap (G84)*, *Rigid left-hand tap (G74)*, *Rigid tapping by G33.1* (`camMyPostTapRight`, `camMyPostTapLeft`, `camMyPostRigidTapRight`, `camMyPostRigidTapLeft`, `camMyPostRigidTapG33`) |
| `operation_start`, `operation_end` | Lines before an operation's first move (after its tool change, spindle and coolant) and after its last: `{operation}` (its name), `{operation_q}`, `{rpm}`, `{tool}`, `{name}`, `{name_q}`, `{length}`, `{diameter}`. A line that moves the tool (X, Y, Z, `G28`, `G30`, `G53`) is refused. The post editor's *Operation start* and *Operation end* (`camMyPostOperationStart`, `camMyPostOperationEnd`) |
| `tapping_cycles` | `true`: a tapping `tapping` has no lines for is written as `G84`, left-hand `G74`, a rigid one with the pitch in `Q` on every hole's line. Read; a new copy has the lines, and the post editor writes them in its place (with `canned_cycles` other than `modal` the taps are then a whole line per hole, no longer one modal cycle: the same motion) |
| `dwell_limits` | `[shortest, longest]` in seconds: a program that waits shorter or longer is refused. The post editor's *Dwell limits* (`camMyPostDwellLimits`) |
| `offset_in_tool_numbers` | `true`: the tool length offset too is refused for a tool outside `tool_numbers`, after a change by a rack's lines as well. The post editor's *Length offset within the tool numbers* (`camMyPostOffsetInToolNumbers`) |
| `work_offset_per_copy` | `true` (a new copy of Centroid CNC12): a pattern with `work_offsets` is written with each copy in its own work offset, as the dialect writes it. Without it such a pattern is refused ("A post of your own writes a toolpath pattern with shifted coordinates only: turn off the work offset per copy."). The post editor's *Work offset per copy* (`camMyPostWorkOffsetPerCopy`) |
| `notices_mm`, `notices_inch` | Comment texts written before the header in a program in millimetres or in inches, even with comments off (Estlcam's units to set) |

### CAM: posts, machines and tool libraries > CAM: Haas pre-NGC and the example machine

The milling dialect `haas_pre_ngc` (label *Haas pre-NGC*, `.nc` files)
writes for Haas mills on the classic control, the generation before Haas's
Next Generation Control. `cam_dialects` lists `{"id": "haas_pre_ngc",
"label": "Haas pre-NGC", "extension": "nc"}` with the other milling
dialects, so a milling machine's `controller` and a setup's `dialect` take
it, and `cam_post` writes it (docs/cam.md, *Post-processors*, Haas
pre-NGC):

- `%` and the program number `O1000` around the program, every length,
  feed and dwell with its decimal point, no feed mode code (G93, G94, G95)
  at the start or after drilling, `T M6` with `G43 H` and nothing moving Z
  before the first length offset, one M code a line, canned cycles with
  `G98` and `G80`.

- A rapid across in X and Y together is written as `G1` at the machine's
  fastest cutting feed (the smaller of `max_feed` and `rapid_feed`),
  because the control's rapids move each axis at its own rate and so not in
  a straight line; between two holes of a cycle across in X and Y the same
  `G1`, which ends the cycle, and the cycle again.

- Refused in words: mist coolant ("Haas pre-NGC has no command for mist
  coolant; use flood coolant.") and air blast ("Haas pre-NGC has no command
  for air blast.").

- It cannot be copied into a post of your own (`cam_my_post_template`).

### CAM: posts, machines and tool libraries > CAM: MASSO G3

The milling dialect `masso` (label *MASSO G3*, `.nc` files) writes for
mills and routers on the MASSO G3 and G3 Touch controllers, from MASSO's
published reference of its supported G codes and M codes (docs/cam.md,
*Post-processors*, MASSO G3). `cam_dialects` lists `{"id": "masso",
"label": "MASSO G3", "extension": "nc"}` after the other milling dialects,
so a milling machine's `controller` and a setup's `dialect` take it, and
`cam_post` writes it:

- The header `G90 G94 G17`, `G21` or `G20`, the work offset (`G54` to
  `G59`); `M30` at the end; comments in parentheses.

- `T M6` for a manual change and the controller's changer alike, and no
  length offset, even with `tool_length_offset` true: MASSO takes the
  tool's length at `M6`, and `G43` and `G49` are not its codes.

- `S M3`, `S M4`, `M5`, `M7` (mist), `M8` (flood), `M9`.

- Dwells in milliseconds: the spin-up `G4 P2000`, a drilling cycle's
  `G82 P500`. With `canned_cycles` the modal cycles `G98 G81`, `G82`,
  `G83`, `G73` and `G80`; without, the moves and `G4 P`.

- Refused in words: air blast ("MASSO G3 has no command for air blast.")
  and a tool numbered outside 1 to 100 ("MASSO G3 takes tools 1 to 100 in
  its spindle; give *tool name* a number from 1 to 100.").

- `cam_my_post_template` copies it (*Save as My Post…*): `tool_numbers`
  `[1, 100]`, no `length_offset` lines, modal cycles and the `dwell`
  `G4 P{milliseconds}`. A milling post's `dwell` may name
  `{milliseconds}` (the length in whole milliseconds) in place of
  `{seconds}`; then the post writes a drilling cycle's dwell word in
  milliseconds too. Posts of your own that name `{seconds}` write
  seconds, in `G82 P` too.

### CAM: posts, machines and tool libraries > CAM: RichAuto DSP

The milling dialect `richauto_dsp` (label *RichAuto DSP*, `.cnc` files)
writes for mills and routers with RichAuto's hand controllers (A1X, B1X
and B5X), from the manufacturer's manuals (docs/cam.md,
*Post-processors*, RichAuto DSP). `cam_dialects` lists `{"id":
"richauto_dsp", "label": "RichAuto DSP", "extension": "cnc"}` after the
other milling dialects, so a milling machine's `controller`, a setup's
`dialect` and `cam_post`'s `dialect` take it:

- A notice, also with `comments` off, that the controller must be set to
  read F, S, T and G54 with AbsCntr Off; the header `G90 G17`, `G21` and
  the work offset (`G54` to `G59`); `M30` at the end; comments in
  parentheses.

- A change by the controller's changer (`tool_changer` `controller`) is
  the T word alone; no length offset, even with `tool_length_offset`
  true. The first tool of a manual change is a comment.

- `M03 S`, `M04 S`, `M05`, `M08` (flood), `M09`; dwells in milliseconds
  (`G04 P2000`).

- Arcs in the XY plane with I and J from the start; a whole turn as two
  arcs, an arc that moves Z as short lines within `arc_tolerance`.
  Drilling as moves, also with `canned_cycles`.

- The machine's `park` is not written; a comment says so.

- Refused in words, with no text: `units` `inches` ("RichAuto DSP takes
  programs in millimeters only: choose Millimeters as the program's
  units."); a second tool changed by hand, or one a rack has no slot for
  ("RichAuto DSP cannot stop a program for a tool change by hand: post the
  operations of each tool as a program of their own."; `cam_post`'s
  `operations` posts them); mist coolant ("RichAuto DSP has no command for
  mist coolant; use flood coolant."); air blast ("RichAuto DSP has no
  command for air blast."); tool 0 ("RichAuto DSP numbers its tools from
  1; give *tool name* another number."); a pattern's work offset per copy;
  manual G-code.

- `cam_my_post_template` copies it (*Save as My Post…*), with
  `millimeters_only`, `no_manual_change` and `flat_arcs`
  ([CAM: posts of your own](#cam-posts-of-your-own)).

```json
{"query": "cam_post", "setup": 1, "dialect": "richauto_dsp", "operations": [2]}
```

Code: `core/cam/src/post/richauto.rs` (`RichAutoDsp`),
`core/cam/src/post/mod.rs` (`PostProcessor::takes_inches`,
`stops_for_operator` and `helical_arcs`), `core/cam/src/my_post/mill.rs`
(`template_of`). Tests: `core/cam/src/post/richauto_tests.rs`, the golden
files `core/cam/src/post/golden/richauto_dsp-mm.cnc` and `-peck.cnc`,
`every_copy_writes_as_its_dialect` and
`the_richauto_dsp_copy_keeps_what_its_controller_does_not_take`
(`core/cam/src/my_post/tests.rs`),
`core/model-tests/cam/src/richauto_6457_tests.rs` and
`tools/ui-cam-richauto-test.sh`.

### CAM: posts, machines and tool libraries > CAM: TwoTrees TTC6050

The milling dialect `twotrees_ttc6050` (label *TwoTrees TTC6050
GRBL_ESP32*, `.nc` files) writes for the TwoTrees TTC6050 router with its own
firmware (docs/cam.md, *Post-processors*). `cam_dialects` lists it after the
other milling dialects, and the example machine `twotrees-ttc6050` (`library`
`examples`) has it as its `controller`:

- `cam_post` checks that way back, with and without `check`: into the stock
  or a fixture, or, with the setup's `placement`, out of the travel or into
  a keep-out zone, it is refused ("The return to X0 Y0: …"), also with
  `write_anyway`. Without `placement` the answer's `warnings` say that the
  travel was not checked, and toolpaths that with X0 Y0 are longer than the
  travel are refused.

- Refused in words, with no text: a second tool (`cam_post`'s `operations`
  posts a tool's operations), a `tool_changer` other than `manual`, an
  operation with a dwell, a `work_offset` other than 1, a machine with a
  `park`, a counter-clockwise spindle, mist coolant, air blast, a pattern's
  work offset per copy, manual G-code.

### CAM: posts, machines and tool libraries > CAM: Centroid CNC12

The milling dialect `centroid` (label *Centroid CNC12 (Acorn)*, `.nc` files)
writes for mills and routers on Centroid's CNC12 control (docs/cam.md,
*Post-processors*). `cam_dialects` lists it last of the milling dialects; a
milling machine's `controller`, a setup's `dialect` and `cam_post`'s
`dialect` take it:

- The header `G90 G94 G17 G40 G49 G80`, `G21` or `G20`, the work offset
  (`G54` to `G59`, also per copy of a pattern); no `G91.1`; comments after a
  semicolon; `M30` at the end.

- `G53 G0 Z` to the machine's `tool_change_z` (none: 0) before every tool
  change and at the end; `T M6` for a manual change and the controller's
  changer alike, then `G43 H` unless `tool_length_offset` is false; across
  first, then down.

- `S M3`, `S M4`, `M5`, `M7` (mist), `M8` (flood), `M9`; `G4 P` in seconds.

- With `canned_cycles` `G98 G81`, `G82 P`, `G83 Q`, `G73 Q` and `G80`;
  without, the moves and `G4 P`.

- Tapping always as `G84`, left-hand `G74`: `rigid_tapping` true with the
  pitch in `Q` on every hole's line, false without `Q` and with the dwell in
  `P`.

- Refused in words: air blast; a tool numbered outside 1 to 200
  ("Centroid CNC12 (Acorn) takes tools 1 to 200 (its tool library); give
  *tool name* a number from 1 to 200."); a dwell outside 0.01 to 327.67
  seconds ("*operation*: Centroid CNC12 (Acorn) waits 0.01 to 327.67 seconds
  at a time. Change the operation's Dwelling Period.", or "… Change the
  machine's Spin-Up Time."); a tap whose spindle turns the wrong way.

- `cam_my_post_template` copies it (*Save as My Post…*), with
  `first_retract` `["G53 G0 Z{change_z}"]`, `tool_numbers` `[1, 200]`,
  `offset_in_tool_numbers`, `work_offset_per_copy`, `dwell_limits` and
  `tapping` lines, the rigid ones
  with `Q{pitch}` at every hole
  ([CAM: posts of your own](#cam-posts-of-your-own)). As every post of your
  own, the copy refuses a program with manual G-code; the dialect writes it.

```json
{"query": "cam_post", "setup": 1, "dialect": "centroid", "units": "inches"}
```

Code: `core/cam/src/post/centroid.rs` (`Centroid`), `core/cam/src/post/mod.rs`
(`PostProcessor::rigid_tap_pitch`, `dwell_limits`),
`core/cam/src/post/limits.rs`, `core/cam/src/my_post/mill.rs`
(`template_of`). Tests: `core/cam/src/post/centroid_tests.rs`, the golden
files `core/cam/src/post/golden/centroid-inch.nc` and `-peck.nc`,
`every_copy_writes_as_its_dialect` (`core/cam/src/my_post/tests.rs`),
`core/model-tests/cam/src/centroid_acorn_tests.rs` and
`tools/ui-scripts/cam-machine-controllers.mitcad-ui` (the Controller list).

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

- **`cam_post`:** the program in the lathe's dialect ([CAM: lathe
  posts](#cam-lathe-posts)), read back by the program check before it is
  given, with its `cycles` (`[["G71", line], ...]`). A program the check
  refuses is refused in words ("The written program does not read back as
  meant: ...").

### CAM: turning into undercuts > Turn Finishing into undercuts

A plunging finish is a G70 only where its contour is the roughing's (a
part without an undercut); otherwise `cam_post` writes it move by move.

### CAM: turning into undercuts > Turn Roughing into undercuts

With `"tool"` or `"free"` the roughing goes into the undercuts:

- **Written as moves:** a G71 cannot plunge. A roughing without a plunge
  stays a G71 where the post writes cycles, in the same program too;
  `cam_post` writes the plunging one's generated moves.

### CAM: points profiles for turning > A lathe setup without bodies

A setup with no bodies (none picked and none in the design) turns its bar
alone, everything given explicitly, and carries a whole job on an empty
design: `cam_setup_add` with `stock` `{"kind": "around_bodies", "top":
1}` and `lathe` `{"stock_diameter": 30, "stock_length": 60, "profiles":
[...]}`, then Turn Facing, and Turn Roughing and Turn Finishing with
`turning.profile`; `cam_generate`, `cam_post` and `cam_simulate` as for a
modeled part.

## CAM: a lathe tool's own offset number

- **`cam_post`** writes it with every tool change and in the program's
  list of tools, each dialect in its own words; station 3 with offset 13,
  and without an offset of its own:

## CAM: live tools on a lathe's C axis

- **`cam_post`:** before the first live operation the main spindle stops
  (M5), the C axis is switched on (`c_axis_on`), feeds go per minute (G98)
  and the live tool starts (`live_cw`). A drilling (cuts only along the
  tool) is written with the C axis indexed (`G0 X C` on the face, `G0 Z C`
  on the diameter, C in degrees) and clamped for each hole, or as `G83`
  (face) and `G87` (diameter) with `R` the retract's distance from the
  clearance and `Q` the peck in micrometres, ended by `G80`, when
  `post.canned_cycles`. Any other path is written on the face in polar
  interpolation (`G17`, `G12.1` … `G13.1`, `G18`: X a diameter, C the
  length across, arcs with I and J), on the diameter in cylindrical
  interpolation (`G19`, `G7.1 C<radius>` … `G7.1 C0.`, `G18`: Z and C in
  degrees, arcs with R), their rapids as G1 at the machine's fastest feed
  (G0 is not taken there). Before the next turning operation and at the
  end: `live_stop`, `c_axis_off`, G99. The program check reads all of it
  back (`live_moves`: `{line, mode, motion, x, c, z, feed}`) and refuses a
  G0 or a tool change in interpolation, a cut at feeds per revolution
  while the main spindle stands (or per minute while it turns), and a
  program that ends in interpolation.

## CAM: the Y axis and the B head on a lathe

- **`cam_post`:** a plane: `G0 C` with `c_clamp`, then `G17` (B 0: X a
  diameter, Y, Z; arcs with I and J) or `G19` (B 90: Y, Z, X the depth as
  a diameter; arcs with J and K) with G0 to G3, `G18` after; a tilted
  plane: `b_unclamp`, `G68.2 X0. Y0. Z0. I90. J<b> K-90.`, `G53.1`,
  `b_clamp`, X, Y and Z in its frame, `G69`, `G18`; a tool in the head
  elsewhere first `G0 B` between the clamp codes. Drilling with
  `canned_cycles`: `G83 X Y Z R (Q) F` (`G87 Z Y X …` across). The program
  check reads them back (`live_moves` of `mode` `plane` with `y`, or
  `tilted`) and refuses a Y move while the main spindle turns, `G68.2`
  without its six words, `G53.1` without it, a tool change or the end in
  it, a cut from an unknown place, the sub-spindle's or the head's axis in
  a block with the tool's.

### CAM: the sub-spindle > Handing the part over to the sub-spindle

- **`cam_post`:** the turret at its change position (the setup's, also
  with `change_g30`), `G97 S<rpm> M3`, `sync_on`, `sub_chuck_open`, `G0
  A<grip + withdraw>`, `G98`, `G1 A<grip> F`, `G99`, `sub_chuck_close`,
  the parting off, then (`main_chuck_open` without one) `G0 A<grip +
  withdraw>`, `sync_off`, `M5`, `sub_stop`, `G55`; the sub-spindle's
  operations start their spindle with `sub_cw` (`G96 S… M203`) and stop it
  with `sub_stop`.

### CAM: the sub-spindle > Live tools on the sub-spindle

- **`cam_post`:** before its first live operation the sub-spindle stops
  (`sub_stop`), its C axis goes on (`sub_c_axis_on`), feeds go per minute
  (`G98`) and the live tool starts; every side is written as on the main
  spindle (indexed and clamped with `sub_c_clamp` and `sub_c_unclamp`,
  `G83`/`G87`, polar and cylindrical interpolation, planes with `G17`,
  `G19`, `G68.2`), in the sub-spindle's work offset; before the next
  turning operation and at the end `live_stop`, `sub_c_axis_off`, `G99`.
  The program check reads it back with the lathe's own codes: their
  `sub_stop` stops the spindle that holds the part, as `M5` does.

### CAM: the sub-spindle > A sub-spindle control mirroring Z

With `mill_turn.sub_mirror_z_only`, `cam_post` writes the live tools on
the sub-spindle in the control's senses: their Y and C turned round (the C
axis indexed or clamped at the angle turned round, polar and cylindrical
interpolation's C, the planes' Y and C, the drilling cycles' places),
their arcs across Y the other way (G2 for G3); the turning, X and Z and
the hand-over as they are.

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

## CAM: lathe posts

`cam_post` writes a lathe setup's program in its dialect (the setup's
`dialect`, else its machine's `controller`), reads it back before giving
it, and refuses a program that does not read back as meant. The milling
dialects do not post a lathe setup ("MitCad does not write lathe G-code
for that controller."). The dialects, their labels and `cam_post`'s fields
are in [CAM: posts, machines and tool
libraries](#cam-posts-machines-and-tool-libraries). Blocks of the user's
own: [CAM: manual G-code](#cam-manual-g-code).

### CAM: lathe posts > LinuxCNC (turning)

A lathe's `controller` may be `linuxcnc_turning` ("LinuxCNC (turning)",
`.ngc`), listed by `cam_dialects` with `"lathe": true` after
`fanuc_turning`; a setup's `dialect` and `cam_post`'s `dialect` take it
too. The milling dialect `linuxcnc` does not post a lathe setup, and
`linuxcnc_turning` on a mill is refused as a turning dialect ("The
machine Router is a milling machine; LinuxCNC (turning) writes for
lathes.").

- **`cam_post`:** every operation longhand, also with
  `post.canned_cycles` (the program says so in a comment): `%`, no
  program number, `G21 G18 G7 G90 G91.1 G40 G80 G95` (diameter mode, feeds
  per revolution), `G64 P` with `post.arc_tolerance`, the work offset; per
  tool change the change position's rapid and `T<station> M6 G43` (`G43
  H<offset>` for a tool with an offset number of its own; `T<station> M6`
  alone with `post.tool_length_offset` false, for an M6 remapped to apply
  the offset); the spindle `G96 D<limit> S<m/min> M3` (ft/min in inches)
  or `G97 S<rpm> M3`, started again after each change (M6 stops it
  there); coolant `M8`, mist `M7`, `M9`; G0 to G3 (X a diameter, I a
  radius); threads as `G33 Z K` passes, K the lead along the move in every
  block; tapping on center as `G33.1 Z K`, K the tap's pitch; `G97` (a constant speed again), `M2` and `%` at the end. Read
  back as LinuxCNC reads it before it is given (`cycles` empty).

### CAM: lathe posts > LinuxCNC with a remapped T word

A LinuxCNC lathe whose T word is remapped to load the tool and apply its
geometry and wear offsets reads a bare `T3` as tool 3 without wear, and a
G43 after the change applies the geometry alone. Two turning dialects
write for such a lathe, listed by `cam_dialects` with `"lathe": true`
after `linuxcnc_turning`, taken as a lathe's `controller`, a setup's
`dialect` and `cam_post`'s `dialect` (opt-in: nothing chooses them by
itself):

| Id | Label | Station 3, offset number 13 |
|---|---|---|
| `linuxcnc_turning_t_station_offset` | LinuxCNC (turning, T remap: station, offset) | `T0313` |
| `linuxcnc_turning_t_offset_station` | LinuxCNC (turning, T remap: offset, station) | `T1303` (the order of LinuxCNC's `lathe-fanucy` sample) |

- **`cam_post`:** the `linuxcnc_turning` program line for line (`.ngc`,
  motion, G33 threads with K, `G30` alone before each change with
  `change_g30`, the spindle started again after each change, coolant),
  but each tool change is the T word alone with two digits each, no `M6`
  (the T word is the whole change, as on a Fanuc lathe) and no G43
  whatever `post.tool_length_offset` says (the remap applies the
  offsets), and the program's list of tools names each tool by the same
  word (`(T0313 THREADING TOOL)`). A tool without an offset number of its
  own takes its station's (`T0303`); a design's machine tool takes its own
  as `offset`. Read back as LinuxCNC reads it.

- **Refused in words before posting:** a station or offset number outside
  1 to 99 ("Thread: the tool's turret station and offset number must each
  be from 1 to 99 to fit the remapped T word.", after the tools' own
  check, "A turret station must be from 1 to 99."); the rest as
  `linuxcnc_turning`, naming the dialect ("LinuxCNC (turning, T remap:
  station, offset) has flood and mist coolant here, no air blast.").

### CAM: manual G-code > Manual G-code in a lathe setup

- **`cam_post`:** each block after its operation (blocks after one
  operation in their order), the last ones before the program's end:
  before it the coolant off, the live tool and the C axis off, the rapid
  to the tool change position (G30 with `change_g30`), the spindle
  stopped; its lines as they are, trimmed, blank ones left out, numbered
  with the others when `post.line_numbers`, between `(MANUAL CODE BEGIN:
  <NAME>, NOT SIMULATED OR READ BACK)` and `(MANUAL CODE END)` (written
  even without comments); after it the dialect's modes, the work offset
  (the sub-spindle's after the hand-over), `M9` and the spindle's stop,
  and the next operation from its tool change. The result gains `manual`:
  `[{name, from, to}]`, the lines (from 1) of each block's opening and
  closing comments; the lines between are not read back. A setup without
  blocks has no `manual`.

- **Refused at `cam_post`, in words** ("The manual G-code Bar pull cannot
  be written for Fanuc (turning): its line 2 has M30, the program's end;
  the post writes the end after the operations."): characters other than
  printable ASCII (tabs too), a comment not closed, `%`, an N word, M2 and
  M30, the fencing comments' text; on Fanuc controls an O word, M99 and
  lower case letters outside comments; on LinuxCNC an O word other than
  `o<name> call`. A block between the parting off and the first operation
  on the sub-spindle (inside the hand-over, both spindles holding the
  part): "The manual G-code Bar pull is inside the hand-over to the
  sub-spindle, while both spindles hold the part: put it before the
  parting off or after the first operation on the sub-spindle."

### CAM: manual G-code > Manual G-code in a mill setup

The same blocks in a mill setup's own `manual_code` (`cam_setup_edit`
`changes.manual_code`, the whole list; `[]` clears it), with the same
refusals and the same place rules. `cam_post` writes each before its
place with the spindle off (`M5`), the coolant off (`M9`) and a rapid to
the safe Z (only with a tool's length offset on: none at the start or
right after another block); its lines between the same fencing comments;
after it the post's modes and work offset again (its header's lines, `G17
G90 G94 G40 G80`, `G21`, `G64 P…`, `G54` on LinuxCNC), and the next
operation from its tool change (`T… M6`, `G43`, the spindle, the coolant,
the first move with every axis). Written by the LinuxCNC (LinuxCNC's
rules), Haas, Mach3, Mach4, Centroid CNC12, grbl, grblHAL, Carvera, Carvera Air and
RepRapFirmware posts (Fanuc's rules); Estlcam, MillenniumOS and posts of
your own refuse a program with blocks ("Estlcam does not write manual
G-code here: take the manual blocks out, or post for another
controller."). A mill setup without blocks posts nothing of them.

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

- `thread_notice` of an operation of `cam_setups` and `cam_operations`, and
  among the `values` of `cam_operation_auto`: a `turn_thread` or a
  `thread_mill` whose thread is not the one the model has on its picks.
  `{message, changes}`; `changes` go to `cam_operation_edit` as they are and
  take the model's thread. They are left out where the operation cannot cut
  it (Threading and a thread of several starts). A fit is no difference: a
  typed diameter within 0.35 of the pitch. `cam_post` lists the message among
  its `warnings`.

## CAM: the Sanity Check

The answer is `{setup, title, html, passed, flags, compare, reviewed}`:

- `compare`: `{state}`: `not_posted`, `not_kept` (no `reviewed` given),
  `files`, `unreadable`, `same` or `changed`; the last two with `changed`,
  `removed`, `added`, `changes` (as `cam_post`'s `compare`), `complete` and
  `choices` (of `dialect`, `units`, `operations`, `copies`, those that
  differ).

## Optimize Design: unused resources

| `kind` | Item | `id` |
|---|---|---|
| `library_texture` | a texture set fetched for a library appearance (`embed_library_texture`) | the library appearance's id |
| `appearance` | a design's own appearance | its id |
| `material` | a design's own material | its id |
| `print_profile` | a printer or process profile | its id |
| `sketch_block` | a sketch block | its number |
| `property_type` | an own property type (not those the print settings keep for their profiles and keys) | its name |
| `cam_machine` | a CAM machine | its id |
| `cam_post` | a CAM post of the user's own the design keeps | its id |
| `cam_holder` | a tool holder of the user's own the design keeps | its id |
| `table` | a table | its name |
| `parameter` | a user parameter | its name |
