{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_operations_paste",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/cam_operations_paste.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/cam_operations_paste.json)

CAM: Copies of operations and setups

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/cam_operations_paste.json)

## Native command JSON Schema

Puts copies of CAM operations into a setup, as one undo step: this design's (operations) with their picks (a points profile only within its setup), or another design's (copied) without what names something of that design (picks but the stock, holding tabs at picked positions, a points profile; an operation that cuts a Router Edge is left out). Copies made together follow each other (a rest machining its chosen operation, a V-Carve Clearance its V-Carve); beside its original a copy keeps following the same operation, else it follows none. Give operations or copied. Result: setup, operations (the copies' ids), and by name follows\_none (choose the operation to follow), needs\_picks, needs\_tabs, left\_out, patterns\_left\_out (a pasted setup's) (model\_reference \{"section": "CAM: setups, operations and machines"\}) Its reference: model\_reference \{"command": "cam\_operations\_paste"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "cam_operations_paste" ` | Yes |  |  |
| ` setup ` | ` integer \| string ` | Yes | The setup the copies go into: its id (a number) or its name |  |
| ` copied ` | ` array ` of (` object `) | No | Operations of another design, each whole as that design's cam\_operations gives it (its id is only for what follows it); its tool is a number on this setup's machine |  |
| ` index ` | ` integer ` | No | The first copy's place in the setup's order, from 0; last when left out | minimum: ` 0 ` |
| ` machine ` | ` object ` | No | A machine with its tools put into the design first, as cam\_machine\_put puts it: the one the pasted operations cut on |  |
| ` operations ` | ` array ` of (` integer `) | No | Operations of this design by their ids; pasted in their setups' order |  |


### Structure: ` copied `

- ` Array item ` — ` object `

### Structure: ` operations `

- ` Array item ` — ` integer `: minimum: ` 0 `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "cam_operations_paste",
    "operations": [
      3,
      4
    ],
    "setup": 2
  },
  {
    "cmd": "cam_operations_paste",
    "copied": [
      {
        "id": 3,
        "kind": {
          "type": "pocket"
        },
        "name": "Pocket 1",
        "tool": 1
      }
    ],
    "index": 0,
    "setup": 1
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Puts copies of CAM operations into a setup, as one undo step: this design's (operations) with their picks (a points profile only within its setup), or another design's (copied) without what names something of that design (picks but the stock, holding tabs at picked positions, a points profile; an operation that cuts a Router Edge is left out). Copies made together follow each other (a rest machining its chosen operation, a V-Carve Clearance its V-Carve); beside its original a copy keeps following the same operation, else it follows none. Give operations or copied. Result: setup, operations (the copies' ids), and by name follows_none (choose the operation to follow), needs_picks, needs_tabs, left_out, patterns_left_out (a pasted setup's) (model_reference {\"section\": \"CAM: setups, operations and machines\"}) Its reference: model_reference {\"command\": \"cam_operations_paste\"}.",
  "examples": [
    {
      "cmd": "cam_operations_paste",
      "operations": [
        3,
        4
      ],
      "setup": 2
    },
    {
      "cmd": "cam_operations_paste",
      "copied": [
        {
          "id": 3,
          "kind": {
            "type": "pocket"
          },
          "name": "Pocket 1",
          "tool": 1
        }
      ],
      "index": 0,
      "setup": 1
    }
  ],
  "properties": {
    "cmd": {
      "const": "cam_operations_paste"
    },
    "copied": {
      "description": "Operations of another design, each whole as that design's cam_operations gives it (its id is only for what follows it); its tool is a number on this setup's machine",
      "items": {
        "type": "object"
      },
      "type": "array"
    },
    "index": {
      "description": "The first copy's place in the setup's order, from 0; last when left out",
      "minimum": 0,
      "type": "integer"
    },
    "machine": {
      "description": "A machine with its tools put into the design first, as cam_machine_put puts it: the one the pasted operations cut on",
      "type": "object"
    },
    "operations": {
      "description": "Operations of this design by their ids; pasted in their setups' order",
      "items": {
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "setup": {
      "description": "The setup the copies go into: its id (a number) or its name",
      "type": [
        "integer",
        "string"
      ]
    }
  },
  "required": [
    "cmd",
    "setup"
  ],
  "title": "cam_operations_paste",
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

CAM: Copies of operations and setups

| Command | Fields | Result |
|---|---|---|
| `cam_operations_paste` | `setup` (the setup the copies go into), `operations` (ids of this design's operations) or `copied` (another design's operations, each whole as that design's `cam_operations` gives it), `index` (the first copy's place; last when left out), `machine` (put into the design first, as `cam_machine_put` puts it) | `{setup, operations, follows_none, needs_picks, needs_tabs, left_out, patterns_left_out}`; undo `Paste CAM Operations` |

### CAM: setups, operations and machines > Duplicating an operation

`cam_operation_duplicate` puts a copy of an operation right after it in
its setup (or in another setup), to change and use again:

- A rest machining that follows a chosen operation, and a V-Carve
  Clearance, follow the same operation as the original; in another
  `setup` the copy follows none, and the user chooses one there. Several
  operations that follow each other are copied together by
  [`cam_operations_paste`](#cam-copies-of-operations-and-setups).

### CAM: points profiles for turning > Operations that follow a points profile

Turn Roughing and Turn Finishing take `turning.profile` (a profile's id;
the model's section when left out). The operation follows the profile on
its side (`outside` or `inside`) with the setup's stock and its own
limits, allowances and plunge, as it follows the model:

- **In another setup** the operation follows no profile: the ids are each
  setup's own, and another profile may have the same one there.
  `cam_operation_move`, `cam_operations_paste` and
  `cam_operation_duplicate` into another setup leave `turning.profile`
  out, and the first two name the operation in `needs_picks`, to choose
  its geometry; until then it follows the model. Its other values stay. A
  setup pasted whole (`cam_setup_paste`) brings its profiles, and its
  operations keep following them.

## CAM: Copies of operations and setups

```json
{"cmd": "cam_operations_paste", "setup": 2, "operations": [3, 4]}
{"cmd": "cam_setup_paste", "setup": 1, "name": "Setup 1 (copy)"}
```

Code: `core/model/src/cam/copied.rs` (`NewIds`, the one mapping of ids),
`core/model-cam/src/document/cam/paste.rs`. Tests:
`core/model-tests/cam/src/paste_6618_tests.rs`,
`tools/ui-cam-paste-test.sh`.
