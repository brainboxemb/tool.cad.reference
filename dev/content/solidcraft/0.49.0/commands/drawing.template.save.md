{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.49.0",
  "title": "drawing.template.save",
  "type": "reference",
  "url": "/solidcraft/0.49.0/commands/drawing.template.save.html"
}

[Registry JSON](../../../../solidcraft/0.49.0/commands/drawing.template.save.json) · [Exact engine.describe JSON](../../../../solidcraft/0.49.0/describe/drawing.template.save.json)

## Input JSON Schema

Write the drawing open as a template file: its sheets, borders, title blocks and the text typed over their cells, its projection, units, language and properties, and nothing it draws or documents.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | The file to write: a .json path, at most 4096 bytes long. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Write the drawing open as a template file: its sheets, borders, title blocks and the text typed\nover their cells, its projection, units, language and properties, and nothing it draws or\ndocuments.",
  "properties": {
    "path": {
      "description": "The file to write: a .json path, at most 4096 bytes long.",
      "type": "string"
    }
  },
  "required": [
    "path"
  ],
  "title": "TemplateSaveParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.template.save\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bytes ` | ` integer ` | Yes | How many bytes it holds. | minimum: ` 0 `; format: ` "uint" ` |
| ` path ` | ` string ` | Yes | The file written: always a .scdwg container. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` renamed_from ` | ` string \| null ` | No | The .json path asked for, when the template went beside it as .scdwg. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.template.save` returns.",
  "properties": {
    "bytes": {
      "description": "How many bytes it holds.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "path": {
      "description": "The file written: always a .scdwg container.",
      "type": "string"
    },
    "renamed_from": {
      "description": "The .json path asked for, when the template went beside it as .scdwg.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "path",
    "bytes"
  ],
  "title": "TemplateSaveResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path: a .scdwg file (a .json name gets the .scdwg file beside it, with the same name) → {path: the file written, bytes, renamed_from?: the .json path asked for}. Writes the drawing open as a template: its sheets, borders, title blocks and the text typed over their cells, its projection, units, language and properties but its number, and nothing it draws or documents (its sources, views, dimensions, balloons, revision rows, and the component each sheet documents). drawing.create and drawing.template.apply take the file as their template; a drawing made from it keeps its own copy, so a later save changes no drawing.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "save",
  "id": "drawing.template.save",
  "label": "Save as Drawing Template",
  "panel": "",
  "params": "path: a .scdwg file (a .json name gets the .scdwg file beside it, with the same name) → {path: the file written, bytes, renamed_from?: the .json path asked for}. Writes the drawing open as a template: its sheets, borders, title blocks and the text typed over their cells, its projection, units, language and properties but its number, and nothing it draws or documents (its sources, views, dimensions, balloons, revision rows, and the component each sheet documents). drawing.create and drawing.template.apply take the file as their template; a drawing made from it keeps its own copy, so a later save changes no drawing.",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/drawing.template.save.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/drawing.template.save.md) | metadata changed | input: modified, output: modified |
| [0.56.0](../../0.56.0/commands/drawing.template.save.md) | metadata changed | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.template.save.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.template.save.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.template.save.md) | metadata changed | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.template.save.md) | unchanged | unchanged |
| 0.49.0 (current) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.template.save.md) | metadata changed | output: modified |
| [0.45.0](../../0.45.0/commands/drawing.template.save.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
