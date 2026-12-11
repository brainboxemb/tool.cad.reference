{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "component.move_sketches",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/component.move_sketches.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/component.move_sketches.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/component.move_sketches.json)

## Input JSON Schema

Move sketches into another component. They keep their own coordinates (\`component.move\_features\` keeps them where they are in the world), except that a sketch on an exactly attached face stays where it is on the face.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | [` ComponentRef `](#input-json-schema-type-componentref) | Yes | The component they go to, by id or name. |  |
| ` sketches ` | ` string ` \| ` array ` of (` string ` \| ` integer `) | Yes | The sketches: one name, or a list of 1 to 10000 names and ids. A number is an id; a string is an exact name, then an id. |  |


### Structure: ` sketches `

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string ` \| ` integer `): minItems: ` 1 `; maxItems: ` 10000 `
    - ` Array item ` — ` string ` \| ` integer `
        - ` anyOf 1 ` — ` string `
        - ` anyOf 2 ` — ` integer `: minimum: ` 0 `

### Referenced types

#### Input JSON Schema type ComponentRef

` number \| string `

A component's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ComponentRef": {
      "description": "A component's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Move sketches into another component. They keep their own coordinates (`component.move_features`\nkeeps them where they are in the world), except that a sketch on an exactly attached face\nstays where it is on the face.",
  "properties": {
    "component": {
      "$ref": "#/$defs/ComponentRef",
      "description": "The component they go to, by id or name."
    },
    "sketches": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "anyOf": [
              {
                "type": "string"
              },
              {
                "minimum": 0,
                "type": "integer"
              }
            ]
          },
          "maxItems": 10000,
          "minItems": 1,
          "type": "array"
        }
      ],
      "description": "The sketches: one name, or a list of 1 to 10000 names and ids. A number is an id; a string is an exact name, then an id."
    }
  },
  "required": [
    "component",
    "sketches"
  ],
  "title": "MoveSketchesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.move\_sketches\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The component they went to, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` sketches ` | ` array ` of (` integer `) | Yes | The sketches that moved, by feature id. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` sketches `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.move_sketches` returns.",
  "properties": {
    "component": {
      "description": "The component they went to, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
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
    },
    "sketches": {
      "description": "The sketches that moved, by feature id.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    }
  },
  "required": [
    "sketches",
    "component"
  ],
  "title": "MoveSketchesResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sketches: [ids or names] (a number is an id; a string is an exact name, then an id), component; the sketches keep their own coordinates (component.move_features keeps them where they are in the world), except that a sketch on an exactly attached face stays where it is on the face
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "move",
  "id": "component.move_sketches",
  "label": "Move Sketches to Component",
  "panel": "",
  "params": "sketches: [ids or names] (a number is an id; a string is an exact name, then an id), component; the sketches keep their own coordinates (component.move_features keeps them where they are in the world), except that a sketch on an exactly attached face stays where it is on the face",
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
| [0.61.0](../../0.61.0/commands/component.move_sketches.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/component.move_sketches.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/component.move_sketches.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/component.move_sketches.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/component.move_sketches.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/component.move_sketches.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/component.move_sketches.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/component.move_sketches.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/component.move_sketches.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/component.move_sketches.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/component.move_sketches.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
