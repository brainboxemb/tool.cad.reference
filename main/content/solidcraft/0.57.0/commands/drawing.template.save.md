{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "drawing.template.save",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/drawing.template.save.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/drawing.template.save.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/drawing.template.save.json)

## Input JSON Schema

Write the drawing open as a template file: its sheets, borders, title blocks and the text typed over their cells, its projection, units, language and properties, and nothing it draws or documents.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | The file to write: a .scdwgt path, at most 4096 bytes long. A .json or .scdwg path gets the .scdwgt file beside it with the same stem. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Write the drawing open as a template file: its sheets, borders, title blocks and the text typed\nover their cells, its projection, units, language and properties, and nothing it draws or\ndocuments.",
  "properties": {
    "path": {
      "description": "The file to write: a .scdwgt path, at most 4096 bytes long. A .json or .scdwg path gets the\n.scdwgt file beside it with the same stem.",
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
| ` path ` | ` string ` | Yes | The file written: always a .scdwgt container. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` renamed_from ` | ` string \| null ` | No | The .json or .scdwg path asked for, when the template went beside it as .scdwgt. |  |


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
      "description": "The file written: always a .scdwgt container.",
      "type": "string"
    },
    "renamed_from": {
      "description": "The .json or .scdwg path asked for, when the template went beside it as .scdwgt.",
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
path: a .scdwgt file (a .json or .scdwg path gets a .scdwgt file beside it with the same stem) → {path: the file written, bytes, renamed_from?: the requested .json or .scdwg path}. Saves the open drawing as a template with its sheets, borders, title blocks with their logos and plain-text overrides, sheet notes and sketches with fills, table layouts and symbol definitions, projection, units, language, tangent edges, revision numbering, and drawing properties. It clears the drawing number, sources, views with everything in them (notes, dimensions, balloons, placed symbols, GD&T frames and datum features), placed images, revision rows, table row overrides, and the component each sheet documents. A parts list reads the current design's root when a drawing is created from the template. drawing.create and drawing.template.apply accept the template file. A drawing made from the template gets its own copy.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "save",
  "id": "drawing.template.save",
  "label": "Save as Drawing Template",
  "panel": "",
  "params": "path: a .scdwgt file (a .json or .scdwg path gets a .scdwgt file beside it with the same stem) → {path: the file written, bytes, renamed_from?: the requested .json or .scdwg path}. Saves the open drawing as a template with its sheets, borders, title blocks with their logos and plain-text overrides, sheet notes and sketches with fills, table layouts and symbol definitions, projection, units, language, tangent edges, revision numbering, and drawing properties. It clears the drawing number, sources, views with everything in them (notes, dimensions, balloons, placed symbols, GD&T frames and datum features), placed images, revision rows, table row overrides, and the component each sheet documents. A parts list reads the current design's root when a drawing is created from the template. drawing.create and drawing.template.apply accept the template file. A drawing made from the template gets its own copy.",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/drawing.template.save.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | input: modified, output: modified |
| [0.56.0](../../0.56.0/commands/drawing.template.save.md) | metadata changed | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.template.save.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.template.save.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.template.save.md) | metadata changed | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.template.save.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.template.save.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.template.save.md) | metadata changed | output: modified |
| [0.45.0](../../0.45.0/commands/drawing.template.save.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
