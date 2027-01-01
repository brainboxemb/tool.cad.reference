{
  "referenceBackend": "solidcraft",
  "referenceCategory": "model",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "model.threads",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/model.threads.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/model.threads.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/model.threads.json)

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
| ` threads ` | ` array ` of ([` ModelThread `](#output-json-schema-type-modelthread)) | Yes | The threads, cosmetic and modelled, in timeline order. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` threads `

- ` Array item ` — [` ModelThread `](#output-json-schema-type-modelthread)

### Referenced types

#### Output JSON Schema type ModelThread

` object `

A thread: on which cylinder, its size, and the threaded part of the axis.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axis ` | ` array ` of (` number `) | Yes | The axis direction, a unit vector. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` axis_point ` | ` array ` of (` number `) | Yes | A point on the axis, which \`start\` and \`end\` are measured from. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` body ` | ` string ` | Yes | The body it is on. |  |
| ` designation ` | ` string ` | Yes | Its size and any tolerance class, such as \`M6x1\`, \`M8-6g\` or \`1/4-20 UNC-2A\`. |  |
| ` end ` | ` number ` | Yes | Where it ends (mm). | format: ` "double" ` |
| ` feature ` | ` integer ` | Yes | The id of the thread feature. | minimum: ` 0 `; format: ` "uint64" ` |
| ` hand ` | [` ThreadHand `](#output-json-schema-type-threadhand) | Yes | Which way it turns. |  |
| ` internal ` | ` boolean ` | Yes | Whether it is cut into a hole rather than on a shaft. |  |
| ` major_diameter ` | ` number ` | Yes | Its major diameter (mm). | format: ` "double" ` |
| ` pitch ` | ` number ` | Yes | Its pitch (mm). | format: ` "double" ` |
| ` radius ` | ` number ` | Yes | The radius of the cylindrical face it is on (mm). | format: ` "double" ` |
| ` series ` | [` ThreadSeries `](#output-json-schema-type-threadseries) | Yes | Its series in the thread catalogue, by its key. |  |
| ` start ` | ` number ` | Yes | Where the threaded part starts along the axis from \`axis\_point\` (mm). | format: ` "double" ` |
| ` starts ` | ` integer ` | Yes | How many starts it has. | minimum: ` 0 `; format: ` "uint32" ` |
| ` class ` | ` string \| null ` | No | Its tolerance class as written (a Thread's \`class\`, a tapped hole's \`thread\_class\`), such as \`6g\` or \`2B\`. Left out when none was given. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ThreadHand

` string ` \| ` "both" `

Which way a thread turns.

- ` oneOf 1 ` — ` string `: enum: ` ["right", "left"] `
- ` oneOf 2 ` — ` "both" `: A right- and a left-handed groove crossing on one face (a reversing screw).

#### Output JSON Schema type ThreadSeries

` "iso_metric_coarse" ` \| ` "iso_metric_fine" ` \| ` "mj" ` \| ` "unc" ` \| ` "unf" ` \| ` "unef" ` \| ` "un_constant_pitch" ` \| ` "uns" ` \| ` "unj" ` \| ` "npt" ` \| ` "nptf" ` \| ` "npsm" ` \| ` "npsl" ` \| ` "npsh" ` \| ` "bspp_g" ` \| ` "bspt_r" ` \| ` "pg" ` \| ` "acme" ` \| ` "stub_acme" ` \| ` "trapezoidal" ` \| ` "square" ` \| ` "buttress_metric" ` \| ` "buttress_inch" ` \| ` "whitworth_bsw" ` \| ` "whitworth_bsf" ` \| ` "ba" ` \| ` "knuckle" ` \| ` "sti_inch" ` \| ` "sti_metric" ` \| ` "camera_filter" ` \| ` "custom" `

A series of the thread catalogue, by its key: the items of the thread service's catalogue, in its order, each under the catalogue's name for it; the last, custom, a thread off the standards' lists, made from its designation (\`Custom 10x1.5x60\` for a 60 degree V, \`Custom Tr20x2.5\`).

- ` oneOf 1 ` — ` "iso_metric_coarse" `: ISO metric coarse (M).
- ` oneOf 2 ` — ` "iso_metric_fine" `: ISO metric fine (M).
- ` oneOf 3 ` — ` "mj" `: MJ.
- ` oneOf 4 ` — ` "unc" `: UNC.
- ` oneOf 5 ` — ` "unf" `: UNF.
- ` oneOf 6 ` — ` "unef" `: UNEF.
- ` oneOf 7 ` — ` "un_constant_pitch" `: UN constant pitch.
- ` oneOf 8 ` — ` "uns" `: UNS special sizes.
- ` oneOf 9 ` — ` "unj" `: UNJ.
- ` oneOf 10 ` — ` "npt" `: NPT.
- ` oneOf 11 ` — ` "nptf" `: NPTF.
- ` oneOf 12 ` — ` "npsm" `: NPSM.
- ` oneOf 13 ` — ` "npsl" `: NPSL.
- ` oneOf 14 ` — ` "npsh" `: NPSH.
- ` oneOf 15 ` — ` "bspp_g" `: BSPP (G).
- ` oneOf 16 ` — ` "bspt_r" `: BSPT (R, Rp, Rc).
- ` oneOf 17 ` — ` "pg" `: Pg.
- ` oneOf 18 ` — ` "acme" `: Acme.
- ` oneOf 19 ` — ` "stub_acme" `: Stub Acme.
- ` oneOf 20 ` — ` "trapezoidal" `: Trapezoidal (Tr).
- ` oneOf 21 ` — ` "square" `: Square.
- ` oneOf 22 ` — ` "buttress_metric" `: Buttress, metric (DIN 513).
- ` oneOf 23 ` — ` "buttress_inch" `: Buttress, inch (ANSI B1.9).
- ` oneOf 24 ` — ` "whitworth_bsw" `: Whitworth BSW.
- ` oneOf 25 ` — ` "whitworth_bsf" `: Whitworth BSF.
- ` oneOf 26 ` — ` "ba" `: BA.
- ` oneOf 27 ` — ` "knuckle" `: Knuckle (Rd, DIN 405).
- ` oneOf 28 ` — ` "sti_inch" `: STI, inch.
- ` oneOf 29 ` — ` "sti_metric" `: STI, metric.
- ` oneOf 30 ` — ` "camera_filter" `: Camera filter (ISO 1948).
- ` oneOf 31 ` — ` "custom" `: Custom.

### Exact Output JSON Schema

```json
{
  "$defs": {
    "ModelThread": {
      "description": "A thread: on which cylinder, its size, and the threaded part of the axis.",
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
        "class": {
          "description": "Its tolerance class as written (a Thread's `class`, a tapped hole's `thread_class`), such as\n`6g` or `2B`. Left out when none was given.",
          "type": [
            "string",
            "null"
          ]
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
        "series": {
          "$ref": "#/$defs/ThreadSeries",
          "description": "Its series in the thread catalogue, by its key."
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
        "series",
        "hand",
        "starts",
        "axis_point",
        "axis",
        "start",
        "end"
      ],
      "type": "object"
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
    },
    "ThreadSeries": {
      "description": "A series of the thread catalogue, by its key: the items of the thread service's catalogue, in its order, each under the catalogue's name for it; the last, custom, a thread off the standards' lists, made from its designation (`Custom 10x1.5x60` for a 60 degree V, `Custom Tr20x2.5`).",
      "oneOf": [
        {
          "const": "iso_metric_coarse",
          "description": "ISO metric coarse (M).",
          "type": "string"
        },
        {
          "const": "iso_metric_fine",
          "description": "ISO metric fine (M).",
          "type": "string"
        },
        {
          "const": "mj",
          "description": "MJ.",
          "type": "string"
        },
        {
          "const": "unc",
          "description": "UNC.",
          "type": "string"
        },
        {
          "const": "unf",
          "description": "UNF.",
          "type": "string"
        },
        {
          "const": "unef",
          "description": "UNEF.",
          "type": "string"
        },
        {
          "const": "un_constant_pitch",
          "description": "UN constant pitch.",
          "type": "string"
        },
        {
          "const": "uns",
          "description": "UNS special sizes.",
          "type": "string"
        },
        {
          "const": "unj",
          "description": "UNJ.",
          "type": "string"
        },
        {
          "const": "npt",
          "description": "NPT.",
          "type": "string"
        },
        {
          "const": "nptf",
          "description": "NPTF.",
          "type": "string"
        },
        {
          "const": "npsm",
          "description": "NPSM.",
          "type": "string"
        },
        {
          "const": "npsl",
          "description": "NPSL.",
          "type": "string"
        },
        {
          "const": "npsh",
          "description": "NPSH.",
          "type": "string"
        },
        {
          "const": "bspp_g",
          "description": "BSPP (G).",
          "type": "string"
        },
        {
          "const": "bspt_r",
          "description": "BSPT (R, Rp, Rc).",
          "type": "string"
        },
        {
          "const": "pg",
          "description": "Pg.",
          "type": "string"
        },
        {
          "const": "acme",
          "description": "Acme.",
          "type": "string"
        },
        {
          "const": "stub_acme",
          "description": "Stub Acme.",
          "type": "string"
        },
        {
          "const": "trapezoidal",
          "description": "Trapezoidal (Tr).",
          "type": "string"
        },
        {
          "const": "square",
          "description": "Square.",
          "type": "string"
        },
        {
          "const": "buttress_metric",
          "description": "Buttress, metric (DIN 513).",
          "type": "string"
        },
        {
          "const": "buttress_inch",
          "description": "Buttress, inch (ANSI B1.9).",
          "type": "string"
        },
        {
          "const": "whitworth_bsw",
          "description": "Whitworth BSW.",
          "type": "string"
        },
        {
          "const": "whitworth_bsf",
          "description": "Whitworth BSF.",
          "type": "string"
        },
        {
          "const": "ba",
          "description": "BA.",
          "type": "string"
        },
        {
          "const": "knuckle",
          "description": "Knuckle (Rd, DIN 405).",
          "type": "string"
        },
        {
          "const": "sti_inch",
          "description": "STI, inch.",
          "type": "string"
        },
        {
          "const": "sti_metric",
          "description": "STI, metric.",
          "type": "string"
        },
        {
          "const": "camera_filter",
          "description": "Camera filter (ISO 1948).",
          "type": "string"
        },
        {
          "const": "custom",
          "description": "Custom.",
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
      "description": "The threads, cosmetic and modelled, in timeline order.",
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
no parameters → threads: [{feature, body, designation, major_diameter, radius, pitch, internal, series, class?, hand, starts, axis_point, axis, start, end}] (mm), the threads of the design as built, cosmetic and modelled, in timeline order: none from a suppressed feature or one past the history marker. Read-only
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "model.threads",
  "label": "List Threads",
  "panel": "",
  "params": "no parameters → threads: [{feature, body, designation, major_diameter, radius, pitch, internal, series, class?, hand, starts, axis_point, axis, start, end}] (mm), the threads of the design as built, cosmetic and modelled, in timeline order: none from a suppressed feature or one past the history marker. Read-only",
  "ribbon": [],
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | output: modified |
| 0.54.1 | unchanged | output: modified |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | output: modified |
| 0.50.0 | unchanged | output: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
