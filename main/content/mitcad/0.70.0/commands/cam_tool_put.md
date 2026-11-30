{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "cam_tool_put",
  "type": "reference",
  "url": "/mitcad/0.70.0/commands/cam_tool_put.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.70.0/commands/cam_tool_put.json)

CAM: setups, operations and machines

[Schema-only JSON](../../../../mitcad/0.70.0/schemas/cam_tool_put.json)

## Native command JSON Schema

Puts a tool into a machine's tool library, replacing the tool of its number. Result: tool (as kept, in mm and degrees). Its reference: model\_reference \{"command": "cam\_tool\_put"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "cam_tool_put" ` | Yes |  |  |
| ` machine ` | ` string ` | Yes | The machine's id | minLength: ` 1 ` |
| ` tool ` | ` object ` | Yes | The tool; lengths and angles as values with units (model\_reference \{"section": "CAM: setups, operations and machines"\}) |  |


### Structure: ` tool `

- ` cutting ` — ` object `: Its default \{spindle\_rpm, feed, plunge\_feed\}, values (a feed is a length per minute)
- ` diameter ` — ` number \| string ` (required in this object): Its cutting diameter: a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units ("0.25 in", "thickness + 1")
- ` flute_length ` — ` number \| string `: Its flute length; three diameters when left out: a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units ("0.25 in", "thickness + 1")
- ` flutes ` — ` integer `: Its number of flutes; minimum: ` 1 `
- ` holder ` — ` string `: Its holder
- ` length ` — ` number \| string `: Its stick-out; the flute length and 5 mm when left out: a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units ("0.25 in", "thickness + 1")
- ` name ` — ` string `: Its name
- ` number ` — ` integer ` (required in this object): Its number; minimum: ` 1 `; maximum: ` 999 `
- ` shank_diameter ` — ` number \| string `: Its shank's diameter: a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units ("0.25 in", "thickness + 1")
- ` shape ` — ` object ` (required in this object): \{"kind": "flat"\}, \{"kind": "ball"\}, \{"kind": "bull", "corner\_radius"\}, \{"kind": "drill", "point\_angle"\}, \{"kind": "chamfer", "angle", "tip\_diameter"\} or \{"kind": "engraver", "angle", "tip\_diameter"\}
    - ` kind ` — ` string ` (required in this object): enum: ` ["flat", "ball", "bull", "drill", "chamfer", "engraver"] `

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
      "description": "The tool; lengths and angles as values with units (model_reference {\"section\": \"CAM: setups, operations and machines\"})",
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
        "shank_diameter": {
          "description": "Its shank's diameter: a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units (\"0.25 in\", \"thickness + 1\")",
          "type": [
            "number",
            "string"
          ]
        },
        "shape": {
          "description": "{\"kind\": \"flat\"}, {\"kind\": \"ball\"}, {\"kind\": \"bull\", \"corner_radius\"}, {\"kind\": \"drill\", \"point_angle\"}, {\"kind\": \"chamfer\", \"angle\", \"tip_diameter\"} or {\"kind\": \"engraver\", \"angle\", \"tip_diameter\"}",
          "properties": {
            "kind": {
              "enum": [
                "flat",
                "ball",
                "bull",
                "drill",
                "chamfer",
                "engraver"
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
| `cam_tool_put` | `machine`, `tool`: `{number (1-999), name, shape: {"kind": "flat" \| "ball" \| "bull" (corner_radius) \| "drill" (point_angle) \| "chamfer" (angle, tip_diameter) \| "engraver" (angle, tip_diameter)}, diameter, shank_diameter, flute_length (three diameters), length (stick-out: the flutes and 5 mm), flutes, holder, cutting: {spindle_rpm, feed, plunge_feed}}`, lengths as values with units | `{"tool"}` as kept, in mm and degrees; replaces the tool of its number; undo `Set CAM Tool` |

## CAM: turning on a lathe

- **Lathe tools** (`cam_tool_put`, on a lathe only; milling tools on a
  mill only): `shape` `{"kind": "turning", "nose_radius"}`, `{"kind":
  "boring", "nose_radius"}`, `{"kind": "grooving", "width",
  "nose_radius", "inside"}`, `{"kind": "parting", "width"}`, `{"kind":
  "threading", "angle" (60), "inside"}`. The `number` is the turret
  station (1 to 99, written `T0101` with the same offset), `diameter` the
  holder's size (a boring bar's diameter: it must fit the stock's bore),
  `flute_length` the deepest the insert cuts (4 mm, a grooving insert's
  5, a parting blade's 25 when left out), `length` the overhang.
