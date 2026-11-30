{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "cam_operation_add",
  "type": "reference",
  "url": "/mitcad/0.77.0/commands/cam_operation_add.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.77.0/commands/cam_operation_add.json)

CAM: setups, operations and machines

[Schema-only JSON](../../../../mitcad/0.77.0/schemas/cam_operation_add.json)

## Native command JSON Schema

Adds an operation to a CAM setup. Result: operation (its id). Its reference: model\_reference \{"command": "cam\_operation\_add"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "cam_operation_add" ` | Yes |  |  |
| ` operation ` | ` object ` | Yes | The operation's fields: kind and tool needed; the optional values null to clear (model\_reference \{"section": "CAM: setups, operations and machines"\}) |  |
| ` setup ` | ` integer \| string ` | Yes | The setup: its id (a number) or its name |  |
| ` index ` | ` integer ` | No | Its place in the setup's order; last when left out | minimum: ` 0 ` |


### Structure: ` operation `

- ` coolant ` — ` string `: The coolant; enum: ` ["off", "flood", "mist", "air"] `
- ` cutting ` — ` object `: \{spindle\_rpm, feed, plunge\_feed\}, values; the tool's where left out
- ` depths ` — ` object `: \{top, bottom, step\_down\}, values
- ` direction ` — ` string `: The cutting direction; enum: ` ["climb", "conventional"] `
- ` entry ` — ` object \| null `: \{"kind": "plunge"\}, \{"kind": "ramp", "angle"\} or \{"kind": "helix", "radius", "angle"\}; null clears it
- ` heights ` — ` object `: \{clearance, retract\}, values
- ` inputs ` — ` array<not specified> `: What it cuts: \{"kind": "stock"\}, \{"kind": "face", "body", "face"\}, \{"kind": "region", "sketch", "region"\}, \{"kind": "edges", "body", "edges"\}, \{"kind": "curves", "sketch", "curves"\} or \{"kind": "point", "at"\}, each but the stock with its occurrence
- ` kind ` — ` object `: \{"type": "facing"\}, \{"type": "contour", "side": "outside" \| "inside" \| "on"\}, \{"type": "pocket"\}, \{"type": "drill", "peck", "chip\_break", "canned\_cycle"\}, \{"type": "adaptive"\} or \{"type": "rest", "from\_tool"\}
    - ` type ` — ` string ` (required in this object): enum: ` ["facing", "contour", "pocket", "drill", "adaptive", "rest"] `
- ` lead ` — ` object \| null `: Arcs into and out of a wall, \{radius\}; null clears it
- ` name ` — ` string `: Its name; default the kind's next (Pocket 2)
- ` spindle ` — ` string `: The spindle's direction; enum: ` ["cw", "ccw"] `
- ` stepover ` — ` number \| string `: The stepover (null clears it): a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units ("0.25 in", "thickness + 1")
- ` stock_to_leave ` — ` number \| string `: The stock to leave (null clears it): a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units ("0.25 in", "thickness + 1")
- ` suppressed ` — ` boolean `: Suppressed
- ` tabs ` — ` object \| null `: Holding tabs of a contour, \{count, width, height\}; null clears them
- ` tool ` — ` integer `: The tool's number in the setup's machine's library; minimum: ` 1 `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "cam_operation_add",
    "operation": {
      "inputs": [
        {
          "kind": "region",
          "region": "r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}",
          "sketch": "F1"
        }
      ],
      "kind": {
        "type": "pocket"
      },
      "stepover": 2.5,
      "tool": 1
    },
    "setup": 1
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds an operation to a CAM setup. Result: operation (its id). Its reference: model_reference {\"command\": \"cam_operation_add\"}.",
  "examples": [
    {
      "cmd": "cam_operation_add",
      "operation": {
        "inputs": [
          {
            "kind": "region",
            "region": "r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}",
            "sketch": "F1"
          }
        ],
        "kind": {
          "type": "pocket"
        },
        "stepover": 2.5,
        "tool": 1
      },
      "setup": 1
    }
  ],
  "properties": {
    "cmd": {
      "const": "cam_operation_add"
    },
    "index": {
      "description": "Its place in the setup's order; last when left out",
      "minimum": 0,
      "type": "integer"
    },
    "operation": {
      "additionalProperties": false,
      "description": "The operation's fields: kind and tool needed; the optional values null to clear (model_reference {\"section\": \"CAM: setups, operations and machines\"})",
      "properties": {
        "coolant": {
          "description": "The coolant",
          "enum": [
            "off",
            "flood",
            "mist",
            "air"
          ],
          "type": "string"
        },
        "cutting": {
          "description": "{spindle_rpm, feed, plunge_feed}, values; the tool's where left out",
          "type": "object"
        },
        "depths": {
          "description": "{top, bottom, step_down}, values",
          "type": "object"
        },
        "direction": {
          "description": "The cutting direction",
          "enum": [
            "climb",
            "conventional"
          ],
          "type": "string"
        },
        "entry": {
          "description": "{\"kind\": \"plunge\"}, {\"kind\": \"ramp\", \"angle\"} or {\"kind\": \"helix\", \"radius\", \"angle\"}; null clears it",
          "type": [
            "object",
            "null"
          ]
        },
        "heights": {
          "description": "{clearance, retract}, values",
          "type": "object"
        },
        "inputs": {
          "description": "What it cuts: {\"kind\": \"stock\"}, {\"kind\": \"face\", \"body\", \"face\"}, {\"kind\": \"region\", \"sketch\", \"region\"}, {\"kind\": \"edges\", \"body\", \"edges\"}, {\"kind\": \"curves\", \"sketch\", \"curves\"} or {\"kind\": \"point\", \"at\"}, each but the stock with its occurrence",
          "type": "array"
        },
        "kind": {
          "description": "{\"type\": \"facing\"}, {\"type\": \"contour\", \"side\": \"outside\" | \"inside\" | \"on\"}, {\"type\": \"pocket\"}, {\"type\": \"drill\", \"peck\", \"chip_break\", \"canned_cycle\"}, {\"type\": \"adaptive\"} or {\"type\": \"rest\", \"from_tool\"}",
          "properties": {
            "type": {
              "enum": [
                "facing",
                "contour",
                "pocket",
                "drill",
                "adaptive",
                "rest"
              ],
              "type": "string"
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        },
        "lead": {
          "description": "Arcs into and out of a wall, {radius}; null clears it",
          "type": [
            "object",
            "null"
          ]
        },
        "name": {
          "description": "Its name; default the kind's next (Pocket 2)",
          "type": "string"
        },
        "spindle": {
          "description": "The spindle's direction",
          "enum": [
            "cw",
            "ccw"
          ],
          "type": "string"
        },
        "stepover": {
          "description": "The stepover (null clears it): a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units (\"0.25 in\", \"thickness + 1\")",
          "type": [
            "number",
            "string"
          ]
        },
        "stock_to_leave": {
          "description": "The stock to leave (null clears it): a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units (\"0.25 in\", \"thickness + 1\")",
          "type": [
            "number",
            "string"
          ]
        },
        "suppressed": {
          "description": "Suppressed",
          "type": "boolean"
        },
        "tabs": {
          "description": "Holding tabs of a contour, {count, width, height}; null clears them",
          "type": [
            "object",
            "null"
          ]
        },
        "tool": {
          "description": "The tool's number in the setup's machine's library",
          "minimum": 1,
          "type": "integer"
        }
      },
      "type": "object"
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
    "operation"
  ],
  "title": "cam_operation_add",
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
| `cam_operation_add` | `setup`, `operation` (`kind` and `tool` needed; the fields above), `index` (last when left out) | `{"operation": id}`; named `Pocket 2` and the like unless `name`; undo `Add CAM Operation`. Refused: a tool the setup's machine lacks, an input whose body or sketch is not at the marker, tabs on another than a contour, a ramp or helix on facing or drilling |

## CAM: 3-axis operations

mitcad#1013, phase 3 (`core/cam/src/ops/surface.rs`, `raster.rs`,
`waterline.rs`, `roughing.rs`; `document/cam.rs`; the design in
[docs/cam.md](../../../docs/cam.md), "3-axis machining"): three operation
kinds of a setup that machine the bodies' surfaces from their triangle
meshes (each body meshed within 0.005 mm, `CAM_SURFACE_DEVIATION`, in the
setup's work coordinates), added and edited with `cam_operation_add` and
`cam_operation_edit` like the others.

## CAM: live tools on the sub-spindle

- **Operations** (`cam_operation_add`, `cam_operation_edit`): a live
  operation (`facing`, `contour`, `pocket`, `adaptive`, `drill`; `live`
  `face`, `diameter` or `plane`) takes `sub_spindle: true` after the
  setup's hand-over, as a turning operation does: it is computed the same
  way in the sub-spindle's work coordinates (the setup's turned round
  about its work X at the part's back: X as on the main spindle, Y and Z
  turned round, the zero on the axis at the part's back); its inputs are
  read there, its C is the angle there from its X towards its Y. The
  sub-spindle's operations, turning and live, come after the main
  spindle's. A milling operation that is not a live one is refused there:
  "On the sub-spindle an operation turns the part's back or cuts it with
  a live tool."
