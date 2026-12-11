{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.45.0",
  "title": "file.trash",
  "type": "reference",
  "url": "/solidcraft/0.45.0/commands/file.trash.html"
}

[Registry JSON](../../../../solidcraft/0.45.0/commands/file.trash.json) · [Exact engine.describe JSON](../../../../solidcraft/0.45.0/describe/file.trash.json)

Move Design File to Trash

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (e8ce12ef)](https://github.com/tangency-labs/solidcraft/tree/e8ce12ef78fe76281a04b7242a9ce059ff7d5067)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | path; refuses the current design or its linked files; system Trash only, never permanent deletion |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
path; refuses the current design or its linked files; system Trash only, never permanent deletion
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "file.trash",
  "label": "Move Design File to Trash",
  "panel": "",
  "params": "path; refuses the current design or its linked files; system Trash only, never permanent deletion",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/file.trash.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/file.trash.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/file.trash.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/file.trash.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/file.trash.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/file.trash.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/file.trash.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/file.trash.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/file.trash.md) | unchanged | input: introduced, output: introduced |
| 0.45.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
