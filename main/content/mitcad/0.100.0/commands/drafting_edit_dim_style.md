{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_edit_dim_style",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_edit_dim_style.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_edit_dim_style.json)

2D drafting \> A dimension style's own variables \> \`drafting\_edit\_dim\_style\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_edit_dim_style.json)

## Native command JSON Schema

Sets dimension variables of a drawing's 2D drafting dimension style (mitcad#5031) in one undo step, by their DXF names: DIMTXT, DIMASZ, DIMEXO, DIMEXE, DIMGAP, DIMSCALE, DIMDEC, DIMZIN, DIMTOL with DIMTP and DIMTM, DIMLIM, DIMTDEC, DIMTZIN and the others Dimension Override takes; all checked first. The style's dimensions are drawn again with them; one with an override of a variable keeps its own. Lengths in the drawing's unit. Result: drawing, style, name, variables, redrawn. Its reference: model\_reference \{"command": "drafting\_edit\_dim\_style"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_edit_dim_style" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` set ` | ` object ` | Yes | Variables by their DXF names with their values: numbers (0 or 1 for a switch such as DIMTOL), the DIMPOST text, the DIMDSEP character |  |
| ` style ` | ` string ` | No | The dimension style, by name or handle; left out, the current one |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_edit_dim_style",
    "drawing": "D1",
    "set": {
      "DIMTM": 0.05,
      "DIMTOL": 1,
      "DIMTP": 0.1,
      "DIMTXT": 3.5
    },
    "style": "Standard"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets dimension variables of a drawing's 2D drafting dimension style (mitcad#5031) in one undo step, by their DXF names: DIMTXT, DIMASZ, DIMEXO, DIMEXE, DIMGAP, DIMSCALE, DIMDEC, DIMZIN, DIMTOL with DIMTP and DIMTM, DIMLIM, DIMTDEC, DIMTZIN and the others Dimension Override takes; all checked first. The style's dimensions are drawn again with them; one with an override of a variable keeps its own. Lengths in the drawing's unit. Result: drawing, style, name, variables, redrawn. Its reference: model_reference {\"command\": \"drafting_edit_dim_style\"}.",
  "examples": [
    {
      "cmd": "drafting_edit_dim_style",
      "drawing": "D1",
      "set": {
        "DIMTM": 0.05,
        "DIMTOL": 1,
        "DIMTP": 0.1,
        "DIMTXT": 3.5
      },
      "style": "Standard"
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_edit_dim_style"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "set": {
      "additionalProperties": {
        "type": [
          "number",
          "string",
          "boolean"
        ]
      },
      "description": "Variables by their DXF names with their values: numbers (0 or 1 for a switch such as DIMTOL), the DIMPOST text, the DIMDSEP character",
      "minProperties": 1,
      "type": "object"
    },
    "style": {
      "description": "The dimension style, by name or handle; left out, the current one",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "set"
  ],
  "title": "drafting_edit_dim_style",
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

#### `drafting_edit_dim_style`

```json
{"cmd": "drafting_edit_dim_style", "drawing": "D1", "style": "Standard",
 "set": {"DIMTXT": 3.5, "DIMTOL": 1, "DIMTP": 0.1, "DIMTM": 0.05}}
```

- `style` by name (without case) or handle; left out, the current one.
  `set`: at least one variable by its DXF name (any case) with its value,
  a number, or a text (DIMPOST's, DIMDSEP's character; a number typed as
  a text is read as one); all checked before anything changes.
- One undo step, `Edit dimension style Standard of Drawing1`. Answer:
  `drawing`, `style` (its handle), `name`, `variables` (as
  `drafting_dim_styles` gives them), `redrawn` (how many dimensions lost
  their file's block).
