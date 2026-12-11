{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "component.move_sketches.to_parts",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/component.move_sketches.to_parts.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/component.move_sketches.to_parts.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/component.move_sketches.to_parts.json)

## Input JSON Schema

Move sketches to the part whose face they are drawn on (\`component.move\_sketches.to\_parts\`), in one undo step. A sketch whose plane is an exactly attached face of a part's body goes to that part, staying where it is on the face; the others stay where they are.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sketches ` | ` array ` of ([` IdOrName `](#input-json-schema-type-idorname)) | No | The sketches to look at, by id or name. Default: every sketch in the design. |  |


### Structure: ` sketches `

- ` Array item ` — [` IdOrName `](#input-json-schema-type-idorname)

### Referenced types

#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "IdOrName": {
      "description": "A feature's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Move sketches to the part whose face they are drawn on (`component.move_sketches.to_parts`),\nin one undo step. A sketch whose plane is an exactly attached face of a part's body goes to\nthat part, staying where it is on the face; the others stay where they are.",
  "properties": {
    "sketches": {
      "description": "The sketches to look at, by id or name. Default: every sketch in the design.",
      "items": {
        "$ref": "#/$defs/IdOrName"
      },
      "type": "array"
    }
  },
  "title": "MoveSketchesToPartsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.move\_sketches.to\_parts\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kept ` | ` array ` of ([` SketchKeptInPlace `](#output-json-schema-type-sketchkeptinplace)) | Yes | The sketches that stayed, each with the reason. |  |
| ` moved ` | ` integer ` | Yes | How many sketches moved, and how many stayed. | minimum: ` 0 `; format: ` "uint" ` |
| ` sketches ` | ` array ` of ([` SketchMovedToPart `](#output-json-schema-type-sketchmovedtopart)) | Yes | The sketches that moved, each with the part it went to. |  |
| ` stayed ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` kept `

- ` Array item ` — [` SketchKeptInPlace `](#output-json-schema-type-sketchkeptinplace)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` sketches `

- ` Array item ` — [` SketchMovedToPart `](#output-json-schema-type-sketchmovedtopart)

### Referenced types

#### Output JSON Schema type SketchKeptInPlace

` object `

A sketch \`component.move\_sketches.to\_parts\` left where it was, and why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` code ` | ` string ` | Yes | Why, as a code: \`not\_on\_face\`, \`no\_exact\_attachment\`, \`design\_body\`, \`part\_missing\` or \`already\_in\_part\`; and in words. |  |
| ` name ` | ` string ` | Yes |  |  |
| ` reason ` | ` string ` | Yes |  |  |
| ` sketch ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SketchMovedToPart

` object `

A sketch \`component.move\_sketches.to\_parts\` moved.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The part it went to: its component id and name. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` part ` | ` string ` | Yes |  |  |
| ` sketch ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "SketchKeptInPlace": {
      "description": "A sketch `component.move_sketches.to_parts` left where it was, and why.",
      "properties": {
        "code": {
          "description": "Why, as a code: `not_on_face`, `no_exact_attachment`, `design_body`, `part_missing` or\n`already_in_part`; and in words.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "reason": {
          "type": "string"
        },
        "sketch": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "sketch",
        "name",
        "code",
        "reason"
      ],
      "type": "object"
    },
    "SketchMovedToPart": {
      "description": "A sketch `component.move_sketches.to_parts` moved.",
      "properties": {
        "component": {
          "description": "The part it went to: its component id and name.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "part": {
          "type": "string"
        },
        "sketch": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "sketch",
        "name",
        "component",
        "part"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.move_sketches.to_parts` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "kept": {
      "description": "The sketches that stayed, each with the reason.",
      "items": {
        "$ref": "#/$defs/SketchKeptInPlace"
      },
      "type": "array"
    },
    "moved": {
      "description": "How many sketches moved, and how many stayed.",
      "format": "uint",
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
    "sketches": {
      "description": "The sketches that moved, each with the part it went to.",
      "items": {
        "$ref": "#/$defs/SketchMovedToPart"
      },
      "type": "array"
    },
    "stayed": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "moved",
    "stayed",
    "sketches",
    "kept"
  ],
  "title": "MoveSketchesToPartsResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sketches?: [ids or names] (default: every sketch in the design) → moved, stayed, sketches [{sketch, name, component, part}], kept [{sketch, name, code, reason}]. Each sketch whose plane is an exactly attached face of a part's body goes to that part, as component.move_sketches moves it, and stays where it is on the face; the others (on an origin, construction or fixed plane, on a body of the design itself, or already in their part) stay where they are. One undo step
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "move",
  "id": "component.move_sketches.to_parts",
  "label": "Move Sketches to Their Parts",
  "panel": "",
  "params": "sketches?: [ids or names] (default: every sketch in the design) → moved, stayed, sketches [{sketch, name, component, part}], kept [{sketch, name, code, reason}]. Each sketch whose plane is an exactly attached face of a part's body goes to that part, as component.move_sketches moves it, and stays where it is on the face; the others (on an origin, construction or fixed plane, on a body of the design itself, or already in their part) stay where they are. One undo step",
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
| [0.61.0](../../0.61.0/commands/component.move_sketches.to_parts.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/component.move_sketches.to_parts.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/component.move_sketches.to_parts.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/component.move_sketches.to_parts.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/component.move_sketches.to_parts.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/component.move_sketches.to_parts.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/component.move_sketches.to_parts.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/component.move_sketches.to_parts.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/component.move_sketches.to_parts.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/component.move_sketches.to_parts.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/component.move_sketches.to_parts.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
