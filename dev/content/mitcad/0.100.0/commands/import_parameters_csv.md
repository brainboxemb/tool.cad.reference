{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "import_parameters_csv",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/import_parameters_csv.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/import_parameters_csv.json)

Parameter commands and queries \> Parameters as CSV

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/import_parameters_csv.json)

## Native command JSON Schema

Imports parameters from CSV text. Result: what it did (as the parameters\_csv\_preview query), moves. Its reference: model\_reference \{"command": "import\_parameters\_csv"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "import_parameters_csv" ` | Yes |  |  |
| ` csv ` | ` string ` | Yes | The CSV text: MitCad's table (name,kind,unit,expression,value,comment,favorite,min,max,step,strict; name and expression needed) or the .f3d application's parameter table |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "import_parameters_csv",
    "csv": "name,unit,expression\r\nw,mm,40 mm\r\n"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Imports parameters from CSV text. Result: what it did (as the parameters_csv_preview query), moves. Its reference: model_reference {\"command\": \"import_parameters_csv\"}.",
  "examples": [
    {
      "cmd": "import_parameters_csv",
      "csv": "name,unit,expression\r\nw,mm,40 mm\r\n"
    }
  ],
  "properties": {
    "cmd": {
      "const": "import_parameters_csv"
    },
    "csv": {
      "description": "The CSV text: MitCad's table (name,kind,unit,expression,value,comment,favorite,min,max,step,strict; name and expression needed) or the .f3d application's parameter table",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "csv"
  ],
  "title": "import_parameters_csv",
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

Parameter commands and queries > Parameters as CSV

| Command | Fields | Result |
|---|---|---|
| `import_parameters_csv` | `csv`: MitCad's table or the `.f3d` application's parameter table | what it did, as the preview, and `moves` (the configuration options the [cascade](#the-cascade) moved; left out when there are none); one undo step `Import Parameters`, none when nothing changes |

### Parameter commands and queries > Parameters as CSV

| Query | Fields | Result |
|---|---|---|
| `parameters_csv` | `kinds` (optional: a list of `user`, `model`, `reference` and `linked`; only the parameters of these kinds, all when left out) | `csv`: MitCad's table of the parameters, `parameters`: the number of rows written; with `kinds` also `use_left_out`: how many of the written parameters use, in their expression or limits, a parameter the table leaves out |
| `parameters_csv_preview` | `csv` | what `import_parameters_csv` would do (the answer below); nothing changes |

### Configurations: options, rows and rules > The cascade

`set_parameter`, `apply_configuration` and `import_parameters_csv` add
`moves` to their answers (left out when empty for the first and the
last). Rust: `Document::configuration_moves()` gives the moves of the
last command.
