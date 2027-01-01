{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_layer_previous",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_layer_previous.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_layer_previous.json)

2D drafting \> Layers, line types and the Properties palette \> \`drafting\_layer\_previous\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_layer_previous.json)

## Native command JSON Schema

Layer Previous (mitcad#4743): gives a drawing's layers back the states (on, frozen, locked, plot, color, line type, line weight) and the current layer they had before the last change of their states in this session, in one undo step; names and new layers stay. Result: drawing, previous (how many more steps back there are). Its reference: model\_reference \{"command": "drafting\_layer\_previous"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_layer_previous" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_layer_previous",
    "drawing": "D1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Layer Previous (mitcad#4743): gives a drawing's layers back the states (on, frozen, locked, plot, color, line type, line weight) and the current layer they had before the last change of their states in this session, in one undo step; names and new layers stay. Result: drawing, previous (how many more steps back there are). Its reference: model_reference {\"command\": \"drafting_layer_previous\"}.",
  "examples": [
    {
      "cmd": "drafting_layer_previous",
      "drawing": "D1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_layer_previous"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "drafting_layer_previous",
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

#### `drafting_layer_previous`

```json
{"cmd": "drafting_layer_previous", "drawing": "D1"}
```

- Gives the layers back their states (on, frozen, locked, plot, color,
  line type, line weight) and the current layer as they were before the
  last change of states; names and new layers stay. Answer: `drawing`,
  `previous` (how many more steps back there are).


#### 2D drafting > Layer delete, merge and states > `drafting_layer_state`

A drawing's saved layer states, by `operation`:

- `restore`: on each of the state's layers the drawing has, the
  `properties` given (`on`, `frozen`, `locked`, `plot`, `vp_freeze`,
  `color`, `linetype`, `lineweight`, `transparency`, `plot_style`), or
  those it was saved with; the state's current layer made current when
  the drawing has it and it is not frozen; the current layer never
  frozen. `turn_off_others`: the layers the state does not have turned
  off, else left as they are. With `view`, its VP Freeze frozen and
  thawed in that viewport. One change `drafting_layer_previous` gives
  back. Answer: `state`, `layers` (how many it set), `turned_off`,
  `message`.

#### 2D drafting > Layer delete, merge and states > `drafting_all_layers`

Thaws (`thaw`), turns on (`on`) or unlocks (`unlock`) every layer: one
change `drafting_layer_previous` gives back (none when every layer is so
already). Answer: `drawing`, `layers` (the handles changed). Undo labels
`Thaw all layers of Drawing1`, `Turn all layers on of Drawing1`,
`Unlock all layers of Drawing1`.
