{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.open_file",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.open_file.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.open_file.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.open_file.json)

## Input JSON Schema

Open a drawing file on this design, the design it draws: the drawing opens, and saving the design writes it back to its own file.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | The drawing file: a \`.scdwg\` path, at most 4096 bytes long. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Open a drawing file on this design, the design it draws: the drawing opens, and saving the\ndesign writes it back to its own file.",
  "properties": {
    "path": {
      "description": "The drawing file: a `.scdwg` path, at most 4096 bytes long.",
      "type": "string"
    }
  },
  "required": [
    "path"
  ],
  "title": "OpenFileParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.open\_file\` returns, and \`doc.open\` with a drawing file as \`drawing\_file\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` design ` | ` string ` | Yes | The design file it draws. |  |
| ` drawing ` | ` string ` | Yes | The drawing's id in the design, now the drawing open. |  |
| ` name ` | ` string ` | Yes | The drawing's name. |  |
| ` path ` | ` string ` | Yes | The drawing file. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.open_file` returns, and `doc.open` with a drawing file as `drawing_file`.",
  "properties": {
    "design": {
      "description": "The design file it draws.",
      "type": "string"
    },
    "drawing": {
      "description": "The drawing's id in the design, now the drawing open.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "description": "The drawing's name.",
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
      "description": "The drawing file.",
      "type": "string"
    }
  },
  "required": [
    "path",
    "drawing",
    "name",
    "design"
  ],
  "title": "OpenFileResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path: a .scdwg drawing file of this design → {path, drawing: its id, now the drawing open, name, design: the design file it draws}. The drawing joins this design and opens; saving the design writes it back to its own file and leaves it out of the design's. The design must be saved: a drawing file names the design file it draws, and that must be this one (doc.open with the drawing file opens the design it draws first).
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "open",
  "id": "drawing.open_file",
  "label": "Open Drawing File",
  "panel": "",
  "params": "path: a .scdwg drawing file of this design → {path, drawing: its id, now the drawing open, name, design: the design file it draws}. The drawing joins this design and opens; saving the design writes it back to its own file and leaves it out of the design's. The design must be saved: a drawing file names the design file it draws, and that must be this one (doc.open with the drawing file opens the design it draws first).",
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
