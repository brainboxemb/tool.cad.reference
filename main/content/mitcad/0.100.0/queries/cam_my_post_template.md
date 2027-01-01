{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_my_post_template",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/cam_my_post_template.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/cam_my_post_template.json)

CAM: posts, machines and tool libraries

## Upstream example (not replay-verified)

```json
{
  "dialect": "linuxcnc",
  "name": "My LinuxCNC",
  "query": "cam_my_post_template"
}
```

## Native reference text

CAM: posts, machines and tool libraries

| Query | Fields | Result |
|---|---|---|
| `cam_my_post_template` | `dialect` (a built-in dialect's id, or `my:<id>`), `name` (the copy's name; `My <label>` when left out) | `{id, controller, lathe, post}`: a built-in dialect copied as it writes, with an id made of its name that the design does not use; `generic` the plain post *Generic G-code* that is no controller's own; a post of your own as the design keeps it, one of revision 1 with the lines it writes its cycles by (put again unchanged, it stays as it was). Every milling dialect is copied but `haas_pre_ngc` ("MitCad cannot yet copy the post for Haas pre-NGC into a post of your own: it writes more of its program than a post of your own holds."). Refused: an unknown dialect ("MitCad does not write G-code for that controller.") |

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

### CAM: posts, machines and tool libraries > CAM: posts of your own

- **Copies:** `cam_my_post_template` copies every milling dialect,
  MillenniumOS and Estlcam too, but `haas_pre_ngc`, and the turning
  dialects; `cam_my_post_put` keeps the post in the design,
  `cam_my_post_from_library` / `cam_my_post_to_library` move it between the
  design and a library.

### CAM: posts, machines and tool libraries > CAM: Haas pre-NGC and the example machine

The milling dialect `haas_pre_ngc` (label *Haas pre-NGC*, `.nc` files)
writes for Haas mills on the classic control, the generation before Haas's
Next Generation Control. `cam_dialects` lists `{"id": "haas_pre_ngc",
"label": "Haas pre-NGC", "extension": "nc"}` with the other milling
dialects, so a milling machine's `controller` and a setup's `dialect` take
it, and `cam_post` writes it (docs/cam.md, *Post-processors*, Haas
pre-NGC):

- It cannot be copied into a post of your own (`cam_my_post_template`).

### CAM: posts, machines and tool libraries > CAM: MASSO G3

The milling dialect `masso` (label *MASSO G3*, `.nc` files) writes for
mills and routers on the MASSO G3 and G3 Touch controllers, from MASSO's
published reference of its supported G codes and M codes (docs/cam.md,
*Post-processors*, MASSO G3). `cam_dialects` lists `{"id": "masso",
"label": "MASSO G3", "extension": "nc"}` after the other milling dialects,
so a milling machine's `controller` and a setup's `dialect` take it, and
`cam_post` writes it:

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

- `cam_my_post_template` copies it (*Save as My Post…*), with
  `millimeters_only`, `no_manual_change` and `flat_arcs`
  ([CAM: posts of your own](#cam-posts-of-your-own)).

### CAM: posts, machines and tool libraries > CAM: TwoTrees TTC6050

The milling dialect `twotrees_ttc6050` (label *TwoTrees TTC6050
GRBL_ESP32*, `.nc` files) writes for the TwoTrees TTC6050 router with its own
firmware (docs/cam.md, *Post-processors*). `cam_dialects` lists it after the
other milling dialects, and the example machine `twotrees-ttc6050` (`library`
`examples`) has it as its `controller`:

- `cam_my_post_template` copies it (*Save as My Post…*), with
  `one_work_zero`, `no_manual_change`, `no_tool_changer`, `no_dwell` and
  `work_zero_end` ([CAM: posts of your own](#cam-posts-of-your-own)).

### CAM: posts, machines and tool libraries > CAM: Centroid CNC12

The milling dialect `centroid` (label *Centroid CNC12 (Acorn)*, `.nc` files)
writes for mills and routers on Centroid's CNC12 control (docs/cam.md,
*Post-processors*). `cam_dialects` lists it last of the milling dialects; a
milling machine's `controller`, a setup's `dialect` and `cam_post`'s
`dialect` take it:

- `cam_my_post_template` copies it (*Save as My Post…*), with
  `first_retract` `["G53 G0 Z{change_z}"]`, `tool_numbers` `[1, 200]`,
  `offset_in_tool_numbers`, `work_offset_per_copy`, `dwell_limits` and
  `tapping` lines, the rigid ones
  with `Q{pitch}` at every hole
  ([CAM: posts of your own](#cam-posts-of-your-own)). As every post of your
  own, the copy refuses a program with manual G-code; the dialect writes it.
