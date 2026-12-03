{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.45.0",
  "title": "file.copy",
  "type": "reference",
  "url": "/solidcraft/0.45.0/commands/file.copy.html"
}

[Registry JSON](../../../../solidcraft/0.45.0/commands/file.copy.json) · [Exact engine.describe JSON](../../../../solidcraft/0.45.0/describe/file.copy.json)

Copy Design File

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
path, destination; copies the saved design without replacing an existing file; rebases linked designs
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "copy",
  "id": "file.copy",
  "label": "Copy Design File",
  "panel": "",
  "params": "path, destination; copies the saved design without replacing an existing file; rebases linked designs",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.54.1](../../0.54.1/commands/file.copy.md) | metadata changed | output: modified |
| [0.53.0](../../0.53.0/commands/file.copy.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/file.copy.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/file.copy.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/file.copy.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/file.copy.md) | unchanged | input: introduced, output: introduced |
| 0.45.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
