{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "component.copy_bodies",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/component.copy_bodies.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/component.copy_bodies.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/component.copy_bodies.json)

Paste Bodies

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (7e2995b7)](https://github.com/tangency-labs/solidcraft/tree/7e2995b7b28dc8bde00ff9159c191839a95634f6)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | bodies: \[names, as the Browser shows them: a body seen in another placement of its component (\`Cube (B:2)\`) is copied from there\]; |
| 2 | component?: where the copies go (default: the active one); |
| 3 | component\_path?: its placement to place them by (default: its only one, else the active one; a component placed more than once gets them in every instance). Each copy stays where its body is in the world; the copies' names come back as \`bodies\` |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
bodies: [names, as the Browser shows them: a body seen in another placement of its component (`Cube (B:2)`) is copied from there]; component?: where the copies go (default: the active one); component_path?: its placement to place them by (default: its only one, else the active one; a component placed more than once gets them in every instance). Each copy stays where its body is in the world; the copies' names come back as `bodies`
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "paste",
  "id": "component.copy_bodies",
  "label": "Paste Bodies",
  "panel": "",
  "params": "bodies: [names, as the Browser shows them: a body seen in another placement of its component (`Cube (B:2)`) is copied from there]; component?: where the copies go (default: the active one); component_path?: its placement to place them by (default: its only one, else the active one; a component placed more than once gets them in every instance). Each copy stays where its body is in the world; the copies' names come back as `bodies`",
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
| [0.61.0](../../0.61.0/commands/component.copy_bodies.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/component.copy_bodies.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/component.copy_bodies.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/component.copy_bodies.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/component.copy_bodies.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/component.copy_bodies.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/component.copy_bodies.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/component.copy_bodies.md) | unchanged | unchanged |
| [0.45.0](../../0.45.0/commands/component.copy_bodies.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/component.copy_bodies.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/component.copy_bodies.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
