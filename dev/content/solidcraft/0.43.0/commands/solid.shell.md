{
  "referenceBackend": "solidcraft",
  "referenceCategory": "solid",
  "referenceKind": "command",
  "referenceVersion": "0.43.0",
  "title": "solid.shell",
  "type": "reference",
  "url": "/solidcraft/0.43.0/commands/solid.shell.html"
}

[Registry JSON](../../../../solidcraft/0.43.0/commands/solid.shell.json) · [Exact engine.describe JSON](../../../../solidcraft/0.43.0/describe/solid.shell.json)

Shell

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (8ba46e9e)](https://github.com/tangency-labs/solidcraft/tree/8ba46e9e2181396a9b5903b98031399aef61cf26)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | faces: \[\[x,y,z\] points on the faces to remove, or face names from model.faces; none: a closed hollow body\]; |
| 2 | thickness: expr; |
| 3 | direction?: inside\|outside\|both; |
| 4 | tangent\_chain?: bool (also open faces joined smoothly to the picked ones); |
| 5 | body? (needed with no faces when there are several bodies) |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
faces: [[x,y,z] points on the faces to remove, or face names from model.faces; none: a closed hollow body]; thickness: expr; direction?: inside|outside|both; tangent_chain?: bool (also open faces joined smoothly to the picked ones); body? (needed with no faces when there are several bodies)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "shell",
  "id": "solid.shell",
  "label": "Shell",
  "panel": "MODIFY",
  "params": "faces: [[x,y,z] points on the faces to remove, or face names from model.faces; none: a closed hollow body]; thickness: expr; direction?: inside|outside|both; tangent_chain?: bool (also open faces joined smoothly to the picked ones); body? (needed with no faces when there are several bodies)",
  "shortcut": null,
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/solid.shell.md) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/solid.shell.md) | metadata changed | output: modified |
| [0.56.0](../../0.56.0/commands/solid.shell.md) | unchanged | output: modified |
| [0.54.1](../../0.54.1/commands/solid.shell.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/solid.shell.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/solid.shell.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/solid.shell.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/solid.shell.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/solid.shell.md) | unchanged | input: introduced, output: introduced |
| [0.45.0](../../0.45.0/commands/solid.shell.md) | unchanged | unchanged |
| 0.43.0 (current) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/solid.shell.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
