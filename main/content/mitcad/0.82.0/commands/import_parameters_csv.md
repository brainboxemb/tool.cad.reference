{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "import_parameters_csv",
  "type": "reference",
  "url": "/mitcad/0.82.0/commands/import_parameters_csv.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.82.0/commands/import_parameters_csv.json)

Parameters as CSV

[Schema-only JSON](../../../../mitcad/0.82.0/schemas/import_parameters_csv.json)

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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Parameters as CSV

| | Fields | Result |
|---|---|---|
| command `import_parameters_csv` | `csv` | what it did, as the preview; one undo step `Import Parameters`, none when nothing changes |

### Configurations: options, rows and rules > The cascade

`set_parameter`, `apply_configuration` and `import_parameters_csv` add
`moves` to their answers (left out when empty for the first and the
last). Rust: `Document::configuration_moves()` gives the moves of the
last command.
