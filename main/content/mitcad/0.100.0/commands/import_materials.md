{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "import_materials",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/import_materials.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/import_materials.json)

Material properties

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/import_materials.json)

## Native command JSON Schema

Imports materials from a JSON or CSV file's text as one undo step. Result: added, replaced, kept, conflicts, errors. Its reference: model\_reference \{"command": "import\_materials"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "import_materials" ` | Yes |  |  |
| ` format ` | ` string ` | Yes | The file's format | enum: ` ["json", "csv"] ` |
| ` text ` | ` string ` | Yes | The file's text (the application reads the file) |  |
| ` conflict ` | ` string ` | No | On a name that is there already: keep (the default), replace, keep\_both, or ask (nothing imported, conflicts named) | enum: ` ["keep", "replace", "keep_both", "ask"] ` |
| ` library ` | ` string ` | No | user or project: into that library; the design when left out | enum: ` ["user", "project"] ` |
| ` project ` | ` string ` | No | The project's folder, when the design is in one (the project library's place) |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "import_materials",
    "format": "csv",
    "text": "name,density [g/cm3]\nWalnut,0.65\n"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Imports materials from a JSON or CSV file's text as one undo step. Result: added, replaced, kept, conflicts, errors. Its reference: model_reference {\"command\": \"import_materials\"}.",
  "examples": [
    {
      "cmd": "import_materials",
      "format": "csv",
      "text": "name,density [g/cm3]\nWalnut,0.65\n"
    }
  ],
  "properties": {
    "cmd": {
      "const": "import_materials"
    },
    "conflict": {
      "description": "On a name that is there already: keep (the default), replace, keep_both, or ask (nothing imported, conflicts named)",
      "enum": [
        "keep",
        "replace",
        "keep_both",
        "ask"
      ],
      "type": "string"
    },
    "format": {
      "description": "The file's format",
      "enum": [
        "json",
        "csv"
      ],
      "type": "string"
    },
    "library": {
      "description": "user or project: into that library; the design when left out",
      "enum": [
        "user",
        "project"
      ],
      "type": "string"
    },
    "project": {
      "description": "The project's folder, when the design is in one (the project library's place)",
      "type": "string"
    },
    "text": {
      "description": "The file's text (the application reads the file)",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "text",
    "format"
  ],
  "title": "import_materials",
  "type": "object",
  "x-mitcad-restrictions": [
    "MCP refuses its library form: library given as a library's name (or based_on as an object) reads or writes that library's folder; leave them out to work on the design's own items.",
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Material properties

| Command | Fields | Result |
|---|---|---|
| `import_materials` | `text` (the file's text: the application reads the file), `format` (`json` or `csv`), `conflict` (on a name that is there already: `keep`, the default, `replace`, `keep_both`, or `ask`), `library` (`user` or `project`: into that library; the design when left out), `project` | `added` and `replaced` (ids), `kept` (names), `conflicts` (with `ask`: the names that are there already, and nothing imported; none: imported as with `keep`), `errors` (`{row, name, message}`: a material of the file that is not valid, its line in a CSV, its place from 1 in a JSON file, imported without it); one undo step `Import Materials`; a file that cannot be read at all is refused |

## Material properties

`import_materials` matches a name in any case: the design's own materials
and the built-in ones it shows, or the library's items. `replace` gives
the material the file's values, the ones the file does not give kept (a
built-in one gets a material of the design in its place, named as it);
`keep_both` adds the file's numbered (`Steel (2)`), past every name the
design shows in any case (`steel` beside the built-in `Steel` is `steel
(2)`). A material the import adds needs a density.
