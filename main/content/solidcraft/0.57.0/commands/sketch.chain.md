{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "sketch.chain",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/sketch.chain.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/sketch.chain.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/sketch.chain.json)

## Input JSON Schema

The curves joined end to end to a curve, as a double-click selects them. The design is not changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curve ` | ` string ` | Yes | The curve, by id. |  |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch. Default: the one being edited. |  |


### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "SketchTarget": {
      "anyOf": [
        {
          "minimum": 0,
          "type": "integer"
        },
        {
          "type": "string"
        }
      ],
      "description": "The sketch: its feature id or its name (default: the one being edited)."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "The curves joined end to end to a curve, as a double-click selects them. The design is not\nchanged.",
  "properties": {
    "curve": {
      "description": "The curve, by id.",
      "type": "string"
    },
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchTarget"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch. Default: the one being edited."
    }
  },
  "required": [
    "curve"
  ],
  "title": "ChainParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.chain\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curves ` | ` array ` of (` string `) | Yes | The chain's curves, by id, the given one included. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.chain` returns.",
  "properties": {
    "curves": {
      "description": "The chain's curves, by id, the given one included.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "curves"
  ],
  "title": "ChainResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
curve: id: the curves joined to it end to end (what a double-click selects)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "chain",
  "id": "sketch.chain",
  "label": "Chain",
  "panel": "",
  "params": "curve: id: the curves joined to it end to end (what a double-click selects)",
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
| [0.61.0](../../0.61.0/commands/sketch.chain.md) | unchanged | output: modified |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.chain.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.chain.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.chain.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/sketch.chain.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.chain.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/sketch.chain.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/sketch.chain.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/sketch.chain.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/sketch.chain.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/sketch.chain.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
