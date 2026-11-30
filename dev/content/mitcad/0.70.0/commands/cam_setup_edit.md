{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "cam_setup_edit",
  "type": "reference",
  "url": "/mitcad/0.70.0/commands/cam_setup_edit.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.70.0/commands/cam_setup_edit.json)

CAM: setups, operations and machines

[Schema-only JSON](../../../../mitcad/0.70.0/schemas/cam_setup_edit.json)

## Native command JSON Schema

Changes a CAM setup's fields; \{"visible"\} alone shows or hides its toolpaths. Its reference: model\_reference \{"command": "cam\_setup\_edit"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changes ` | ` object ` | Yes | The fields to set; each field optional, those given are set (model\_reference \{"section": "CAM: setups, operations and machines"\}) |  |
| ` cmd ` | ` "cam_setup_edit" ` | Yes |  |  |
| ` setup ` | ` integer \| string ` | Yes | The setup: its id (a number) or its name |  |


### Structure: ` changes `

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
    "changes": {
      "dialect": null,
      "work_offset": 2
    },
    "cmd": "cam_setup_edit",
    "setup": 1
  },
  {
    "changes": {
      "visible": false
    },
    "cmd": "cam_setup_edit",
    "setup": "Top"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes a CAM setup's fields; {\"visible\"} alone shows or hides its toolpaths. Its reference: model_reference {\"command\": \"cam_setup_edit\"}.",
  "examples": [
    {
      "changes": {
        "dialect": null,
        "work_offset": 2
      },
      "cmd": "cam_setup_edit",
      "setup": 1
    },
    {
      "changes": {
        "visible": false
      },
      "cmd": "cam_setup_edit",
      "setup": "Top"
    }
  ],
  "properties": {
    "changes": {
      "additionalProperties": false,
      "description": "The fields to set; each field optional, those given are set (model_reference {\"section\": \"CAM: setups, operations and machines\"})",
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
    },
    "cmd": {
      "const": "cam_setup_edit"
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
    "changes"
  ],
  "title": "cam_setup_edit",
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
| `cam_setup_edit` | `setup` (id or name), `changes` (the fields of `cam_setup_add`; `machine`, `dialect` and `placement` null to clear) | `{}`; undo `Edit CAM Setup`; `{"visible"}` alone: undo `Hide <setup>` / `Show <setup>`, none when unchanged |

## CAM: setups, operations and machines

- **Eye** (`visible`, default true; the file writes it only when false):
  the setup's toolpaths drawn in the view, the Browser's eye, kept in the
  design. `cam_setup_edit` with `{"visible"}` alone is one undo step
  named as a body's eye (`Hide Setup 1`, `Show Setup 1`), checks nothing
  else and marks no toolpath out of date; `cam_setups` reports it on
  every setup.
