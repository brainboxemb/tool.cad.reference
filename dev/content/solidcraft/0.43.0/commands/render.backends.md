{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.43.0",
  "title": "render.backends",
  "type": "reference",
  "url": "/solidcraft/0.43.0/commands/render.backends.html"
}

[Registry JSON](../../../../solidcraft/0.43.0/commands/render.backends.json) · [Exact engine.describe JSON](../../../../solidcraft/0.43.0/describe/render.backends.json)

Render Backends

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (8ba46e9e)](https://github.com/tangency-labs/solidcraft/tree/8ba46e9e2181396a9b5903b98031399aef61cf26)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | No parameters. Returns \{schema\_version: 1, default\_backend: builtin, backends: \[\{id, label, availability, executors: \[\{id, availability, profiles, limits, scratch\}\]\}\]\}. Metadata only; does not start rendering or probe a GPU. See docs/render-backends.md |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
No parameters. Returns {schema_version: 1, default_backend: builtin, backends: [{id, label, availability, executors: [{id, availability, profiles, limits, scratch}]}]}. Metadata only; does not start rendering or probe a GPU. See docs/render-backends.md
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "render.backends",
  "label": "Render Backends",
  "panel": "",
  "params": "No parameters. Returns {schema_version: 1, default_backend: builtin, backends: [{id, label, availability, executors: [{id, availability, profiles, limits, scratch}]}]}. Metadata only; does not start rendering or probe a GPU. See docs/render-backends.md",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/render.backends.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/render.backends.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.backends.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.backends.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.backends.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.backends.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.backends.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.backends.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.backends.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.backends.md) | unchanged | input: introduced, output: introduced |
| 0.43.0 (current) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.backends.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
