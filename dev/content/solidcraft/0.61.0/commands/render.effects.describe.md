{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "render.effects.describe",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/render.effects.describe.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/render.effects.describe.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/render.effects.describe.json)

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

What \`render.effects.describe\` returns: the creative looks and photographic defaults.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` flare_source ` | ` string ` | Yes | Where lens flare takes its light from. |  |
| ` limitations ` | ` array ` of (` string `) | Yes |  |  |
| ` looks ` | ` array ` of (` object `) | Yes | One layer for each kind of look, with its default settings. |  |
| ` maximum_look_layers ` | ` integer ` | Yes | The most look layers one job stacks. | minimum: ` 0 `; format: ` "uint32" ` |
| ` photographic_default ` | ` object ` | Yes | The photographic presentation's default settings. |  |
| ` preserves ` | ` array ` of (` string `) | Yes | What finishing never changes. |  |
| ` storage ` | ` string ` | Yes | Where a render job keeps its finishing. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` limitations `

- ` Array item ` — ` string `

### Structure: ` looks `

- ` Array item ` — ` object `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` preserves `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `render.effects.describe` returns: the creative looks and photographic defaults.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "flare_source": {
      "description": "Where lens flare takes its light from.",
      "type": "string"
    },
    "limitations": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "looks": {
      "description": "One layer for each kind of look, with its default settings.",
      "items": {
        "additionalProperties": true,
        "type": "object"
      },
      "type": "array"
    },
    "maximum_look_layers": {
      "description": "The most look layers one job stacks.",
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "photographic_default": {
      "additionalProperties": true,
      "description": "The photographic presentation's default settings.",
      "type": "object"
    },
    "preserves": {
      "description": "What finishing never changes.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "storage": {
      "description": "Where a render job keeps its finishing.",
      "type": "string"
    }
  },
  "required": [
    "maximum_look_layers",
    "storage",
    "looks",
    "photographic_default",
    "flare_source",
    "preserves",
    "limitations"
  ],
  "title": "EffectsDescription",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
Empty object. Read-only original photographic/creative filter defaults and constraints. UI activation opens shared Effects controls. Saved finishing and exact-master regrading preserve raw EXR bytes; no physical lens or branded-film calibration is implied.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "camera",
  "id": "render.effects.describe",
  "label": "Lens and Creative Effects",
  "panel": "",
  "params": "Empty object. Read-only original photographic/creative filter defaults and constraints. UI activation opens shared Effects controls. Saved finishing and exact-master regrading preserve raw EXR bytes; no physical lens or branded-film calibration is implied.",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/render.effects.describe.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.effects.describe.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.effects.describe.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.effects.describe.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.effects.describe.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.effects.describe.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.effects.describe.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.effects.describe.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.effects.describe.md) | unchanged | input: introduced, output: introduced |
| [0.43.0](../../0.43.0/commands/render.effects.describe.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.effects.describe.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
