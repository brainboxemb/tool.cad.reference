{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.45.0",
  "title": "file.move",
  "type": "reference",
  "url": "/solidcraft/0.45.0/commands/file.move.html"
}

[Registry JSON](../../../../solidcraft/0.45.0/commands/file.move.json) · [Exact engine.describe JSON](../../../../solidcraft/0.45.0/describe/file.move.json)

Move Design File

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
path, destination; also renames; refuses the current design or its linked files; never replaces an existing file
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "move",
  "id": "file.move",
  "label": "Move Design File",
  "panel": "",
  "params": "path, destination; also renames; refuses the current design or its linked files; never replaces an existing file",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.54.1](../../0.54.1/commands/file.move.md) | metadata changed | output: modified |
| [0.53.0](../../0.53.0/commands/file.move.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/file.move.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/file.move.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/file.move.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/file.move.md) | unchanged | input: introduced, output: introduced |
| 0.45.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
