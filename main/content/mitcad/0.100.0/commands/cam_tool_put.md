{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_tool_put",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/cam_tool_put.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/cam_tool_put.json)

CAM: posts, machines and tool libraries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/cam_tool_put.json)

## Native command JSON Schema

Puts a tool into a machine's tool library, replacing the tool of its number. Result: tool (as kept, in mm and degrees). Its reference: model\_reference \{"command": "cam\_tool\_put"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "cam_tool_put" ` | Yes |  |  |
| ` machine ` | ` string ` | Yes | The machine's id | minLength: ` 1 ` |
| ` tool ` | ` object ` | Yes | The tool; lengths and angles as values with units (model\_reference \{"section": "CAM: setups, operations and machines"\}). Milling tools on a mill, lathe tools on a lathe: the number is then the turret station (1 to 99), diameter the holder's size (a boring bar's diameter), flute\_length the deepest the insert cuts (4 mm, a grooving insert's 5, a parting blade's 25 when left out), length the overhang (model\_reference \{"section": "CAM: turning on a lathe"\}) |  |


### Structure: ` tool `

- ` cutting ` — ` object `: Its default \{spindle\_rpm, feed, plunge\_feed\}, values (a feed is a length per minute)
- ` cutting_data ` — ` array ` of (` object `): Its speeds per work material, \[\{material, spindle\_rpm, feed, plunge\_feed\}\] in rpm and mm/min (cam\_cutting\_calculate's row), each by a cutting group's word, for every material cut like it; left out, the tool it replaces keeps its own
    - ` Array item ` — ` object `
- ` design_cutting_data ` — ` array ` of (` object `): Its speeds for the design's materials with cutting values of their own, each by the material's id; never written into a tool library; left out, the tool it replaces keeps its own
    - ` Array item ` — ` object `
- ` diameter ` — ` number \| string ` (required in this object): Its cutting diameter: a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units ("0.25 in", "thickness + 1")
- ` flute_length ` — ` number \| string `: Its flute length; three diameters when left out: a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units ("0.25 in", "thickness + 1")
- ` flutes ` — ` integer `: Its number of flutes; minimum: ` 1 `
- ` holder ` — ` string `: Its holder
- ` insert ` — ` object `: A turning tool's or boring bar's insert and holder: \{insert (an ISO insert code, "CNMG 120408"), holder (an ISO holder code, "PCLNR 2525 M12", or a boring bar's, "S25S-PCLNR 12"), tip\_angle, approach\_angle (degrees), hand (right, left, neutral)\}, each optional; a typed value wins over the code's, and the insert code's corner radius is the nose radius when none is given (model\_reference \{"section": "CAM: a turning tool's insert and holder"\})
- ` length ` — ` number \| string `: Its stick-out; the flute length and 5 mm when left out: a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units ("0.25 in", "thickness + 1")
- ` min_bore ` — ` number \| string `: The smallest bore (diameter) a boring bar or an inside grooving or threading tool goes into: cam\_generate and cam\_post say when an operation takes it into a narrower one: a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units ("0.25 in", "thickness + 1")
- ` name ` — ` string `: Its name
- ` number ` — ` integer ` (required in this object): Its number; minimum: ` 1 `; maximum: ` 999 `
- ` offset ` — ` integer `: A lathe tool's offset number on the controller (its geometry and wear offsets: station 3 with offset 13 posts T0313); its station's number when left out (model\_reference \{"section": "CAM: a lathe tool's own offset number"\}); minimum: ` 1 `; maximum: ` 99 `
- ` shank_diameter ` — ` number \| string `: Its shank's diameter: a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units ("0.25 in", "thickness + 1")
- ` shape ` — ` object ` (required in this object): \{"kind": "flat"\}, \{"kind": "ball"\}, \{"kind": "bull", "corner\_radius"\}, \{"kind": "drill", "point\_angle"\}, \{"kind": "chamfer", "angle", "tip\_diameter"\}, \{"kind": "engraver", "angle", "tip\_diameter"\} or a router bit \{"kind": "router", "profile" (straight, dovetail, chamfer, roundover, cove, ogee, bead or custom), "radius", "angle", "quirk", "tip\_diameter" (cutting tip), "bearing" (guide diameter), "points" (\[r, h\] in mm of a custom profile)\} on a mill; \{"kind": "turning", "nose\_radius"\}, \{"kind": "boring", "nose\_radius"\}, \{"kind": "grooving", "width", "nose\_radius", "inside"\}, \{"kind": "parting", "width"\} or \{"kind": "threading", "angle" (60), "inside"\} on a lathe
    - ` kind ` — ` string ` (required in this object): enum: ` ["flat", "ball", "bull", "drill", "chamfer", "engraver", "router", "turning", "boring", "grooving", "parting", "threading"] `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "cam_tool_put",
    "machine": "router",
    "tool": {
      "cutting": {
        "feed": 1200,
        "plunge_feed": 300,
        "spindle_rpm": 18000
      },
      "diameter": 6,
      "flutes": 2,
      "name": "6 mm flat",
      "number": 1,
      "shape": {
        "kind": "flat"
      }
    }
  },
  {
    "cmd": "cam_tool_put",
    "machine": "lathe",
    "tool": {
      "diameter": "20 mm",
      "number": 2,
      "shape": {
        "kind": "parting",
        "width": "3 mm"
      }
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Puts a tool into a machine's tool library, replacing the tool of its number. Result: tool (as kept, in mm and degrees). Its reference: model_reference {\"command\": \"cam_tool_put\"}.",
  "examples": [
    {
      "cmd": "cam_tool_put",
      "machine": "router",
      "tool": {
        "cutting": {
          "feed": 1200,
          "plunge_feed": 300,
          "spindle_rpm": 18000
        },
        "diameter": 6,
        "flutes": 2,
        "name": "6 mm flat",
        "number": 1,
        "shape": {
          "kind": "flat"
        }
      }
    },
    {
      "cmd": "cam_tool_put",
      "machine": "lathe",
      "tool": {
        "diameter": "20 mm",
        "number": 2,
        "shape": {
          "kind": "parting",
          "width": "3 mm"
        }
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "cam_tool_put"
    },
    "machine": {
      "description": "The machine's id",
      "minLength": 1,
      "type": "string"
    },
    "tool": {
      "additionalProperties": false,
      "description": "The tool; lengths and angles as values with units (model_reference {\"section\": \"CAM: setups, operations and machines\"}). Milling tools on a mill, lathe tools on a lathe: the number is then the turret station (1 to 99), diameter the holder's size (a boring bar's diameter), flute_length the deepest the insert cuts (4 mm, a grooving insert's 5, a parting blade's 25 when left out), length the overhang (model_reference {\"section\": \"CAM: turning on a lathe\"})",
      "properties": {
        "cutting": {
          "description": "Its default {spindle_rpm, feed, plunge_feed}, values (a feed is a length per minute)",
          "type": "object"
        },
        "cutting_data": {
          "description": "Its speeds per work material, [{material, spindle_rpm, feed, plunge_feed}] in rpm and mm/min (cam_cutting_calculate's row), each by a cutting group's word, for every material cut like it; left out, the tool it replaces keeps its own",
          "items": {
            "type": "object"
          },
          "type": "array"
        },
        "design_cutting_data": {
          "description": "Its speeds for the design's materials with cutting values of their own, each by the material's id; never written into a tool library; left out, the tool it replaces keeps its own",
          "items": {
            "type": "object"
          },
          "type": "array"
        },
        "diameter": {
          "description": "Its cutting diameter: a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units (\"0.25 in\", \"thickness + 1\")",
          "type": [
            "number",
            "string"
          ]
        },
        "flute_length": {
          "description": "Its flute length; three diameters when left out: a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units (\"0.25 in\", \"thickness + 1\")",
          "type": [
            "number",
            "string"
          ]
        },
        "flutes": {
          "description": "Its number of flutes",
          "minimum": 1,
          "type": "integer"
        },
        "holder": {
          "description": "Its holder",
          "type": "string"
        },
        "insert": {
          "description": "A turning tool's or boring bar's insert and holder: {insert (an ISO insert code, \"CNMG 120408\"), holder (an ISO holder code, \"PCLNR 2525 M12\", or a boring bar's, \"S25S-PCLNR 12\"), tip_angle, approach_angle (degrees), hand (right, left, neutral)}, each optional; a typed value wins over the code's, and the insert code's corner radius is the nose radius when none is given (model_reference {\"section\": \"CAM: a turning tool's insert and holder\"})",
          "type": "object"
        },
        "length": {
          "description": "Its stick-out; the flute length and 5 mm when left out: a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units (\"0.25 in\", \"thickness + 1\")",
          "type": [
            "number",
            "string"
          ]
        },
        "min_bore": {
          "description": "The smallest bore (diameter) a boring bar or an inside grooving or threading tool goes into: cam_generate and cam_post say when an operation takes it into a narrower one: a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units (\"0.25 in\", \"thickness + 1\")",
          "type": [
            "number",
            "string"
          ]
        },
        "name": {
          "description": "Its name",
          "type": "string"
        },
        "number": {
          "description": "Its number",
          "maximum": 999,
          "minimum": 1,
          "type": "integer"
        },
        "offset": {
          "description": "A lathe tool's offset number on the controller (its geometry and wear offsets: station 3 with offset 13 posts T0313); its station's number when left out (model_reference {\"section\": \"CAM: a lathe tool's own offset number\"})",
          "maximum": 99,
          "minimum": 1,
          "type": "integer"
        },
        "shank_diameter": {
          "description": "Its shank's diameter: a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units (\"0.25 in\", \"thickness + 1\")",
          "type": [
            "number",
            "string"
          ]
        },
        "shape": {
          "description": "{\"kind\": \"flat\"}, {\"kind\": \"ball\"}, {\"kind\": \"bull\", \"corner_radius\"}, {\"kind\": \"drill\", \"point_angle\"}, {\"kind\": \"chamfer\", \"angle\", \"tip_diameter\"}, {\"kind\": \"engraver\", \"angle\", \"tip_diameter\"} or a router bit {\"kind\": \"router\", \"profile\" (straight, dovetail, chamfer, roundover, cove, ogee, bead or custom), \"radius\", \"angle\", \"quirk\", \"tip_diameter\" (cutting tip), \"bearing\" (guide diameter), \"points\" ([r, h] in mm of a custom profile)} on a mill; {\"kind\": \"turning\", \"nose_radius\"}, {\"kind\": \"boring\", \"nose_radius\"}, {\"kind\": \"grooving\", \"width\", \"nose_radius\", \"inside\"}, {\"kind\": \"parting\", \"width\"} or {\"kind\": \"threading\", \"angle\" (60), \"inside\"} on a lathe",
          "properties": {
            "kind": {
              "enum": [
                "flat",
                "ball",
                "bull",
                "drill",
                "chamfer",
                "engraver",
                "router",
                "turning",
                "boring",
                "grooving",
                "parting",
                "threading"
              ],
              "type": "string"
            }
          },
          "required": [
            "kind"
          ],
          "type": "object"
        }
      },
      "required": [
        "number",
        "shape",
        "diameter"
      ],
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "machine",
    "tool"
  ],
  "title": "cam_tool_put",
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

CAM: posts, machines and tool libraries

| Command | Fields | Result |
|---|---|---|
| `cam_tool_put` | `machine`, `tool`: `{number (1-999), name, shape, diameter, shank_diameter, flute_length (three diameters when left out), length (the stick-out; the flute length and 5 mm when left out), flutes, holder, cutting: {spindle_rpm, feed, plunge_feed} (a feed a length per minute), cutting_data ([{material, spindle_rpm, feed, plunge_feed}] in rpm and mm/min, as `cam_cutting_calculate` gives a tool's `row`; left out, the tool it replaces keeps its own), neck: {diameter, length}, tool_material ("hss" \| "cobalt" \| "carbide" \| "insert"), catalog: {vendor, part_number, notes}, insert, min_bore (the smallest bore, a diameter, a boring bar or an inside grooving or threading tool goes into; refused on other tools), offset}`, lengths and angles as values with units. A milling `shape`: `{"kind": "flat" \| "ball" \| "bull" (corner_radius) \| "drill" (point_angle) \| "chamfer" (angle, tip_diameter) \| "engraver" (angle, tip_diameter) \| "spot_drill" (point_angle) \| "countersink" (angle, tip_diameter) \| "tapered" (taper_angle, tip, tip_diameter) \| "face_mill" (corner_radius) \| "slot_mill" (corner_radius) \| "dovetail_mill" (angle) \| "lollipop" \| "tap" (pitch, left_hand, forming, tap_drill) \| "thread_mill" (angle, pitch, tip_radius, left_hand) \| "reamer" \| "counterbore" (pilot_diameter, pilot_length) \| "boring_head" (min_diameter, max_diameter) \| "probe" \| "router" (profile, radius, angle, quirk, tip_diameter, bearing, points)}` (the kinds: docs/cam.md "More milling kinds"; a router bit: [Router Edge: `router_edge`](#router-edge-router_edge)). Milling tools go on a mill, lathe tools on a lathe (their shapes, the turret station as `number`, `insert` and `offset`: [CAM: turning on a lathe](#cam-turning-on-a-lathe)). A `holder` naming a holder of the user's own brings a copy of it into the design (`cam.holders`), which the tool then uses before the library's | `{"tool"}` as kept, in mm and degrees; replaces the tool of its number; undo `Set CAM Tool` |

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

### CAM: turning on a lathe > Lathe tools

Lathe tools (`cam_tool_put`) go on a lathe only, milling tools on a mill
only (a lathe with live tools also takes milling tools as its live tools,
[CAM: live tools on a lathe's C axis](#cam-live-tools-on-a-lathes-c-axis)).
Their `shape`:

| Shape (`kind`) | Fields |
|---|---|
| `turning` | `nose_radius` |
| `boring` | `nose_radius` |
| `grooving` | `width`, `nose_radius`, `inside` |
| `parting` | `width` |
| `threading` | `angle` (60 when left out; more than 0 and less than 120: "Tool 3's thread angle must be between 0 and 120 degrees."), `inside`, `tip_radius` (a partial-profile insert's tip radius, zero or more: "Tool 3's tip radius must be zero or more."; a standard thread is cut deeper or shallower to suit it; left out: a full-profile insert, ground to the thread's own root) |

- `number`: the turret station, 1 to 99, written `T0101` with the same
  offset unless the tool has an `offset` of its own
  ([CAM: a lathe tool's own offset number](#cam-a-lathe-tools-own-offset-number)).

- `diameter`: the holder's size; a boring bar's diameter, which must fit
  the stock's bore.

- `flute_length`: the deepest the insert cuts (4 mm, a grooving insert's
  5 mm, a parting blade's 25 mm when left out).

- `length`: the overhang.

- A turning tool or boring bar may keep its insert and holder
  ([CAM: a turning tool's insert and holder](#cam-a-turning-tools-insert-and-holder)).

## CAM: a turning tool's insert and holder

A turning tool or boring bar (`cam_tool_put`'s `shape` `turning` or
`boring`) may keep its insert and holder. The tool takes `insert`:
`{insert, holder, tip_angle, approach_angle, hand}`, each optional:

- `insert`: an ISO insert code, `"CNMG 120408"` (shape, clearance,
  tolerance and type letters, then size, thickness and corner radius; a
  chip breaker after it is ignored). Shapes S, T, C, D, E, M, V and W
  are read; the others are refused ("Insert shape R is not supported yet
  (S, T, C, D, E, M, V and W are).").

- `holder`: an ISO holder code, `"PCLNR 2525 M12"` (`"PCLNR"` alone too),
  or a boring bar's, `"S25S-PCLNR 12"`: its insert shape, its style (the
  approach angle: L 95°, J 93°, V 72.5° and the rest) and its hand.

- `tip_angle`, `approach_angle` (degrees, values) and `hand` (`right`,
  `left`, `neutral`) typed over the codes' values, or alone without codes.

Refused, by `cam_tool_put` and `cam_tool_shape` alike: a holder that takes
another insert shape ("The holder PCLNR takes C inserts (rhombic 80), not
D (rhombic 55)."), a hand that is not the holder code's ("The holder PCLNR
2525 M12 is right hand, not left hand."), a boring bar's code on a turning
tool ("S25S-PCLNR 12 is a boring bar's code: a turning tool needs a
holder's code, like PCLNR 2525 M12."), a code that cannot be read (its
part named: "99 is not a corner radius code (00, 02, 04, 08, 12 and so
on)."), angles whose trailing edge turns into the work ("An insert of 80
degrees does not fit a holder of 107.5 degrees: …"), and an insert on
another kind of tool ("Only turning tools and boring bars take an insert
and a holder.").

## CAM: a lathe tool's own offset number

- **`cam_tool_put`** and the tools of **`cam_machine_put`** take `offset`
  (an integer, 1 to 99) on a lathe tool (`turning`, `boring`, `grooving`,
  `parting`, `threading`); left out, the tool takes its station's number.
  It is kept and saved with the tool (`"offset": 13` in the tool as
  `cam_machines` lists it, none when left out) and shown by
  `cam_tool_shape` as `cam_tool_put` would keep it.

## CAM: live tools on a lathe's C axis

- **Live tools** (`cam_tool_put`): on such a lathe the milling shapes
  (`flat`, `ball`, `bull`, `drill`, `chamfer`, `engraver`) are its live
  tools, on stations 1 to 99 ("Tool 120 is a live tool: its number is its
  turret station, 1 to 99."), with their milling values and `mount`:
  `"axial"` (along the spindle: the face; the default), `"radial"` (across
  it: the diameter) or `"head"` (the B head, [CAM: the Y axis and the B
  head on a lathe](#cam-the-y-axis-and-the-b-head-on-a-lathe)). A lathe
  without them takes lathe tools, and drills, spot drills, countersinks,
  reamers and taps without a `mount` (on the spindle's axis); `mount` on a mill or on a lathe
  tool is refused.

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

### Router Edge: `router_edge` > Router bits

A router bit is a body of revolution: its cutting edge is a half profile
in (r, h), r from the bit's axis and h up from the cutter's lowest point;
a bearing, when the bit has one, turns below the cutter and does not cut
(`core/cam/src/router.rs`, `RouterBit`). The profiles and the sizes each
uses (lengths in mm, the bearing by its diameter, zero or left out for
none):

- **The tip.** A chamfer or radius-sized bit's optional `tip_diameter`
  is the cutting diameter at the bottom of its profile, independent of
  its guide bearing. Without it the cutting edge starts at the bearing's
  diameter (zero for a bearingless bit), one quirk farther out on each
  side on a bead. The tool editor, `cam_tool_put` and the `router_edge`
  feature take it. A bearingless cutter with the matching tip follows all
  the modelled paths without changing their corners.

**In the tool library** (`cam_tool_put`, `cam_library_tool_put`; the
rows are in [CAM: posts, machines and tool
libraries](#cam-posts-machines-and-tool-libraries)): the shape `{"kind":
"router", "profile", "radius", "angle", "quirk", "tip_diameter",
"bearing", "points"}` (values with units, angles in degrees). A straight,
dovetail or chamfer bit's diameter is the tool's `diameter`; a
roundover's, cove's, ogee's, bead's or custom profile's cutting diameter
follows from its sizes (the tool's `diameter` 0 takes it; another value
is refused: "Tool 4's diameter must be its router bit's cutting diameter,
24.7 mm."). The tool's `flute_length` is the bit's cutting length (left
out: a straight bit's three diameters, a dovetail's one, the others'
profile height). The tool keeps `{"kind": "router", "bit": {...}}`, its
default name the profile's size and kind (`6 mm roundover bit`). A
straight router bit cuts in the milling operations as a flat end mill;
the shaped profiles cut only in [Router Edge milling](#router-edge-milling)
(another operation refuses them: "Tool 4 is a shaped router bit, which
only Router Edge milling cuts with.").

## CAM: the stock is a material of the design

**Which speeds.** An operation's empty speeds take its tool's
`cutting_data` row for the material's group, else the tool's `cutting`. A
material with numbers of its own takes the tool's row for that material
instead: `design_cutting_data: [{material: "<id>", spindle_rpm, feed,
plunge_feed}]` of `cam_tool_put`, left out to keep the tool's (a row of
`cutting_data` whose `material` is no cutting group is taken as one). Such
rows stay in the design: `cam_machine_to_library`, `cam_library_tool_put` and
`cam_tool_library_tool_put` leave them out and say so in `note`, and
`cam_design_tool_update` keeps the design's.
