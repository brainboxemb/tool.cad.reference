{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "sketch.break_link",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/sketch.break_link.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/sketch.break_link.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/sketch.break_link.json)

## Input JSON Schema

Turn linked sketch geometry into normal sketch geometry, by its link or by any of its curves and points. Give \`link\` or \`entities\`. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` entities ` | [` EntityIds `](#input-json-schema-type-entityids) \| ` null ` | No | The ids of linked curves or points: each one's whole link is broken. Default: none. |  |
| ` link ` | ` string \| null ` | No | A link's id (\`j1\`). Text only; anything else is read as left out. | default: ` null ` |


### Structure: ` entities `

- ` anyOf 1 ` — [` EntityIds `](#input-json-schema-type-entityids)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type EntityIds

` string ` \| ` array ` of (` string `)

The id of a curve or point, or a list of ids (at most 10000).

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "EntityIds": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "The id of a curve or point, or a list of ids (at most 10000)."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "link"
      ]
    },
    {
      "required": [
        "entities"
      ]
    }
  ],
  "description": "Turn linked sketch geometry into normal sketch geometry, by its link or by any of its curves\nand points. Give `link` or `entities`. One undo step.",
  "properties": {
    "entities": {
      "anyOf": [
        {
          "$ref": "#/$defs/EntityIds"
        },
        {
          "type": "null"
        }
      ],
      "description": "The ids of linked curves or points: each one's whole link is broken. Default: none."
    },
    "link": {
      "default": null,
      "description": "A link's id (`j1`). Text only; anything else is read as left out.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "SketchBreakLinkParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.break\_link\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` broken ` | ` array ` of (` string `) | Yes | The ids of the links that were broken. |  |
| ` created ` | ` not specified ` | No | What the command added to the sketch, as every sketch command reports it (the engine adds it): \`\{points, curves, constraints, dimensions\}\`, and \`wires\` when there are any. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` broken `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.break_link` returns.",
  "properties": {
    "broken": {
      "description": "The ids of the links that were broken.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "created": {
      "description": "What the command added to the sketch, as every sketch command reports it (the engine adds\nit): `{points, curves, constraints, dimensions}`, and `wires` when there are any."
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
    "broken"
  ],
  "title": "SketchBreakLinkResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
link?: link id (j1) | entities?: [curve or point ids]: linked geometry becomes normal sketch geometry
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "sketch_break",
  "id": "sketch.break_link",
  "label": "Break Link",
  "panel": "",
  "params": "link?: link id (j1) | entities?: [curve or point ids]: linked geometry becomes normal sketch geometry",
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
| [0.57.0](../../0.57.0/commands/sketch.break_link.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.break_link.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.break_link.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.break_link.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/sketch.break_link.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.break_link.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/sketch.break_link.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/sketch.break_link.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/sketch.break_link.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/sketch.break_link.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/sketch.break_link.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
