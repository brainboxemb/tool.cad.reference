{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_set_visibility_state",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_set_visibility_state.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_set_visibility_state.json)

2D drafting \> Dynamic blocks and external references \> \`drafting\_set\_visibility\_state\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_set_visibility_state.json)

## Native command JSON Schema

Sets the visibility state a dynamic block's reference shows (mitcad#4755), one undo step: the reference then shows a new anonymous block of the dynamic block's entities that the state shows; the state's name is written into the reference's own record, or MitCad's extended data when it has none. Its other dynamic values (distances, flips, mitcad#5191) are kept. The states: drafting\_dynamic\_blocks. Result: drawing, reference, state, representation (the anonymous block), record, reset. Its reference: model\_reference \{"command": "drafting\_set\_visibility\_state"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_set_visibility_state" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` reference ` | ` string ` | Yes | The dynamic block's reference, by its handle |  |
| ` state ` | ` string ` | Yes | The visibility state, by its name (any case) |  |
| ` sheet ` | ` integer ` | No | A sheet (from 0): the reference is in its paper space; left out, in the model space | minimum: ` 0 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_set_visibility_state",
    "drawing": "D1",
    "reference": "2A0",
    "state": "Open"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets the visibility state a dynamic block's reference shows (mitcad#4755), one undo step: the reference then shows a new anonymous block of the dynamic block's entities that the state shows; the state's name is written into the reference's own record, or MitCad's extended data when it has none. Its other dynamic values (distances, flips, mitcad#5191) are kept. The states: drafting_dynamic_blocks. Result: drawing, reference, state, representation (the anonymous block), record, reset. Its reference: model_reference {\"command\": \"drafting_set_visibility_state\"}.",
  "examples": [
    {
      "cmd": "drafting_set_visibility_state",
      "drawing": "D1",
      "reference": "2A0",
      "state": "Open"
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_set_visibility_state"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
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
    "state": {
      "description": "The visibility state, by its name (any case)",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "reference",
    "state"
  ],
  "title": "drafting_set_visibility_state",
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

#### `drafting_set_visibility_state`

```json
{"cmd": "drafting_set_visibility_state", "drawing": "D1", "reference": "2A0",
 "state": "Open"}
```

Sets the visibility state a dynamic block's reference (in the model
space, or `sheet`'s paper space) shows, one undo step: the reference
then shows a new anonymous block (`*U…`, tagged `AcDbBlockRepBTag`) of
the dynamic block's entities that the visibility parameter does not
govern or the state shows. The state's name is written into the
reference's `ACAD_ENHANCEDBLOCKDATA` record that named its former state;
a reference without one gets MitCad's extended data
`MITCAD_VISIBILITY_STATE` (1000, the name). Its other dynamic values (a
stretched length, a flip) are kept, built again with the
new state. Answer: `drawing`, `reference`, `state`, `representation`,
`record` (the drawing's own record written), `reset` (a value MitCad
cannot build gave way to the block's own). Refused in words for another
entity, a block without visibility states MitCad reads, and a name the
block has no state of.

**On the command line** (`drafting_command_line`): **Attach External
Reference** (`xattach`, `XA`), **External References** (`xref`, `XR`:
Attach, Reload, Bind, Detach) and **Visibility State**
(`visibility_state`), steps in `app/COMMANDS.md` ("2D drafting: external
references and visibility states"). The external reference commands read
files only when the input carries `base`, the design's folder (empty:
none, absolute paths only); `drafting_command_line` with `base` is file
IO, which the app gives and MCP refuses.

Code: `core/drafting/src/xref.rs`, `core/drafting/src/dynamic.rs`,
`core/drafting/src/dxf/write.rs` and `write/tables.rs` (no entities of
an external reference, the dependent flags), `core/drafting/src/dxf/read.rs`
(the overlay flag), `core/model-api/src/drafting_xref.rs`,
`core/mcp/src/schemas/drafting_xref.rs`, `core/drafting/src/dynamic/state.rs`,
`core/drafting/src/command/xref_cmds.rs`. Tests:
`core/drafting/src/xref/tests.rs`, `core/drafting/src/dynamic/tests.rs`
(with `MITCAD_DWG_SAMPLES` the sample drawings' visibility parameters),
`core/model-tests/api/src/drafting_xref_4755_tests.rs`, the UI test
`tools/ui-scripts/drafting-xref-clip-edit.mitcad-ui` (a drawing attached
in the app).
