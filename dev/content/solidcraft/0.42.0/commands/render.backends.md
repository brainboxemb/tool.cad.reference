{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.42.0",
  "title": "render.backends",
  "type": "reference",
  "url": "/solidcraft/0.42.0/commands/render.backends.html"
}

[Registry JSON](../../../../solidcraft/0.42.0/commands/render.backends.json) · [Exact engine.describe JSON](../../../../solidcraft/0.42.0/describe/render.backends.json)

Render Backends

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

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
| [0.54.1](../../0.54.1/commands/render.backends.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.backends.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.backends.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.backends.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.backends.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.backends.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.backends.md) | unchanged | input: introduced, output: introduced |
| [0.43.0](../../0.43.0/commands/render.backends.md) | unchanged | unchanged |
| 0.42.0 (current) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
