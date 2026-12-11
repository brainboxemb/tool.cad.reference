{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "cam_tool_put",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/cam_tool_put.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/cam_tool_put.json)

CAM: setups, operations and machines

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/cam_tool_put.json)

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
- ` cutting_data ` — ` array ` of (` object `): Its speeds per work material, \[\{material, spindle\_rpm, feed, plunge\_feed\}\] in rpm and mm/min (cam\_cutting\_calculate's row); left out, the tool it replaces keeps its own
    - ` Array item ` — ` object `
- ` diameter ` — ` number \| string ` (required in this object): Its cutting diameter: a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units ("0.25 in", "thickness + 1")
- ` flute_length ` — ` number \| string `: Its flute length; three diameters when left out: a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units ("0.25 in", "thickness + 1")
- ` flutes ` — ` integer `: Its number of flutes; minimum: ` 1 `
- ` holder ` — ` string `: Its holder
- ` insert ` — ` object `: A turning tool's or boring bar's insert and holder: \{insert (an ISO insert code, "CNMG 120408"), holder (an ISO holder code, "PCLNR 2525 M12", or a boring bar's, "S25S-PCLNR 12"), tip\_angle, approach\_angle (degrees), hand (right, left, neutral)\}, each optional; a typed value wins over the code's, and the insert code's corner radius is the nose radius when none is given (model\_reference \{"section": "CAM: a turning tool's insert and holder (mitcad#2502)"\})
- ` length ` — ` number \| string `: Its stick-out; the flute length and 5 mm when left out: a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units ("0.25 in", "thickness + 1")
- ` name ` — ` string `: Its name
- ` number ` — ` integer ` (required in this object): Its number; minimum: ` 1 `; maximum: ` 999 `
- ` offset ` — ` integer `: A lathe tool's offset number on the controller (its geometry and wear offsets: station 3 with offset 13 posts T0313); its station's number when left out (model\_reference \{"section": "CAM: a lathe tool's own offset number (mitcad#2828)"\}); minimum: ` 1 `; maximum: ` 99 `
- ` shank_diameter ` — ` number \| string `: Its shank's diameter: a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units ("0.25 in", "thickness + 1")
- ` shape ` — ` object ` (required in this object): \{"kind": "flat"\}, \{"kind": "ball"\}, \{"kind": "bull", "corner\_radius"\}, \{"kind": "drill", "point\_angle"\}, \{"kind": "chamfer", "angle", "tip\_diameter"\}, \{"kind": "engraver", "angle", "tip\_diameter"\} or a router bit \{"kind": "router", "profile" (straight, dovetail, chamfer, roundover, cove, ogee, bead or custom), "radius", "angle", "quirk", "bearing" (its diameter), "points" (\[r, h\] in mm of a custom profile)\} on a mill; \{"kind": "turning", "nose\_radius"\}, \{"kind": "boring", "nose\_radius"\}, \{"kind": "grooving", "width", "nose\_radius", "inside"\}, \{"kind": "parting", "width"\} or \{"kind": "threading", "angle" (60), "inside"\} on a lathe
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
          "description": "Its speeds per work material, [{material, spindle_rpm, feed, plunge_feed}] in rpm and mm/min (cam_cutting_calculate's row); left out, the tool it replaces keeps its own",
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
          "description": "A turning tool's or boring bar's insert and holder: {insert (an ISO insert code, \"CNMG 120408\"), holder (an ISO holder code, \"PCLNR 2525 M12\", or a boring bar's, \"S25S-PCLNR 12\"), tip_angle, approach_angle (degrees), hand (right, left, neutral)}, each optional; a typed value wins over the code's, and the insert code's corner radius is the nose radius when none is given (model_reference {\"section\": \"CAM: a turning tool's insert and holder (mitcad#2502)\"})",
          "type": "object"
        },
        "length": {
          "description": "Its stick-out; the flute length and 5 mm when left out: a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units (\"0.25 in\", \"thickness + 1\")",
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
          "description": "A lathe tool's offset number on the controller (its geometry and wear offsets: station 3 with offset 13 posts T0313); its station's number when left out (model_reference {\"section\": \"CAM: a lathe tool's own offset number (mitcad#2828)\"})",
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
          "description": "{\"kind\": \"flat\"}, {\"kind\": \"ball\"}, {\"kind\": \"bull\", \"corner_radius\"}, {\"kind\": \"drill\", \"point_angle\"}, {\"kind\": \"chamfer\", \"angle\", \"tip_diameter\"}, {\"kind\": \"engraver\", \"angle\", \"tip_diameter\"} or a router bit {\"kind\": \"router\", \"profile\" (straight, dovetail, chamfer, roundover, cove, ogee, bead or custom), \"radius\", \"angle\", \"quirk\", \"bearing\" (its diameter), \"points\" ([r, h] in mm of a custom profile)} on a mill; {\"kind\": \"turning\", \"nose_radius\"}, {\"kind\": \"boring\", \"nose_radius\"}, {\"kind\": \"grooving\", \"width\", \"nose_radius\", \"inside\"}, {\"kind\": \"parting\", \"width\"} or {\"kind\": \"threading\", \"angle\" (60), \"inside\"} on a lathe",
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
| `cam_tool_put` | `machine`, `tool`: `{number (1-999), name, shape: {"kind": "flat" \| "ball" \| "bull" (corner_radius) \| "drill" (point_angle) \| "chamfer" (angle, tip_diameter) \| "engraver" (angle, tip_diameter) \| "spot_drill" (point_angle) \| "countersink" (angle, tip_diameter) \| "tapered" (taper_angle, tip, tip_diameter) \| "face_mill" (corner_radius) \| "slot_mill" (corner_radius) \| "dovetail_mill" (angle) \| "lollipop" \| "tap" (pitch, left_hand, forming, tap_drill) \| "thread_mill" (angle, pitch) \| "reamer" \| "counterbore" (pilot_diameter, pilot_length) \| "boring_head" (min_diameter, max_diameter) \| "probe" (see docs/cam.md "More milling kinds") \| "router" (profile, radius, angle, quirk, bearing, points: see "Router Edge and router bits")}, diameter, shank_diameter, flute_length (three diameters), length (stick-out: the flutes and 5 mm), flutes, holder, cutting: {spindle_rpm, feed, plunge_feed}, neck: {diameter, length}, tool_material ("hss" \| "cobalt" \| "carbide" \| "insert"), catalog: {vendor, part_number, notes}}`, lengths as values with units | `{"tool"}` as kept, in mm and degrees; replaces the tool of its number; undo `Set CAM Tool` |

## CAM: a turning tool's insert and holder

A turning tool or boring bar (`cam_tool_put`'s `shape` `turning` or
`boring`) may keep its insert and holder (GitHub mitcad/Mitcad#705). The
tool takes `insert`: `{insert, holder, tip_angle, approach_angle, hand}`,
each optional:

- `insert`: an ISO insert code, `"CNMG 120408"` (shape, clearance,
  tolerance and type letters, then size, thickness and corner radius; a
  chip breaker after it is ignored). Shapes S, T, C, D, E, M and V are
  read; the others are refused ("Insert shape R is not supported yet (S,
  T, C, D, E, M and V are).").

- `holder`: an ISO holder code, `"PCLNR 2525 M12"` (`"PCLNR"` alone too),
  or a boring bar's, `"S25S-PCLNR 12"`: its insert shape, its style (the
  approach angle: L 95°, J 93°, V 72.5° and the rest) and its hand.

- `tip_angle`, `approach_angle` (degrees, values) and `hand` (`right`,
  `left`, `neutral`) typed over the codes' values, or alone without codes.

Refused, by `cam_tool_put` and `cam_tool_shape` alike: a holder that takes
another insert shape ("The holder PCLNR takes C inserts (rhombic 80), not
D (rhombic 55)."), a hand that is not the holder code's ("The holder
PCLNR 2525 M12 is right hand, not left hand."), a boring bar's code on a
turning tool ("S25S-PCLNR 12 is a boring bar's code: a turning tool needs
a holder's code, like PCLNR 2525 M12."), a code that cannot be read (its
part named: "99 is not a corner radius code (00, 02, 04, 08, 12 and so
on)."), angles whose trailing edge turns into the work ("An insert of 80
degrees does not fit a holder of 107.5 degrees: …"), and an insert on another
kind of tool ("Only turning tools and boring bars take an insert and a
holder.").

| Query | Fields | Result |
|---|---|---|
| `cam_tool_shape` | `tool` (as `cam_tool_put`'s) | `{tool, back_angle, insert, holder, nose_radius_from_code, outline: {insert, holder}}`: the tool as `cam_tool_put` would keep it, resolved by the same rules; for a turning tool or boring bar with an insert, its back angle (180 − approach − tip, degrees: the steepest wall falling towards the chuck it can follow down without its trailing edge cutting the wall behind it), the codes as read (`insert`: `{text, shape, shape_name, tip_angle, clearance, edge_length, inscribed_circle, thickness, nose_radius}`, `holder`: `{text, bar, clamping, shape, style, approach_angle, hand, size}`, null without a code), whether the nose radius is the insert code's, and the outline of the insert and of its holder as `[x, z]` polygons from the controlled point: a boring bar below the axis (the bore's side), a left-hand tool towards −Z. For other tools only `tool`, and for a milling tool `profile`: its revolved outline as `[r, h]` points in millimetres from the tip up (tip, neck, shank; null for a router bit), `tool_holder`: its holder of the holder library as `cam_holders` gives it (null without one) and `holder_note`: a shank outside what the holder grips ("BT40-ER16-70 grips shanks of 1 to 10 mm, not 12 mm.") or a holder named in words ("Shrink fit is not in the holder library: the simulation draws the machine's spindle nose above the tool."), null otherwise. Nothing is kept, and the design is unchanged |
| `cam_tool_bodies` | `setup` | What Simulate's player draws for each operation's tool (simulation S4a): `{setup, operations: [{id, tool, body}]}`. `body` of a milling tool: `{kind: "mill", profile, flute_length, stick_out, holder, spindle}`: its revolved outline (`[r, h]` mm from the tip up, as `cam_tool_shape`'s `profile`), its holder of the holder library as `cam_holders` gives it (its outline from the holder's nose, which sits at the stick-out) or null (a holder of the user's own, TL6b: `{name, profile, gauge_length, nose_length, own: true, mesh: {vertices, triangles}}`, its picture the part's mesh as flat lists, `[x, y, h]` per vertex up from the nose's face, and no spindle nose), and without one the machine's spindle nose `{diameter, length}` (null when the machine has none). A turning tool or boring bar: `{kind: "turn", outline: {insert, holder}, inside, thickness, holder_size}`: the outlines as `cam_tool_shape`'s (`[x, z]` from the controlled point; an 80° insert in a 95° holder without codes), the insert's thickness (its code's, else 4.76 mm) and the holder's size (the tool's diameter). Other lathe tools and an operation whose tool is not in the library: null. Refused without a machine. Nothing is computed but the outlines |
| `cam_holders` | `name` (optional) | The holder library (docs/cam.md "The holder library"): `{holders, tapers, systems, max_gauge_length}`: the common holders, each `{name, taper, system, kind ("collet_chuck", "drill_chuck"), gauge_length, grips: [min, max], nose_length, profile}` (`profile`: the revolved outline, `[r, h]` mm from the holder's nose up to the gauge line, starting and ending on the axis), the tapers `{name, flange_diameter, flange_height, systems: [{name, min_gauge_length}]}` and the nose systems `{name, kind, nose_diameter, nose_length, grips}`. With `name` (`BT40-ER32-70`, any spelling): `{holder}`, the holder it makes; refused in words when the library cannot make it ("A BT40 ER32 holder needs a gauge length of 63.5 to 400 mm.") or the name is not written as taper, system and gauge length. `cam_tool_put` keeps such a name as the library writes it and refuses one the library cannot make ("Tool 1: The holder library has no ER50 on BT30: …"); any other holder name is kept as given. `own` (TL6b): the holders of the user's own saved from bodies, the design's then the user's library's not in it, each `{name, id, gauge_length, diameter, in_design, library ("design" or "user"), path}`; `own_folder`: the user's library's holders folder (`cam/holders`, made when the first is saved; null without a user library); with `name` one of them is given first (`{holder: {name, profile, gauge_length, own: true}}`, the name case and spaces free) |
| `cam_holder_from_body` | `body`, `deviation` (optional, mm) | `{name, gauge_length, diameter, outline, triangles}` (TL6b, Save as Holder…): the holder a body makes, modelled as it sits in the spindle (its axis on Z, the gauge line on the XY plane, the holder down along −Z; one drawn standing nose up on XY is turned over): `outline` its revolved outline below the gauge line, `[r, h]` mm up from the nose's face, starting and ending on the axis; `name` the body's. Meshed within `deviation`, else the finest of 0.01 to 0.2 mm whose mesh has at most 20,000 triangles. Refused in words when nothing is below the gauge line, it is not round about Z, or its mesh has more than 100,000 triangles. The design is unchanged |

## CAM: posts of your own and the changed lines of a repeat post

| Command | Fields | Result |
|---|---|---|
| `cam_my_post_put` | `id` (letters, digits, `_`, `-`), `post` (as `cam_my_post_template` gives it: `{format: "mitcad-cam-post", revision, version, name, base, milling \| turning}`) | `{controller: "my:<id>", version}`: kept in the design, replacing the post of that id; its version one up when it changed, the same when it did not; undo `Set CAM Post`. Refused in words: a post a newer MitCad saved ("This post was saved by a newer MitCad, which writes programs in ways this MitCad does not know: it refuses to post with it rather than write the program differently."), settings this MitCad does not know, a value in braces its part does not have, a character a controller does not read, a tape mark inside a line, more than 64 posts |
| `cam_my_post_delete` | `id` | `{}`; undo `Delete CAM Post`. Refused while a machine or a setup writes with it |
| `cam_post_record` | `setup` (id or name), `record` (`cam_post`'s `record`: `{dialect, units, program, choices, mitcad}`, with `text`, the program written, and `date`, `2026-12-01`) | `{}`: the program the setup's next `cam_post` compares with, replacing the earlier one (a text over 2 MB is kept by its fingerprint only); undo `Record Posted Program`. No input of the toolpaths: they stay up to date |
| `cam_my_post_from_library` | `library` (`user`, `project`), `id`, `project` (the project's folder) | `{controller}`: the library's post copied into the design as it is |
| `cam_my_post_to_library` | `id`, `library`, `project` | `{path}`: the design's post written to `cam/posts/<id>.json` of the library; the design is unchanged |
| `cam_holder_save` | `body`, `name`, `deviation` (optional), `replace` (optional) | `{id, name, path, gauge_length, diameter, replaced}` (TL6b): the body saved as a holder of the user's own to `cam/holders/<id>.json` of the user's library (`format: mitcad-cam-holder`: name, gauge length, outline and the body's mesh as `cam_holder_from_body` makes them; the mesh `{vertices, triangles}` packed as a point cloud's points are, base64 of little-endian f32 `x, y, h` and u32 corners), the id made from the name. A holder of that name (case and spaces free) is replaced only with `replace`; refused in words otherwise. The design is unchanged; a tool whose holder names it (`cam_tool_put`, a machine from a library) brings a copy into the design (`cam.holders`), which it then uses before the library's |

## CAM: a lathe tool's own offset number

- **`cam_tool_put`** and the tools of **`cam_machine_put`** take
  `offset` (an integer, 1 to 99) on a lathe tool (`turning`, `boring`,
  `grooving`, `parting`, `threading`); left out, the tool takes its
  station's number, as before. It is kept and saved with the tool (`"offset":
  13` in the tool as `cam_machines` lists it, none when left out) and
  shown by `cam_tool_shape` as `cam_tool_put` would keep it.

## CAM: machine libraries edited in place and tool tables

| Command | Fields | Result |
|---|---|---|
| `cam_library_put` | `library`, `project`, `machine` (as `cam_machine_put` takes it; its `origin` is not kept), `new` | `{path, version}`: the machine with its tools written as the next version of its file (version 1 of a new one), checked as `cam_machine_put` checks it, its tools kept by number. With `new` refused when the library has a machine of that id ("The library has a machine of that id already: replace it or add it as a copy.") |
| `cam_library_delete` | `library`, `project`, `id` | `{}`: the machine's file taken out ("The library has no such machine.") |
| `cam_library_tool_put` | `library`, `project`, `machine` (the library machine's id), `tool` (as `cam_tool_put` takes it, lengths with units) | `{tool, version}`: the tool as kept, replacing the one of its number; refused as `cam_tool_put` refuses (a lathe tool on a milling machine: "The machine Router takes milling tools only.") |
| `cam_library_tool_delete` | `library`, `project`, `machine`, `number` | `{version}`; "The machine has no tool 7." |
| `cam_tool_library_put` | `library`, `project`, `id`, `name`, `new`, `expected_version` | `{path, version}`: a new, empty standard library (`new`; "The tool library shop exists already.") or the library renamed |
| `cam_tool_library_delete` | `library`, `project`, `id` | `{}`: the standard library's file taken out; crib entries from it work on (`library_tool_gone`) |
| `cam_tool_library_tool_put` | `library`, `project`, `file`, `tool_id` (the tool replaced; a new tool with a new id when left out), `tool` (as `cam_tool_put` takes it; the number is not kept), `expected_version` | `{tool: {id, version, tool}, version}`: the tool's version counts up when it changed; milling tools only |
| `cam_tool_library_tool_delete` | `library`, `project`, `file`, `tool_id`, `expected_version` | `{version}` |
| `cam_crib_add` | `library`, `project`, `machine` (the library machine), `from: {library, file, tool}`, `number` (the next free one when left out), `expected_version` | `{number, version}`: the library tool as a numbered entry naming it (`source`); "The machine has a tool 2 already." |
| `cam_crib_update` | `library`, `project`, `machine`, `numbers` (every entry whose library changed when left out), `expected_version` | `{updated, version}`: the entries' fields they do not keep as their own copied from their library tools |
| `cam_crib_back_to_library` | `library`, `project`, `machine`, `number`, `field`, `expected_version` | `{version}`: the entry takes the library tool's value for `field` and keeps it as its own no longer |
| `cam_tool_library_from_cribs` | `library`, `project`, `file`, `name` and `new` (a new library), `groups` (each `[{machine, number}]`: the same tool in the cribs, none from a library yet), `expected_version` | `{file, version, tools: [id], linked, machines: [{machine, version}]}`: one library tool per group (the first member's values, the name most members have, the holder and speeds only when all agree) and every member linked to it, its values unchanged and the fields where it differs kept as its own. Refused: a member missing, from a library already, a lathe tool, in two groups, two of one machine in a group, or not the same tool as its group |
| `cam_design_tool_update` | `machine` (the design's), `numbers`, `project` | `{updated}`: the design's tools copied from the crib its machine came from; undo `Update CAM Tools` |
| `cam_machines_put` | `machines` (each as `cam_machine_put` takes it), `renumbered` (`[{machine, from, to}]`: tools given another number), `take_waiting` (numbers) | `{machines: [ids]}`: every machine put, replacing the one of its id, as one undo step `Set CAM Machines`, or none when one is refused. The operations of the setups on a machine that cut with a renumbered tool (`tool`, a rest machining's `from_tool`) follow it to its new number. Refused: a renumber whose new number an operation uses that does not follow ("An operation uses a number a renumbered tool would take: it would then cut with that tool. Choose other numbers."), unless that number is in `take_waiting` (the user was asked); a `to` the machine has no tool of; one tool renumbered twice; the same machine twice |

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

## Router Edge and router bits

**In the tool library** (`cam_tool_put`, `cam_library_tool_put`): the
shape `{"kind": "router", "profile", "radius", "angle", "quirk", "bearing",
"points"}` (values with units, angles in degrees). A straight, dovetail or
chamfer bit's diameter is the tool's `diameter`; a roundover's, cove's,
ogee's, bead's or custom profile's cutting diameter follows from its sizes
(the tool's `diameter` 0 takes it; another value than it is refused:
"Tool 4's diameter must be its router bit's cutting diameter, 24.7 mm.").
The tool's `flute_length` is the bit's cutting length (left out: a straight
bit's three diameters, a dovetail's one, the others' profile height). The
tool keeps `{"kind": "router", "bit": {...}}`, its default name the
profile's size and kind (`6 mm roundover bit`). A straight router bit cuts
in the milling operations as a flat end mill; the shaped profiles cut only
in Router Edge milling (section *Router Edge milling (mitcad#2604)*;
another operation refuses them: "Tool 4 is a shaped router bit, which
only Router Edge milling cuts with.").

## CAM: turning on a lathe

- **Lathe tools** (`cam_tool_put`, on a lathe only; milling tools on a
  mill only): `shape` `{"kind": "turning", "nose_radius"}`, `{"kind":
  "boring", "nose_radius"}`, `{"kind": "grooving", "width",
  "nose_radius", "inside"}`, `{"kind": "parting", "width"}`, `{"kind":
  "threading", "angle" (60), "inside", "tip_radius" (a partial-profile
  insert's tip radius: a standard thread is cut deeper or shallower to
  suit it; none: a full-profile insert)}`. The `number` is the turret
  station (1 to 99, written `T0101` with the same offset), `diameter` the
  "threading", "angle" (60), "inside"}`. The `number` is the turret
  station (1 to 99, written `T0101` with the same offset unless the tool
  has an `offset` of its own, 1 to 99: [CAM: a lathe tool's own offset
  number](commands.md#cam-a-lathe-tools-own-offset-number-mitcad2828)), `diameter` the
  holder's size (a boring bar's diameter: it must fit the stock's bore),
  `flute_length` the deepest the insert cuts (4 mm, a grooving insert's
  5, a parting blade's 25 when left out), `length` the overhang.

## CAM: live tools on a lathe's C axis

- **Live tools** (`cam_tool_put`): on such a lathe the milling shapes
  (`flat`, `ball`, `bull`, `drill`, `chamfer`, `engraver`) are its live
  tools, on stations 1 to 99, with their milling values and `mount`:
  `"axial"` (along the spindle: the face; the default) or `"radial"`
  (across it: the diameter). A lathe without them takes lathe tools only;
  `mount` on a mill or on a lathe tool is refused.

## CAM: the Y axis, the B head and the sub-spindle

- **Tools** (`cam_tool_put`): a live tool's `mount` may be `"head"`
  (the B head: the face, the diameter, planes and tilted planes; refused
  in an operation on a lathe without `b`).
