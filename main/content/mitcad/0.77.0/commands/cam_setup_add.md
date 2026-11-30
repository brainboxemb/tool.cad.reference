{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "cam_setup_add",
  "type": "reference",
  "url": "/mitcad/0.77.0/commands/cam_setup_add.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.77.0/commands/cam_setup_add.json)

CAM: setups, operations and machines

[Schema-only JSON](../../../../mitcad/0.77.0/schemas/cam_setup_add.json)

## Native command JSON Schema

Adds a CAM setup: one clamping of the stock. Result: setup (its id). Its reference: model\_reference \{"command": "cam\_setup\_add"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "cam_setup_add" ` | Yes |  |  |
| ` setup ` | ` object ` | No | The setup's fields; left out: every default; each field optional, those given are set (model\_reference \{"section": "CAM: setups, operations and machines"\}) |  |


### Structure: ` setup `

- ` bodies ` — ` array<not specified> `: The bodies it machines: a body id ("F2.b0") or \{"body", "occurrence"\}; empty: every body but the stock body
- ` dialect ` — ` string \| null `: The post-processor's dialect instead of the machine's; null clears it
- ` machine ` — ` string \| null `: One of the design's machines by its id; null clears it; default the design's only machine
- ` name ` — ` string `: Its name; default Setup \<n\>
- ` placement ` — ` array \| null `: Where the work zero is in machine coordinates \[x, y, z\] (mm), for the machine check; null clears it; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` post ` — ` object `: The post settings (units: millimetres or inches, canned\_cycles, comments, ...)
- ` probe_work_zero ` — ` boolean `: Probe the work zero before cutting
- ` safe_height ` — ` number \| string `: The safe height above the stock; default 15 mm: a number in mm, mm/min, rpm or degrees (the design's units), or an expression with units ("0.25 in", "thickness + 1")
- ` stock ` — ` object `: \{"kind": "around\_bodies", "side", "top", "bottom"\} (margins) or \{"kind": "body", "body", "occurrence"\}
- ` visible ` — ` boolean `: Its toolpaths shown (the Browser's eye); default true
- ` wcs ` — ` object `: The work coordinates: origin (\{"kind": "stock", "corner"\} or \{"kind": "point", "at"\}), z (a face, plane or axis reference), x (an axis reference), z\_occurrence, x\_occurrence
- ` work_offset ` — ` integer `: The work offset, 1-6 (G54-G59); default 1; minimum: ` 1 `; maximum: ` 6 `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "cam_setup_add",
    "setup": {
      "name": "Top",
      "safe_height": 10
    }
  },
  {
    "cmd": "cam_setup_add"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a CAM setup: one clamping of the stock. Result: setup (its id). Its reference: model_reference {\"command\": \"cam_setup_add\"}.",
  "examples": [
    {
      "cmd": "cam_setup_add",
      "setup": {
        "name": "Top",
        "safe_height": 10
      }
    },
    {
      "cmd": "cam_setup_add"
    }
  ],
  "properties": {
    "cmd": {
      "const": "cam_setup_add"
    },
    "setup": {
      "additionalProperties": false,
      "description": "The setup's fields; left out: every default; each field optional, those given are set (model_reference {\"section\": \"CAM: setups, operations and machines\"})",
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
          "description": "The post settings (units: millimetres or inches, canned_cycles, comments, ...)",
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
        "visible": {
          "description": "Its toolpaths shown (the Browser's eye); default true",
          "type": "boolean"
        },
        "wcs": {
          "description": "The work coordinates: origin ({\"kind\": \"stock\", \"corner\"} or {\"kind\": \"point\", \"at\"}), z (a face, plane or axis reference), x (an axis reference), z_occurrence, x_occurrence",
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
    }
  },
  "required": [
    "cmd"
  ],
  "title": "cam_setup_add",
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
| `cam_setup_add` | `setup`: `{name, bodies, stock, wcs, work_offset (1-6: G54-G59), safe_height, machine, dialect, post, probe_work_zero, placement, visible}`, each optional (`Setup <n>`, the design's only machine, 15 mm above the stock, shown) | `{"setup": id}`; undo `Add CAM Setup`. Refused: an unknown machine, a body not at the marker, a reference or value that does not resolve, an occurrence that is gone or missing (a component placed twice) |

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
