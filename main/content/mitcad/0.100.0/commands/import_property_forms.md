{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "import_property_forms",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/import_property_forms.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/import_property_forms.json)

Properties \> Property forms

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/import_property_forms.json)

## Native command JSON Schema

Reads the forms of a forms file (the property\_forms query's file) into the design: each one new, or replacing the form of its name. A form that cannot be kept refuses the file. One undo step, none when nothing changes. Result: names. Its reference: model\_reference \{"command": "import\_property\_forms"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "import_property_forms" ` | Yes |  |  |
| ` text ` | ` string ` | Yes | The forms file's text |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "import_property_forms",
    "text": "{\"format\": \"mitcad-property-forms\", \"version\": 1, \"forms\": [{\"name\": \"Finish\", \"fields\": [{\"set\": \"Manufacturing\", \"key\": \"Finish\", \"editor\": \"choice\", \"choices\": [\"Painted\", \"Raw\"]}]}]}"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Reads the forms of a forms file (the property_forms query's file) into the design: each one new, or replacing the form of its name. A form that cannot be kept refuses the file. One undo step, none when nothing changes. Result: names. Its reference: model_reference {\"command\": \"import_property_forms\"}.",
  "examples": [
    {
      "cmd": "import_property_forms",
      "text": "{\"format\": \"mitcad-property-forms\", \"version\": 1, \"forms\": [{\"name\": \"Finish\", \"fields\": [{\"set\": \"Manufacturing\", \"key\": \"Finish\", \"editor\": \"choice\", \"choices\": [\"Painted\", \"Raw\"]}]}]}"
    }
  ],
  "properties": {
    "cmd": {
      "const": "import_property_forms"
    },
    "text": {
      "description": "The forms file's text",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "text"
  ],
  "title": "import_property_forms",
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

Properties > Property forms

| Command | Fields | Result |
|---|---|---|
| `import_property_forms` | `text`: a forms file's text (the `property_forms` query's `file`) | `names`: its forms, in the file's order, each one new or replacing the design's form of its name. Every form is checked first: one that cannot be kept, or a text that is no forms file, refuses the file. One undo step `Import Property Forms`, none when nothing changes |
