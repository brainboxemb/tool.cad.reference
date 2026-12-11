{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "file.move",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/file.move.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/file.move.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/file.move.json)

## Input JSON Schema

Copy or move a saved design file, as \`file.copy\` and \`file.move\` read their parameters. The design that is open is not changed, and neither command makes an undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` destination ` | ` string ` | Yes | Where to put it, which also renames the file when the folder stays the same. Nothing is replaced: a call whose destination already exists is refused. Both ends must keep a supported design extension, and a design whose components or drawings link other files keeps those links pointing at the same originals in the new place. | minLength: ` 1 `; maxLength: ` 4095 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" ` |
| ` path ` | ` string ` | Yes | The saved design file to copy or move. | minLength: ` 1 `; maxLength: ` 4095 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Copy or move a saved design file, as `file.copy` and `file.move` read their parameters. The\ndesign that is open is not changed, and neither command makes an undo step.",
  "properties": {
    "destination": {
      "description": "Where to put it, which also renames the file when the folder stays the same. Nothing is\nreplaced: a call whose destination already exists is refused. Both ends must keep a\nsupported design extension, and a design whose components or drawings link other files\nkeeps those links pointing at the same originals in the new place.",
      "maxLength": 4095,
      "minLength": 1,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    },
    "path": {
      "description": "The saved design file to copy or move.",
      "maxLength": 4095,
      "minLength": 1,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    }
  },
  "required": [
    "path",
    "destination"
  ],
  "title": "FileTransferParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`file.copy\` and \`file.move\` return: the design file and where it is now.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` destination ` | ` string ` | Yes | Where that file is now. For a copy this is a second file with the same contents; for a move the original name is gone. |  |
| ` path ` | ` string ` | Yes | The design file that was copied or moved. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warnings ` | ` array ` of (` string `) | No | Set when the check for link cycles reached its limit before it finished: the file is filed, and no cycle was found in the links checked. A move also names here each saved design, in the moved file's old folder or the folder above it, whose component link to the file is now missing. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `file.copy` and `file.move` return: the design file and where it is now.",
  "properties": {
    "destination": {
      "description": "Where that file is now. For a copy this is a second file with the same contents; for a\nmove the original name is gone.",
      "type": "string"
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
      "description": "The design file that was copied or moved.",
      "type": "string"
    },
    "warnings": {
      "description": "Set when the check for link cycles reached its limit before it finished: the file is\nfiled, and no cycle was found in the links checked. A move also names here each saved\ndesign, in the moved file's old folder or the folder above it, whose component link to\nthe file is now missing.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "path",
    "destination"
  ],
  "title": "FileTransferResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path, destination; also renames; refuses the current design or its linked files; never replaces an existing file → {path, destination, warnings?}: warnings names each design in the file's old folder, or the folder above it, whose link to the file is now missing, and reports an incomplete link check
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "move",
  "id": "file.move",
  "label": "Move Design File",
  "panel": "",
  "params": "path, destination; also renames; refuses the current design or its linked files; never replaces an existing file → {path, destination, warnings?}: warnings names each design in the file's old folder, or the folder above it, whose link to the file is now missing, and reports an incomplete link check",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/file.move.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/file.move.md) | metadata changed | output: modified |
| [0.54.1](../../0.54.1/commands/file.move.md) | metadata changed | output: modified |
| [0.53.0](../../0.53.0/commands/file.move.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/file.move.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/file.move.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/file.move.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/file.move.md) | unchanged | input: introduced, output: introduced |
| [0.45.0](../../0.45.0/commands/file.move.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
