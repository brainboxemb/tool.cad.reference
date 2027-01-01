{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_set_dynamic_value",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_set_dynamic_value.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_set_dynamic_value.json)

2D drafting \> Dynamic block values \> \`drafting\_set\_dynamic\_value\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_set_dynamic_value.json)

## Native command JSON Schema

Sets a dynamic block reference's value of a parameter of its block (mitcad#5191), one undo step, keeping its other values: a distance, an XY parameter's two, a flip's state, the visibility state or a lookup row. The reference then shows a new anonymous block with the parameters' actions applied; the value goes into the reference's own record, or MitCad's extended data when it has none. A value outside the parameter's list, a parameter the block's constraints drive and one whose actions MitCad does not apply are refused. The parameters and values: drafting\_dynamic\_blocks. Result: drawing, reference, parameter, value, representation (the anonymous block), record, reset. Its reference: model\_reference \{"command": "drafting\_set\_dynamic\_value"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_set_dynamic_value" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` parameter ` | ` string ` | Yes | The parameter, by its name or label (any case) |  |
| ` reference ` | ` string ` | Yes | The dynamic block's reference, by its handle |  |
| ` value ` | ` number ` \| ` array ` of (` number `) \| ` string ` | Yes | A distance, an XY parameter's \[horizontal, vertical\] distances, or a text: a flip's state (or 0, 1), a visibility state, a lookup row |  |
| ` sheet ` | ` integer ` | No | A sheet (from 0): the reference is in its paper space; left out, in the model space | minimum: ` 0 ` |


### Structure: ` value `

- ` anyOf 1 ` — ` number `
- ` anyOf 2 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `
- ` anyOf 3 ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_set_dynamic_value",
    "drawing": "D1",
    "parameter": "Door Size",
    "reference": "2A0",
    "value": 36
  },
  {
    "cmd": "drafting_set_dynamic_value",
    "drawing": "D1",
    "parameter": "Hinge",
    "reference": "2A0",
    "value": "Right"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets a dynamic block reference's value of a parameter of its block (mitcad#5191), one undo step, keeping its other values: a distance, an XY parameter's two, a flip's state, the visibility state or a lookup row. The reference then shows a new anonymous block with the parameters' actions applied; the value goes into the reference's own record, or MitCad's extended data when it has none. A value outside the parameter's list, a parameter the block's constraints drive and one whose actions MitCad does not apply are refused. The parameters and values: drafting_dynamic_blocks. Result: drawing, reference, parameter, value, representation (the anonymous block), record, reset. Its reference: model_reference {\"command\": \"drafting_set_dynamic_value\"}.",
  "examples": [
    {
      "cmd": "drafting_set_dynamic_value",
      "drawing": "D1",
      "parameter": "Door Size",
      "reference": "2A0",
      "value": 36
    },
    {
      "cmd": "drafting_set_dynamic_value",
      "drawing": "D1",
      "parameter": "Hinge",
      "reference": "2A0",
      "value": "Right"
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_set_dynamic_value"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "parameter": {
      "description": "The parameter, by its name or label (any case)",
      "type": "string"
    },
    "reference": {
      "description": "The dynamic block's reference, by its handle",
      "type": "string"
    },
    "sheet": {
      "description": "A sheet (from 0): the reference is in its paper space; left out, in the model space",
      "minimum": 0,
      "type": "integer"
    },
    "value": {
      "anyOf": [
        {
          "type": "number"
        },
        {
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        {
          "type": "string"
        }
      ],
      "description": "A distance, an XY parameter's [horizontal, vertical] distances, or a text: a flip's state (or 0, 1), a visibility state, a lookup row"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "reference",
    "parameter",
    "value"
  ],
  "title": "drafting_set_dynamic_value",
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

#### `drafting_set_dynamic_value`

```json
{"cmd": "drafting_set_dynamic_value", "drawing": "D1", "reference": "2A0",
 "parameter": "Door Size", "value": 36}
```

Sets a dynamic block reference's (in the model space, or `sheet`'s
paper space) value of a parameter, by its name or label in any case:
`value` a number for a linear parameter, `[horizontal, vertical]` for an
XY parameter, a flip's state by its name (or 0, 1), a visibility state
by its name, a lookup row by its cell of the lookup parameter's column
(the table's other columns then set their parameters). One undo step
(`Set Width to 36`): the reference shows a new anonymous block (`*U…`,
tagged `AcDbBlockRepBTag`) of the entities its visibility state shows,
with the actions of every parameter whose value is not the block's own
applied in the graph's order (move, stretch, flip, uniform scale), the
nodes they depend on moving with them, and a base point parameter
taking the block back to its base. The value goes into the reference's
record of the parameter, else MitCad's extended data
`MITCAD_DYNAMIC_VALUES` (per parameter 1071 its id, then 1040 a
distance, two 1040, or 1000 a text); the reference's other values and
its visibility state are kept.

Refused in words, nothing changed: another entity, a parameter the
block has not, a value outside the parameter's list (its block's own
value is always taken) or not more than zero, a constraint parameter
whose block's constraint group MitCad does not read or solve
(`The block's constraints drive “W”: MitCad does not set it.`; one it
solves is set, below), a row or state the parameter
has not, and a parameter with an action MitCad does not apply (a block
with an action not decoded). Answer: `drawing`,
`reference`, `parameter` (its name), `value` (as set), `representation`,
`record` (the drawing's own records took it), `reset` (a value MitCad
cannot build gave way to the block's own).

**On the command line** (`drafting_command_line`): **Dynamic Value**
(`dynamic_value`) asks `Select a dynamic block reference`, then
`Parameter` (the reference's settable parameters by their labels, the
first offered), then the value: a distance's listed values as options
(the one it holds offered), or a distance typed or measured; an XY
parameter's horizontal, then its vertical distance; a flip's states, the
visibility states or the lookup rows as options. Steps in
`app/COMMANDS.md` ("Dynamic block values").

Code: `core/drafting/src/dynamic/layout.rs`,
`core/drafting/src/dynamic/values.rs`,
`core/drafting/src/command/dynamic_cmd.rs`,
`core/model-api/src/drafting_dynamic.rs`,
`core/mcp/src/schemas/drafting_dynamic.rs`. Tests:
`core/drafting/src/dynamic/values_tests.rs`,
`core/model-tests/api/src/drafting_dynamic_5191_tests.rs` on
`tools/ui-scripts/drafting-dynamic-door.dxf` (written by
`drafting-dynamic-door.py`), the UI test
`tools/ui-scripts/drafting-dynamic-grips.mitcad-ui` on the same door.


### 2D drafting: a long multiline text panned > 2D drafting: a dynamic block's unread parameters

Adds to "Dynamic block values":
`drafting_set_dynamic_value` (and **Dynamic Value**, Grip Edit) naming a
parameter node the block holds but MitCad does not decode (by its name,
any case) refuses it by that name instead of as a parameter the block
has not, nothing changed: an aligned, linear, angular, radial or
diametric constraint parameter as
`The block's constraints drive “D1” in a form MitCad does not read: it is not set.`,
any other (a rotation, point, polar or array parameter, a node whose
data did not read in its layout) as
`MitCad does not read the block's parameter “Turn”: it is not set.`
A name no node has is refused as before
(`The block has no parameter “Depth”.`). `drafting_dynamic_blocks`
still lists such nodes in `nodes` and counts their classes in `kept`.
