{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_edit_xref",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_edit_xref.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_edit_xref.json)

2D drafting \> References clipped, opened and edited \> \`drafting\_edit\_xref\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_edit_xref.json)

## Native command JSON Schema

Opens an external reference of a drawing's 2D drafting for editing in place (mitcad#5215), one undo step: the reference is hidden and its entities copied into the space where it shows them as the working set; every other entity of the drawing is locked (drawn faded, snapped to, but not selected, changed or erased) until drafting\_close\_xref\_edit. A nested reference is reached through nested. Saving it back writes the reference's file, which MCP refuses; MCP may discard the edit. Result: drawing, editing (block, name, path, reference, working). Its reference: model\_reference \{"command": "drafting\_edit\_xref"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_edit_xref" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` reference ` | ` string ` | Yes | The external reference picked, by its handle in the space |  |
| ` base ` | ` string ` | No | The design's folder, to check the reference's file first. File IO: MCP refuses it; leave it out |  |
| ` nested ` | ` array ` of (` string `) | No | Nested references under it to go through, outermost first, by their handles in the blocks holding them; the last is edited |  |
| ` sheet ` | ` integer ` | No | A sheet (from 0): the reference is in its paper space; left out, in the model space | minimum: ` 0 ` |
| ` unsaved ` | ` array ` of (` string `) | No | Drawing files open with changes not saved, which are refused; the app gives them |  |


### Structure: ` nested `

- ` Array item ` — ` string `

### Structure: ` unsaved `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_edit_xref",
    "drawing": "D1",
    "reference": "2A0"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Opens an external reference of a drawing's 2D drafting for editing in place (mitcad#5215), one undo step: the reference is hidden and its entities copied into the space where it shows them as the working set; every other entity of the drawing is locked (drawn faded, snapped to, but not selected, changed or erased) until drafting_close_xref_edit. A nested reference is reached through nested. Saving it back writes the reference's file, which MCP refuses; MCP may discard the edit. Result: drawing, editing (block, name, path, reference, working). Its reference: model_reference {\"command\": \"drafting_edit_xref\"}.",
  "examples": [
    {
      "cmd": "drafting_edit_xref",
      "drawing": "D1",
      "reference": "2A0"
    }
  ],
  "properties": {
    "base": {
      "description": "The design's folder, to check the reference's file first. File IO: MCP refuses it; leave it out",
      "type": "string"
    },
    "cmd": {
      "const": "drafting_edit_xref"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "nested": {
      "description": "Nested references under it to go through, outermost first, by their handles in the blocks holding them; the last is edited",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "reference": {
      "description": "The external reference picked, by its handle in the space",
      "type": "string"
    },
    "sheet": {
      "description": "A sheet (from 0): the reference is in its paper space; left out, in the model space",
      "minimum": 0,
      "type": "integer"
    },
    "unsaved": {
      "description": "Drawing files open with changes not saved, which are refused; the app gives them",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "reference"
  ],
  "title": "drafting_edit_xref",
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

#### `drafting_edit_xref`

```json
{"cmd": "drafting_edit_xref", "drawing": "D1", "reference": "2A0", "base": "C:/projects/house"}
{"cmd": "drafting_edit_xref", "drawing": "D1", "reference": "2A0", "nested": ["2B4"], "base": "C:/projects/house"}
```

Opens the external reference `reference` (or the last of `nested` under
it) for editing in place, one undo step. With `base` (file IO) its file
is checked first as above and the file's handles are paired with the
working set; without it (as MCP opens it) nothing is read and the file
is checked when it is saved. `unsaved`: drawing files open in the app
with changes not saved. Result: `drawing`, `editing` (`block`, `name`,
`path`, `reference`, `working`). `drafting_xrefs` and `drafting_blocks`
(`editing.xref`, the path) give a running reference edit.
