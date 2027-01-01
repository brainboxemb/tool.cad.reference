{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.save_file",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.save_file.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.save_file.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.save_file.json)

## Input JSON Schema

Keep a drawing of this design in a drawing file of its own: write it there, and from then on saving the design writes it to that file instead of into the design's own file.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | The drawing file to write: a \`.scdwg\` path, at most 4096 bytes long. |  |
| ` drawing ` | ` string \| null ` | No | The drawing, by id or name (\`drawing.list\`). Default: the drawing open. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Keep a drawing of this design in a drawing file of its own: write it there, and from then on\nsaving the design writes it to that file instead of into the design's own file.",
  "properties": {
    "drawing": {
      "default": null,
      "description": "The drawing, by id or name (`drawing.list`). Default: the drawing open.",
      "type": [
        "string",
        "null"
      ]
    },
    "path": {
      "description": "The drawing file to write: a `.scdwg` path, at most 4096 bytes long.",
      "type": "string"
    }
  },
  "required": [
    "path"
  ],
  "title": "SaveFileParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.save\_file\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bytes ` | ` integer ` | Yes | How many bytes it holds. | minimum: ` 0 `; format: ` "uint" ` |
| ` design ` | ` string ` | Yes | The design file it draws. |  |
| ` drawing ` | ` string ` | Yes | The drawing's id. |  |
| ` path ` | ` string ` | Yes | The drawing file written. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` moved_out ` | ` boolean ` | No | The drawing was in the design's own file until now: that file keeps it until the design is saved again, which leaves it out. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.save_file` returns.",
  "properties": {
    "bytes": {
      "description": "How many bytes it holds.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "design": {
      "description": "The design file it draws.",
      "type": "string"
    },
    "drawing": {
      "description": "The drawing's id.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "moved_out": {
      "description": "The drawing was in the design's own file until now: that file keeps it until the design is\nsaved again, which leaves it out.",
      "type": "boolean"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "path": {
      "description": "The drawing file written.",
      "type": "string"
    }
  },
  "required": [
    "path",
    "bytes",
    "drawing",
    "design"
  ],
  "title": "SaveFileResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path: a .scdwg file; drawing?: id or name (default: the drawing open) → {path, bytes, drawing, design: the design file it draws, moved_out?: true when it was in the design's own file, which keeps it until the design is saved again}. Writes the drawing as a drawing file of its own beside the design it draws, and keeps it there: later saves of the design write it to that file and leave it out of the design's. The design must be saved first, as the drawing file names it.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "save",
  "id": "drawing.save_file",
  "label": "Save Drawing to File",
  "panel": "",
  "params": "path: a .scdwg file; drawing?: id or name (default: the drawing open) → {path, bytes, drawing, design: the design file it draws, moved_out?: true when it was in the design's own file, which keeps it until the design is saved again}. Writes the drawing as a drawing file of its own beside the design it draws, and keeps it there: later saves of the design write it to that file and leave it out of the design's. The design must be saved first, as the drawing file names it.",
  "ribbon": [],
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
