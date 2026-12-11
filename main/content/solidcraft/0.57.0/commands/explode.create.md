{
  "referenceBackend": "solidcraft",
  "referenceCategory": "explode",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "explode.create",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/explode.create.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/explode.create.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/explode.create.json)

## Input JSON Schema

Make an exploded view: occurrences moved apart, shown with \`explode.show\`. The design keeps its placements. One undo step. With \`moves\`, each occurrence moves as given; otherwise, occupied groups immediately below the common enclosing occurrence move away from their mean centre by \`scale\` times their offset.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` moves ` | ` array ` of (` object `) | No | The moves, instead of the automatic view (at most 10 000): each an \`occurrence\` (by id or name, or a component's name for its first occurrence) and its \`translate\`, in mm, as \[x, y, z\] or \{x, y, z\}, less than 1e7 in length. An occurrence named twice is moved by the last. | maxItems: ` 10000 ` |
| ` name ` | ` string \| null ` | No | The view's name. Default: "Exploded View" and the first number no view's name has. | default: ` null ` |
| ` scale ` | ` number ` | No | For the automatic view: how far each occupied sibling group moves away from their mean centre, as a multiple of its offset (a number from -100 to 100). Default: 1. Not read, and so not checked, when \`moves\` is given. | minimum: ` -100 `; maximum: ` 100 ` |


### Structure: ` moves `

- ` Array item ` — ` object `
    - ` occurrence ` — ` number \| string ` (required in this object)
    - ` translate ` — ` array ` of (` number `) \| ` object ` (required in this object)
        - ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `: exclusiveMinimum: ` -10000000.0 `; exclusiveMaximum: ` 10000000.0 `
        - ` anyOf 2 ` — ` object `
            - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -10000000.0 `; exclusiveMaximum: ` 10000000.0 `
            - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -10000000.0 `; exclusiveMaximum: ` 10000000.0 `
            - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -10000000.0 `; exclusiveMaximum: ` 10000000.0 `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Make an exploded view: occurrences moved apart, shown with `explode.show`. The design keeps\nits placements. One undo step. With `moves`, each occurrence moves as given; otherwise,\noccupied groups immediately below the common enclosing occurrence move away from their\nmean centre by `scale` times their offset.",
  "properties": {
    "moves": {
      "description": "The moves, instead of the automatic view (at most 10 000): each an `occurrence` (by id or\nname, or a component's name for its first occurrence) and its `translate`, in mm, as\n[x, y, z] or {x, y, z}, less than 1e7 in length. An occurrence named twice is moved by\nthe last.",
      "items": {
        "properties": {
          "occurrence": {
            "type": [
              "number",
              "string"
            ]
          },
          "translate": {
            "anyOf": [
              {
                "items": {
                  "exclusiveMaximum": 10000000.0,
                  "exclusiveMinimum": -10000000.0,
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              },
              {
                "properties": {
                  "x": {
                    "exclusiveMaximum": 10000000.0,
                    "exclusiveMinimum": -10000000.0,
                    "type": "number"
                  },
                  "y": {
                    "exclusiveMaximum": 10000000.0,
                    "exclusiveMinimum": -10000000.0,
                    "type": "number"
                  },
                  "z": {
                    "exclusiveMaximum": 10000000.0,
                    "exclusiveMinimum": -10000000.0,
                    "type": "number"
                  }
                },
                "required": [
                  "x",
                  "y",
                  "z"
                ],
                "type": "object"
              }
            ]
          }
        },
        "required": [
          "occurrence",
          "translate"
        ],
        "type": "object"
      },
      "maxItems": 10000,
      "type": "array"
    },
    "name": {
      "default": null,
      "description": "The view's name. Default: \"Exploded View\" and the first number no view's name has.",
      "type": [
        "string",
        "null"
      ]
    },
    "scale": {
      "description": "For the automatic view: how far each occupied sibling group moves away from their\nmean centre, as a multiple of its offset (a number from -100 to 100). Default: 1.\nNot read, and so not checked, when `moves` is given.",
      "maximum": 100,
      "minimum": -100,
      "type": "number"
    }
  },
  "title": "ExplodeCreateParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`explode.create\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` moves ` | ` array ` of ([` ExplodeMoveInfo `](#output-json-schema-type-explodemoveinfo)) | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` view ` | ` integer ` | Yes | The new view's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` moves `

- ` Array item ` — [` ExplodeMoveInfo `](#output-json-schema-type-explodemoveinfo)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type ExplodeMoveInfo

` object `

One move of an exploded view.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrence ` | ` integer ` | Yes | The occurrence, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` translate ` | ` array ` of (` number `) | Yes | How far it moves, in mm (world). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ExplodeMoveInfo": {
      "description": "One move of an exploded view.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "occurrence": {
          "description": "The occurrence, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "translate": {
          "description": "How far it moves, in mm (world).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "occurrence",
        "translate"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `explode.create` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "moves": {
      "items": {
        "$ref": "#/$defs/ExplodeMoveInfo"
      },
      "type": "array"
    },
    "name": {
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "view": {
      "description": "The new view's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "view",
    "name",
    "moves"
  ],
  "title": "ExplodeCreated",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name?; scale? (automatic: occupied sibling groups pushed away from their mean centre by scale × their offset, default 1); moves?: [{occurrence, translate: [x,y,z]}] (instead of automatic)
```

```json
{
  "disabled_reason": "Exploded View pulls components apart, so the design needs two or more of them (New Component, Insert Design or Create Components from Bodies)",
  "enabled": false,
  "icon": "explode",
  "id": "explode.create",
  "label": "Exploded View",
  "panel": "ASSEMBLE",
  "params": "name?; scale? (automatic: occupied sibling groups pushed away from their mean centre by scale × their offset, default 1); moves?: [{occurrence, translate: [x,y,z]}] (instead of automatic)",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/explode.create.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/explode.create.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/explode.create.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/explode.create.md) | metadata changed | input: modified |
| [0.52.0](../../0.52.0/commands/explode.create.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/explode.create.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/explode.create.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/explode.create.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/explode.create.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/explode.create.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/explode.create.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
