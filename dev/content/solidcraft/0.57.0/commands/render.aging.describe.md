{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "render.aging.describe",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/render.aging.describe.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/render.aging.describe.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/render.aging.describe.json)

## Input JSON Schema

No parameters: an empty object, as the handlers take it.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "No parameters: an empty object, as the handlers take it.",
  "title": "NoParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.aging.describe\` returns: the surface aging presets and what aging does.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` airborne ` | ` string ` | Yes | What to use for dust in the air instead. |  |
| ` coordinate_space ` | ` string ` | Yes | The space the aging patterns are laid out in. |  |
| ` limitations ` | ` array ` of (` string `) | Yes |  |  |
| ` maximum_layers ` | ` integer ` | Yes | The most aging layers one job stacks. | minimum: ` 0 `; format: ` "uint32" ` |
| ` order ` | ` string ` | Yes | The order the layers apply in. |  |
| ` preserves ` | ` array ` of (` string `) | Yes | What aging never changes. |  |
| ` presets ` | ` array ` of (` object `) | Yes | One preset layer for each kind of aging. |  |
| ` storage ` | ` string ` | Yes | Where a render job keeps its aging stack. |  |
| ` target ` | ` string ` | Yes | Which bodies a layer may apply to. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` limitations `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` preserves `

- ` Array item ` — ` string `

### Structure: ` presets `

- ` Array item ` — ` object `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `render.aging.describe` returns: the surface aging presets and what aging does.",
  "properties": {
    "airborne": {
      "description": "What to use for dust in the air instead.",
      "type": "string"
    },
    "coordinate_space": {
      "description": "The space the aging patterns are laid out in.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "limitations": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "maximum_layers": {
      "description": "The most aging layers one job stacks.",
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
    "order": {
      "description": "The order the layers apply in.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "preserves": {
      "description": "What aging never changes.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "presets": {
      "description": "One preset layer for each kind of aging.",
      "items": {
        "additionalProperties": true,
        "type": "object"
      },
      "type": "array"
    },
    "storage": {
      "description": "Where a render job keeps its aging stack.",
      "type": "string"
    },
    "target": {
      "description": "Which bodies a layer may apply to.",
      "type": "string"
    }
  },
  "required": [
    "maximum_layers",
    "storage",
    "order",
    "presets",
    "target",
    "coordinate_space",
    "preserves",
    "limitations",
    "airborne"
  ],
  "title": "AgingDescription",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
Empty object. Read-only original Rust/patina/dust/grime/scratch/chip/fading presets and exact GPU aging contract. UI activation opens the shared Aging tab; edits remain a saved render draft, never engineering geometry or material-property mutation.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "appearance",
  "id": "render.aging.describe",
  "label": "Layered Surface Aging",
  "panel": "",
  "params": "Empty object. Read-only original Rust/patina/dust/grime/scratch/chip/fading presets and exact GPU aging contract. UI activation opens the shared Aging tab; edits remain a saved render draft, never engineering geometry or material-property mutation.",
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
| [0.61.0](../../0.61.0/commands/render.aging.describe.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.aging.describe.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.aging.describe.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.aging.describe.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.aging.describe.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.aging.describe.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.aging.describe.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.aging.describe.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.aging.describe.md) | unchanged | input: introduced, output: introduced |
| [0.43.0](../../0.43.0/commands/render.aging.describe.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.aging.describe.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
