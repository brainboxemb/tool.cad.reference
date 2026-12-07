{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "cam_tool_put",
  "type": "reference",
  "url": "/mitcad/0.83.0/commands/cam_tool_put.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.83.0/commands/cam_tool_put.json)

CAM: setups, operations and machines

[Schema-only JSON](../../../../mitcad/0.83.0/schemas/cam_tool_put.json)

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
| `cam_tool_put` | `machine`, `tool`: `{number (1-999), name, shape: {"kind": "flat" \| "ball" \| "bull" (corner_radius) \| "drill" (point_angle) \| "chamfer" (angle, tip_diameter) \| "engraver" (angle, tip_diameter) \| "router" (profile, radius, angle, quirk, bearing, points: see "Router Edge and router bits")}, diameter, shank_diameter, flute_length (three diameters), length (stick-out: the flutes and 5 mm), flutes, holder, cutting: {spindle_rpm, feed, plunge_feed}}`, lengths as values with units | `{"tool"}` as kept, in mm and degrees; replaces the tool of its number; undo `Set CAM Tool` |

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
| `cam_tool_shape` | `tool` (as `cam_tool_put`'s) | `{tool, back_angle, insert, holder, nose_radius_from_code, outline: {insert, holder}}`: the tool as `cam_tool_put` would keep it, resolved by the same rules; for a turning tool or boring bar with an insert, its back angle (180 − approach − tip, degrees: the steepest wall falling towards the chuck it can follow down without its trailing edge cutting the wall behind it), the codes as read (`insert`: `{text, shape, shape_name, tip_angle, clearance, edge_length, inscribed_circle, thickness, nose_radius}`, `holder`: `{text, bar, clamping, shape, style, approach_angle, hand, size}`, null without a code), whether the nose radius is the insert code's, and the outline of the insert and of its holder as `[x, z]` polygons from the controlled point: a boring bar below the axis (the bore's side), a left-hand tool towards −Z. Only `tool` without the rest for other tools. Nothing is kept, and the design is unchanged |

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
| `cam_machines_put` | `machines` (each as `cam_machine_put` takes it), `renumbered` (`[{machine, from, to}]`: tools given another number), `take_waiting` (numbers) | `{machines: [ids]}`: every machine put, replacing the one of its id, as one undo step `Set CAM Machines`, or none when one is refused. The operations of the setups on a machine that cut with a renumbered tool (`tool`, a rest machining's `from_tool`) follow it to its new number. Refused: a renumber whose new number an operation uses that does not follow ("An operation uses a number a renumbered tool would take: it would then cut with that tool. Choose other numbers."), unless that number is in `take_waiting` (the user was asked); a `to` the machine has no tool of; one tool renumbered twice; the same machine twice |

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
