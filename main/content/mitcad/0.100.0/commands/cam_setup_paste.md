{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_setup_paste",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/cam_setup_paste.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/cam_setup_paste.json)

CAM: Copies of operations and setups

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/cam_setup_paste.json)

## Native command JSON Schema

Makes a copy of a CAM setup with its operations, toolpath patterns and manual G-code, last among the setups, as one undo step: a setup of this design (setup) whole, or another design's (copied) without its bodies, fixtures, work zero and the operations' picks (a toolpath pattern's picked direction or axis comes in numbers; a pattern whose axis was not found is left out: patterns\_left\_out). What names an operation (a rest machining, a V-Carve Clearance, a pattern, manual G-code) names its copy. Give setup or copied. Result: setup (the copy's id), operations, follows\_none, needs\_picks, needs\_tabs and left\_out as cam\_operations\_paste gives them (model\_reference \{"section": "CAM: setups, operations and machines"\}) Its reference: model\_reference \{"command": "cam\_setup\_paste"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "cam_setup_paste" ` | Yes |  |  |
| ` copied ` | ` object ` | No | A setup of another design, whole as that design's cam\_setups gives it; its machine must be in this design or come as machine |  |
| ` machine ` | ` object ` | No | A machine with its tools put into the design first, as cam\_machine\_put puts it: the one the pasted operations cut on |  |
| ` name ` | ` string ` | No | The copy's name; the next free one when left out |  |
| ` setup ` | ` integer \| string ` | No | The setup of this design to copy: its id (a number) or its name |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "cam_setup_paste",
    "setup": 1
  },
  {
    "cmd": "cam_setup_paste",
    "copied": {
      "id": 1,
      "name": "Top",
      "operations": []
    },
    "name": "Top (copy)"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Makes a copy of a CAM setup with its operations, toolpath patterns and manual G-code, last among the setups, as one undo step: a setup of this design (setup) whole, or another design's (copied) without its bodies, fixtures, work zero and the operations' picks (a toolpath pattern's picked direction or axis comes in numbers; a pattern whose axis was not found is left out: patterns_left_out). What names an operation (a rest machining, a V-Carve Clearance, a pattern, manual G-code) names its copy. Give setup or copied. Result: setup (the copy's id), operations, follows_none, needs_picks, needs_tabs and left_out as cam_operations_paste gives them (model_reference {\"section\": \"CAM: setups, operations and machines\"}) Its reference: model_reference {\"command\": \"cam_setup_paste\"}.",
  "examples": [
    {
      "cmd": "cam_setup_paste",
      "setup": 1
    },
    {
      "cmd": "cam_setup_paste",
      "copied": {
        "id": 1,
        "name": "Top",
        "operations": []
      },
      "name": "Top (copy)"
    }
  ],
  "properties": {
    "cmd": {
      "const": "cam_setup_paste"
    },
    "copied": {
      "description": "A setup of another design, whole as that design's cam_setups gives it; its machine must be in this design or come as machine",
      "type": "object"
    },
    "machine": {
      "description": "A machine with its tools put into the design first, as cam_machine_put puts it: the one the pasted operations cut on",
      "type": "object"
    },
    "name": {
      "description": "The copy's name; the next free one when left out",
      "type": "string"
    },
    "setup": {
      "description": "The setup of this design to copy: its id (a number) or its name",
      "type": [
        "integer",
        "string"
      ]
    }
  },
  "required": [
    "cmd"
  ],
  "title": "cam_setup_paste",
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
| `cam_setup_paste` | `setup` (a setup of this design) or `copied` (another design's, whole as that design's `cam_setups` gives it), `name` (the copy's; the next free one when left out), `machine` | The same, `setup` the copy's id; the copy is the last setup; undo `Paste CAM Setup` |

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
