{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "drawing.title_block.logo",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/drawing.title_block.logo.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/drawing.title_block.logo.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/drawing.title_block.logo.json)

## Input JSON Schema

What \`drawing.title\_block.logo\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cell ` | ` string ` | Yes | A text cell's name in a sheet's title block. |  |
| ` file ` | ` string ` | Yes | The PNG or JPEG file to show in place of the cell's text, or null for its text again. Its bytes are saved in the design and its path isn't. |  |
| ` sheets ` | ` array \| null ` | No | The sheets, by id or name: every sheet whose block has the cell when not given. | default: ` null ` |


### Structure: ` sheets `

- ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.title_block.logo` takes.",
  "properties": {
    "cell": {
      "description": "A text cell's name in a sheet's title block.",
      "type": "string"
    },
    "file": {
      "description": "The PNG or JPEG file to show in place of the cell's text, or null for its text again. Its\nbytes are saved in the design and its path isn't.",
      "type": "string"
    },
    "sheets": {
      "default": null,
      "description": "The sheets, by id or name: every sheet whose block has the cell when not given.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    }
  },
  "required": [
    "cell",
    "file"
  ],
  "title": "LogoParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.title\_block.logo\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` image ` | ` string \| null ` | Yes | The image file the cell shows; null when it shows its text. |  |
| ` sheets ` | ` array ` of (` string `) | Yes | The sheets it set. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` sheets `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.title_block.logo` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "image": {
      "description": "The image file the cell shows; null when it shows its text.",
      "type": [
        "string",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sheets": {
      "description": "The sheets it set.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "sheets",
    "image"
  ],
  "title": "LogoResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
cell: a text cell's name in a sheet's title block; file: a PNG or JPEG as drawing.image.add takes it, shown in place of the cell's text, or null for the text again; sheets?: ids or names (every sheet whose block has the cell) → {sheets, image: the file's id or null}. One file however many sheets show it, and it goes with the last of them. One undo step; no model is evaluated.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.title_block.logo",
  "label": "Title Block Logo",
  "panel": "",
  "params": "cell: a text cell's name in a sheet's title block; file: a PNG or JPEG as drawing.image.add takes it, shown in place of the cell's text, or null for the text again; sheets?: ids or names (every sheet whose block has the cell) → {sheets, image: the file's id or null}. One file however many sheets show it, and it goes with the last of them. One undo step; no model is evaluated.",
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
| [0.61.0](../../0.61.0/commands/drawing.title_block.logo.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.title_block.logo.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.title_block.logo.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.title_block.logo.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.title_block.logo.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.title_block.logo.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.title_block.logo.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.title_block.logo.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/drawing.title_block.logo.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
