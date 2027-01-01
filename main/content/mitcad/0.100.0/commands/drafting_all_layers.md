{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_all_layers",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_all_layers.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_all_layers.json)

2D drafting \> Layer delete, merge and states \> \`drafting\_all\_layers\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_all_layers.json)

## Native command JSON Schema

Thaws, turns on or unlocks every layer of a drawing's 2D drafting (mitcad#5224: Thaw All Layers, Turn All Layers On, Unlock All Layers) in one undo step, one change drafting\_layer\_previous gives back. Result: drawing, layers (the handles changed). Its reference: model\_reference \{"command": "drafting\_all\_layers"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_all_layers" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` operation ` | ` string ` | Yes |  | enum: ` ["thaw", "on", "unlock"] ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_all_layers",
    "drawing": "D1",
    "operation": "thaw"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Thaws, turns on or unlocks every layer of a drawing's 2D drafting (mitcad#5224: Thaw All Layers, Turn All Layers On, Unlock All Layers) in one undo step, one change drafting_layer_previous gives back. Result: drawing, layers (the handles changed). Its reference: model_reference {\"command\": \"drafting_all_layers\"}.",
  "examples": [
    {
      "cmd": "drafting_all_layers",
      "drawing": "D1",
      "operation": "thaw"
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_all_layers"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "operation": {
      "enum": [
        "thaw",
        "on",
        "unlock"
      ],
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "operation"
  ],
  "title": "drafting_all_layers",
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

#### `drafting_all_layers`

```json
{"cmd": "drafting_all_layers", "drawing": "D1", "operation": "thaw"}
```

Thaws (`thaw`), turns on (`on`) or unlocks (`unlock`) every layer: one
change `drafting_layer_previous` gives back (none when every layer is so
already). Answer: `drawing`, `layers` (the handles changed). Undo labels
`Thaw all layers of Drawing1`, `Turn all layers on of Drawing1`,
`Unlock all layers of Drawing1`.

**On the command line** (`drafting_command_line`; the steps in
`app/COMMANDS.md`, "2D drafting: layer delete, merge, states and
tools"): **Layer** (`layer`, `LA`) offers `?`, Make, Set, New, Rename,
On, Off, Color, Line Type, Line Weight, Transparency, Plot, Freeze,
Thaw, Lock, Unlock, State (Save, Restore, Delete, Rename, Import, List)
and Description, one option after another until Enter; layers are typed
by name with the wildcards `*` and `?`, several separated by commas.
**Thaw All Layers** (`laythw`) and **Turn All Layers On** (`layon`) run
as they start. Of the selected entities' layers: **Layer Off**
(`layoff`), **Layer Freeze** (`layfrz`; in a model space viewport frozen
in that viewport only), **Layer Lock** (`laylck`), **Layer Unlock**
(`layulk`, an entity of a locked layer picked), **Layer Delete**
(`laydel`, erasing their entities after Yes), **Layer Merge** (`laymrg`,
into the layer of an entity picked, after Yes) and **Change to Current
Layer** (`laycur`). Each change of the layers' states is one change Layer
Previous gives back. A state saved through the command line in a model
space viewport keeps that viewport's frozen layers, and one restored
there gives them back to it; the response's `viewport_layers` (`freeze`,
`thaw`) says what a command froze and thawed in its viewport.

Code: `core/drafting/src/layers/manage.rs`,
`core/drafting/src/layers/states.rs`,
`core/drafting/src/command/layer_cmds.rs`,
`core/model-api/src/drafting_layers.rs`,
`core/model-api/src/drafting_line.rs`,
`core/mcp/src/schemas/drafting_layers.rs`. Tests:
`core/drafting/src/layers/tests.rs` (with the files a strict reader's
probe opens, written with `MITCAD_DXF_PROBE_DIR` set under `5224/`),
`core/model-tests/api/src/drafting_layers_5224_tests.rs`, the UI test
`tools/ui-scripts/drafting-layer-states.mitcad-ui`.
