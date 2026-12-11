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

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (e8ce12ef)](https://github.com/tangency-labs/solidcraft/tree/e8ce12ef78fe76281a04b7242a9ce059ff7d5067)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | path, destination; also renames; refuses the current design or its linked files; never replaces an existing file |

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
| [0.61.0](../../0.61.0/commands/file.move.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/file.move.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/file.move.md) | metadata changed | output: modified |
| [0.54.1](../../0.54.1/commands/file.move.md) | metadata changed | output: modified |
| [0.53.0](../../0.53.0/commands/file.move.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/file.move.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/file.move.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/file.move.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/file.move.md) | unchanged | input: introduced, output: introduced |
| 0.45.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
