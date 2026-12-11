{
  "referenceBackend": "solidcraft",
  "referenceCategory": "appearance",
  "referenceKind": "command",
  "referenceVersion": "0.42.0",
  "title": "appearance.chain",
  "type": "reference",
  "url": "/solidcraft/0.42.0/commands/appearance.chain.html"
}

[Registry JSON](../../../../solidcraft/0.42.0/commands/appearance.chain.json) · [Exact engine.describe JSON](../../../../solidcraft/0.42.0/describe/appearance.chain.json)

Appearance Chain

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (1b1e940c)](https://github.com/tangency-labs/solidcraft/tree/1b1e940cc48e4d1d5d01971a4be20e2e55647066)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | target: \{body: name\} \| \{body: name, face: zero-based model.faces index\} \| \{component: name or id\}; a placed copy's name (\`KB (K:2)\`, \`K:2\`) means the body or component it shows. Returns steps \[\{step: face\|body\|component\|material, look: \{name,color,opacity,pbr?\} or null\}\] in precedence order and active (step or null). Component material is the common default look of its directly owned bodies, null if mixed/empty. Imported paint is a display fallback outside the four steps. Read-only; no dialogs |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
target: {body: name} | {body: name, face: zero-based model.faces index} | {component: name or id}; a placed copy's name (`KB (K:2)`, `K:2`) means the body or component it shows. Returns steps [{step: face|body|component|material, look: {name,color,opacity,pbr?} or null}] in precedence order and active (step or null). Component material is the common default look of its directly owned bodies, null if mixed/empty. Imported paint is a display fallback outside the four steps. Read-only; no dialogs
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "appearance.chain",
  "label": "Appearance Chain",
  "panel": "",
  "params": "target: {body: name} | {body: name, face: zero-based model.faces index} | {component: name or id}; a placed copy's name (`KB (K:2)`, `K:2`) means the body or component it shows. Returns steps [{step: face|body|component|material, look: {name,color,opacity,pbr?} or null}] in precedence order and active (step or null). Component material is the common default look of its directly owned bodies, null if mixed/empty. Imported paint is a display fallback outside the four steps. Read-only; no dialogs",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/appearance.chain.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/appearance.chain.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/appearance.chain.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/appearance.chain.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/appearance.chain.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/appearance.chain.md) | unchanged | input: modified |
| [0.50.0](../../0.50.0/commands/appearance.chain.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/appearance.chain.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/appearance.chain.md) | unchanged | input: introduced, output: introduced |
| [0.45.0](../../0.45.0/commands/appearance.chain.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/appearance.chain.md) | unchanged | unchanged |
| 0.42.0 (current) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
