{
  "referenceBackend": "solidcraft",
  "referenceCategory": "model",
  "referenceKind": "command",
  "referenceVersion": "0.53.0",
  "title": "model.threads",
  "type": "reference",
  "url": "/solidcraft/0.53.0/commands/model.threads.html"
}

[Registry JSON](../../../../solidcraft/0.53.0/commands/model.threads.json) · [Exact engine.describe JSON](../../../../solidcraft/0.53.0/describe/model.threads.json)

## Input JSON Schema

List the design's cosmetic threads.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List the design's cosmetic threads.",
  "title": "ModelThreadsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`model.threads\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` threads ` | ` array ` of ([` ModelThread `](#output-json-schema-type-modelthread)) | Yes | The cosmetic threads, in timeline order. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` threads `

- ` Array item ` — [` ModelThread `](#output-json-schema-type-modelthread)

### Referenced types

#### Output JSON Schema type ModelThread

` object `

A cosmetic thread: on which cylinder, its size, and the threaded part of the axis.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axis ` | ` array ` of (` number `) | Yes | The axis direction, a unit vector. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` axis_point ` | ` array ` of (` number `) | Yes | A point on the axis, which \`start\` and \`end\` are measured from. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` body ` | ` string ` | Yes | The body it is on. |  |
| ` designation ` | ` string ` | Yes | Its size and any tolerance class, such as \`M6x1\`, \`M8-6g\` or \`1/4-20 UNC-2A\`. |  |
| ` end ` | ` number ` | Yes | Where it ends (mm). | format: ` "double" ` |
| ` feature ` | ` integer ` | Yes | The id of the thread feature. | minimum: ` 0 `; format: ` "uint64" ` |
| ` form ` | [` ThreadForm `](#output-json-schema-type-threadform) | Yes | Its form. |  |
| ` hand ` | [` ThreadHand `](#output-json-schema-type-threadhand) | Yes | Which way it turns. |  |
| ` internal ` | ` boolean ` | Yes | Whether it is cut into a hole rather than on a shaft. |  |
| ` major_diameter ` | ` number ` | Yes | Its major diameter (mm). | format: ` "double" ` |
| ` pitch ` | ` number ` | Yes | Its pitch (mm). | format: ` "double" ` |
| ` radius ` | ` number ` | Yes | The radius of the cylindrical face it is on (mm). | format: ` "double" ` |
| ` start ` | ` number ` | Yes | Where the threaded part starts along the axis from \`axis\_point\` (mm). | format: ` "double" ` |
| ` starts ` | ` integer ` | Yes | How many starts it has. | minimum: ` 0 `; format: ` "uint32" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ThreadForm

` string `

A thread form: ISO metric and Unified inch 60°, metric trapezoidal 30°, Acme 29°, metric buttress 3°/30°, buttress inch 7°/45°, square, the 55° and 60° pipe threads, and a custom profile (the ISO 68-1 basic profile at the included angle its designation gives). enum: ` ["metric", "unified", "trapezoidal", "acme", "buttress", "buttress_asme", "square", "bspp", "rp", "bspt", "npt", "custom"] `


#### Output JSON Schema type ThreadHand

` string ` \| ` "both" `

Which way a thread turns.

- ` oneOf 1 ` — ` string `: enum: ` ["right", "left"] `
- ` oneOf 2 ` — ` "both" `: A right- and a left-handed groove crossing on one face (a reversing screw).

### Exact Output JSON Schema

```json
{
  "$defs": {
    "ModelThread": {
      "description": "A cosmetic thread: on which cylinder, its size, and the threaded part of the axis.",
      "properties": {
        "axis": {
          "description": "The axis direction, a unit vector.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "axis_point": {
          "description": "A point on the axis, which `start` and `end` are measured from.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "body": {
          "description": "The body it is on.",
          "type": "string"
        },
        "designation": {
          "description": "Its size and any tolerance class, such as `M6x1`, `M8-6g` or `1/4-20 UNC-2A`.",
          "type": "string"
        },
        "end": {
          "description": "Where it ends (mm).",
          "format": "double",
          "type": "number"
        },
        "feature": {
          "description": "The id of the thread feature.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "form": {
          "$ref": "#/$defs/ThreadForm",
          "description": "Its form."
        },
        "hand": {
          "$ref": "#/$defs/ThreadHand",
          "description": "Which way it turns."
        },
        "internal": {
          "description": "Whether it is cut into a hole rather than on a shaft.",
          "type": "boolean"
        },
        "major_diameter": {
          "description": "Its major diameter (mm).",
          "format": "double",
          "type": "number"
        },
        "pitch": {
          "description": "Its pitch (mm).",
          "format": "double",
          "type": "number"
        },
        "radius": {
          "description": "The radius of the cylindrical face it is on (mm).",
          "format": "double",
          "type": "number"
        },
        "start": {
          "description": "Where the threaded part starts along the axis from `axis_point` (mm).",
          "format": "double",
          "type": "number"
        },
        "starts": {
          "description": "How many starts it has.",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "feature",
        "body",
        "designation",
        "major_diameter",
        "radius",
        "pitch",
        "internal",
        "form",
        "hand",
        "starts",
        "axis_point",
        "axis",
        "start",
        "end"
      ],
      "type": "object"
    },
    "ThreadForm": {
      "description": "A thread form: ISO metric and Unified inch 60°, metric trapezoidal 30°, Acme 29°, metric buttress 3°/30°,\nbuttress inch 7°/45°, square, the 55° and 60° pipe threads, and a custom profile (the ISO 68-1\nbasic profile at the included angle its designation gives).",
      "enum": [
        "metric",
        "unified",
        "trapezoidal",
        "acme",
        "buttress",
        "buttress_asme",
        "square",
        "bspp",
        "rp",
        "bspt",
        "npt",
        "custom"
      ],
      "type": "string"
    },
    "ThreadHand": {
      "description": "Which way a thread turns.",
      "oneOf": [
        {
          "enum": [
            "right",
            "left"
          ],
          "type": "string"
        },
        {
          "const": "both",
          "description": "A right- and a left-handed groove crossing on one face (a reversing screw).",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `model.threads` returns.",
  "properties": {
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
    "threads": {
      "description": "The cosmetic threads, in timeline order.",
      "items": {
        "$ref": "#/$defs/ModelThread"
      },
      "type": "array"
    }
  },
  "required": [
    "threads"
  ],
  "title": "ModelThreads",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text

```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "model.threads",
  "label": "List Threads",
  "panel": "",
  "params": "",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/model.threads.md) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/model.threads.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/model.threads.md) | unchanged | output: modified |
| [0.54.1](../../0.54.1/commands/model.threads.md) | unchanged | output: modified |
| 0.53.0 (current) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/model.threads.md) | unchanged | output: modified |
| [0.50.0](../../0.50.0/commands/model.threads.md) | unchanged | output: modified |
| [0.49.0](../../0.49.0/commands/model.threads.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/model.threads.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/model.threads.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/model.threads.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/model.threads.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
