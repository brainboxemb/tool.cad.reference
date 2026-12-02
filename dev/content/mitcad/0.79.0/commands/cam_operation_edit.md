{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "cam_operation_edit",
  "type": "reference",
  "url": "/mitcad/0.79.0/commands/cam_operation_edit.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.79.0/commands/cam_operation_edit.json)

CAM: setups, operations and machines

[Schema-only JSON](../../../../mitcad/0.79.0/schemas/cam_operation_edit.json)

## Native command JSON Schema

Changes a CAM operation's fields. Its reference: model\_reference \{"command": "cam\_operation\_edit"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changes ` | ` object ` | Yes | The fields to set; the optional values null to clear (model\_reference \{"section": "CAM: setups, operations and machines"\}) |  |
| ` cmd ` | ` "cam_operation_edit" ` | Yes |  |  |
| ` operation ` | ` integer ` | Yes | The operation's id | minimum: ` 0 ` |


### Structure: ` changes `

- ` auto_bottom_from_selection ` — ` boolean `: On a mill, resolve an empty Bottom for Contour and Drill from the selected geometry. Default true when adding these operations; edits preserve the saved choice unless given, and older operations preserve stock-bottom behavior until opted in.
- ` coolant ` — ` string `: The coolant; enum: ` ["off", "flood", "mist", "air"] `
- ` cutting ` — ` object `: \{spindle\_rpm, feed, plunge\_feed\}, values; the tool's where left out
- ` depths ` — ` object `: \{top, bottom, step\_down\}, values
- ` direction ` — ` string `: The cutting direction; enum: ` ["climb", "conventional"] `
- ` entry ` — ` object \| null `: \{"kind": "plunge"\}, \{"kind": "ramp", "angle"\} or \{"kind": "helix", "radius", "angle"\}; null clears it
- ` heights ` — ` object `: \{clearance, retract\}, values
- ` inputs ` — ` array<not specified> `: What it cuts: \{"kind": "stock"\}, \{"kind": "face", "body", "face"\}, \{"kind": "region", "sketch", "region"\}, \{"kind": "edges", "body", "edges"\}, \{"kind": "curves", "sketch", "curves"\} or \{"kind": "point", "at"\}, each but the stock with its occurrence
- ` kind ` — ` object `: \{"type": "facing"\}, \{"type": "contour", "side": "outside" \| "inside" \| "on"\}, \{"type": "pocket"\}, \{"type": "drill", "peck", "chip\_break", "canned\_cycle"\}, \{"type": "adaptive", "max\_engagement"\} (degrees, more than 0 and less than 180; 45 when left out) or \{"type": "rest", "from\_tool", "source"\} (source \{"kind": "bigger\_tool"\} by default, \{"kind": "previous\_operations"\} or \{"kind": "operation", "operation"\}: the stock as earlier operations of the setup cut it)
    - ` type ` — ` string ` (required in this object): enum: ` ["facing", "contour", "pocket", "drill", "adaptive", "rest"] `
- ` lead ` — ` object \| null `: Arcs into and out of a wall, \{radius\}; null clears it
- ` name ` — ` string `: Its name; default the kind's next (Pocket 2)
- ` spindle ` — ` string `: The spindle's direction; enum: ` ["cw", "ccw"] `
- ` stepover ` — ` number \| string `: The stepover of facing, pocket offset loops and the 3-axis operations; adaptive clearing and rest machining have none (null clears it): a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units ("0.25 in", "thickness + 1")
- ` stock_to_leave ` — ` number \| string `: The stock to leave (null clears it): a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units ("0.25 in", "thickness + 1")
- ` suppressed ` — ` boolean `: Suppressed
- ` tabs ` — ` object \| null `: Holding tabs of a contour, \{count, width, height\}; null clears them
- ` tool ` — ` integer `: The tool's number in the setup's machine's library; minimum: ` 1 `

### Upstream examples (not replay-verified)

```json
[
  {
    "changes": {
      "tabs": null,
      "tool": 2
    },
    "cmd": "cam_operation_edit",
    "operation": 4
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes a CAM operation's fields. Its reference: model_reference {\"command\": \"cam_operation_edit\"}.",
  "examples": [
    {
      "changes": {
        "tabs": null,
        "tool": 2
      },
      "cmd": "cam_operation_edit",
      "operation": 4
    }
  ],
  "properties": {
    "changes": {
      "additionalProperties": false,
      "description": "The fields to set; the optional values null to clear (model_reference {\"section\": \"CAM: setups, operations and machines\"})",
      "properties": {
        "auto_bottom_from_selection": {
          "description": "On a mill, resolve an empty Bottom for Contour and Drill from the selected geometry. Default true when adding these operations; edits preserve the saved choice unless given, and older operations preserve stock-bottom behavior until opted in.",
          "type": "boolean"
        },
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
          "description": "{\"type\": \"facing\"}, {\"type\": \"contour\", \"side\": \"outside\" | \"inside\" | \"on\"}, {\"type\": \"pocket\"}, {\"type\": \"drill\", \"peck\", \"chip_break\", \"canned_cycle\"}, {\"type\": \"adaptive\", \"max_engagement\"} (degrees, more than 0 and less than 180; 45 when left out) or {\"type\": \"rest\", \"from_tool\", \"source\"} (source {\"kind\": \"bigger_tool\"} by default, {\"kind\": \"previous_operations\"} or {\"kind\": \"operation\", \"operation\"}: the stock as earlier operations of the setup cut it)",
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
          "description": "The stepover of facing, pocket offset loops and the 3-axis operations; adaptive clearing and rest machining have none (null clears it): a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units (\"0.25 in\", \"thickness + 1\")",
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
    "cmd": {
      "const": "cam_operation_edit"
    },
    "operation": {
      "description": "The operation's id",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "operation",
    "changes"
  ],
  "title": "cam_operation_edit",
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
| `cam_operation_edit` | `operation`, `changes` (its fields; the optional values null to clear) | `{}`; undo `Edit CAM Operation` |

## CAM: setups, operations and machines

- **Automatic bottom for milling Contour and Drill:** an explicit
  `depths.bottom` always takes precedence. For a new operation, an empty
  bottom uses a common selected floor for Contour or a common identifiable
  blind-hole depth for Drill. An Outside Contour of the stock outline or
  a body's exterior top outline cuts to stock bottom. If the picks do
  not establish a single safe depth, set an explicit bottom. A saved operation without
  `auto_bottom_from_selection: true` keeps the legacy stock-bottom
  behavior. Set that field in `cam_operation_edit` to opt in. Leaving the
  field out of an edit preserves the saved setting.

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

## CAM: the Auto Bottom of an operation before it is kept

| Query | Fields | Result |
|---|---|---|
| `cam_auto_bottom` | `setup` (id or name), `operation` (its fields as `cam_operation_add` takes them, `kind` needed; with `edited`, the changes as `cam_operation_edit` takes them), `edited` (the id of the saved operation the fields change; a new operation when left out) | `{resolved_bottom, bottom_source}` (work Z in mm; `explicit`, `picked_floor`, `blind_hole`, `stock_cutout` or `legacy_stock_bottom`, the last with the saved operation's `warnings`); `{error}` when the picks do not establish a depth (the same words as Generate's); `{}` for other operations and on a lathe. Refused: an unknown setup or operation, a new operation without `kind` |

## CAM: the values of a milling operation's empty fields

| Query | Fields | Result |
|---|---|---|
| `cam_operation_auto` | `setup` (id or name), `operation` (the id of the operation edited; a new one when left out), `changes` (the fields of `cam_operation_add`'s `operation`, a new one's with `kind` and `tool`; of `cam_operation_edit` for an edited one) | `values`: `{field: entry}` for the fields that can be worked out now |

## CAM: Adaptive Clearing's maximum engagement, no stepover

- **`{"type": "adaptive", "max_engagement"}`:** the largest arc of the
  tool's circumference in the material, in degrees (a value or an
  expression, as the other CAM angles), more than 0 and less than 180.
  Left out (and not written then, so older designs read and write as
  before) it is the engine's 45. `cam_generate` passes it to the
  engine's adaptive pocket (`adaptive.max_engagement`); it is one of the
  operation's values, so a parameter's rename rewrites it and its value
  counts in the toolpath's fingerprint. `cam_operation_add` and
  `cam_operation_edit` refuse a value outside the range with "The
  maximum engagement must be more than 0 and less than 180 degrees."
  (an expression whose parameter later takes it out of the range fails
  its generation with the same words). A design file is read without
  this check, so a value out of range never keeps its CAM from opening.
