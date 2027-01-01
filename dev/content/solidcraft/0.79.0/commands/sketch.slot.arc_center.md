{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.slot.arc_center",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.slot.arc_center.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.slot.arc_center.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.slot.arc_center.json)

## Input JSON Schema

Draw a slot along an arc from its centre, the start of its centre arc and its end or sweep. Returns \`centre\_arc\`: the construction arc along the slot's middle.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` center ` | [` Point2 `](#input-json-schema-type-point2) | Yes | The centre of the arcs, \[x, y\] in mm. |  |
| ` start ` | [` Point2 `](#input-json-schema-type-point2) | Yes | The centre arc's start, \[x, y\] in mm; its distance from \`center\` is the arc's radius. |  |
| ` width ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes | The slot's width, in mm: a number, or an expression over the design's parameters, which makes the width a dimension driven by them. Positive. |  |
| ` end ` | [` Point2 `](#input-json-schema-type-point2) | No | Without \`sweep\`: a point in the direction of the centre arc's end from \`center\` (the arc runs counter-clockwise from \`start\` to it), \[x, y\] in mm. |  |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch (default: the one being edited). |  |
| ` sweep ` | [` Sweep `](#input-json-schema-type-sweep) | No | How far the centre arc turns counter-clockwise, in degrees (0 to 360, not including either). Wins over \`end\`, which is then not read. |  |


### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type Point2

` array ` of (` number `) \| ` object `

A sketch point in mm: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

#### Input JSON Schema type Sweep

` number `

The sweep in degrees, counter-clockwise from \`start\`; the sketch refuses one that is not above 0 and below 360. exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "LengthExpr": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "maxLength": 4096,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        }
      ],
      "description": "A length: a number in the design's length unit, or an expression such as \"w / 2\" or \"30 mm\"."
    },
    "Point2": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "y": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y"
          ],
          "type": "object"
        }
      ],
      "description": "A sketch point in mm: [x, y] or {\"x\", \"y\"}."
    },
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
    },
    "Sweep": {
      "description": "The sweep in degrees, counter-clockwise from `start`; the sketch refuses one that is not above 0 and below 360.",
      "exclusiveMaximum": 1000000000.0,
      "exclusiveMinimum": -1000000000.0,
      "type": "number"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "sweep"
      ]
    },
    {
      "required": [
        "end"
      ]
    }
  ],
  "description": "Draw a slot along an arc from its centre, the start of its centre arc and its end or sweep.\nReturns `centre_arc`: the construction arc along the slot's middle.",
  "properties": {
    "center": {
      "$ref": "#/$defs/Point2",
      "description": "The centre of the arcs, [x, y] in mm."
    },
    "end": {
      "$ref": "#/$defs/Point2",
      "description": "Without `sweep`: a point in the direction of the centre arc's end from `center` (the arc\nruns counter-clockwise from `start` to it), [x, y] in mm."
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
      "description": "The sketch (default: the one being edited)."
    },
    "start": {
      "$ref": "#/$defs/Point2",
      "description": "The centre arc's start, [x, y] in mm; its distance from `center` is the arc's radius."
    },
    "sweep": {
      "$ref": "#/$defs/Sweep",
      "description": "How far the centre arc turns counter-clockwise, in degrees (0 to 360, not including\neither). Wins over `end`, which is then not read."
    },
    "width": {
      "$ref": "#/$defs/LengthExpr",
      "description": "The slot's width, in mm: a number, or an expression over the design's parameters, which\nmakes the width a dimension driven by them. Positive."
    }
  },
  "required": [
    "center",
    "start",
    "width"
  ],
  "title": "ArcSlotCenterParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.slot.arc\_three\_point\` and \`sketch.slot.arc\_center\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` centre_arc ` | ` string \| null ` | Yes | The id of the construction arc along the slot's middle. |  |
| ` constraints ` | ` array ` of (` string `) | Yes | The ids of the constraints made. |  |
| ` curves ` | ` array ` of (` string `) | Yes | The ids of the curves made. |  |
| ` middle ` | ` string \| null ` | Yes | The point held halfway along the construction centre arc. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` created ` | ` not specified ` | No | What it added: \`\{points, curves, constraints, dimensions\}\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` constraints `

- ` Array item ` — ` string `

### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.slot.arc_three_point` and `sketch.slot.arc_center` return.",
  "properties": {
    "centre_arc": {
      "description": "The id of the construction arc along the slot's middle.",
      "type": [
        "string",
        "null"
      ]
    },
    "constraints": {
      "description": "The ids of the constraints made.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "created": {
      "description": "What it added: `{points, curves, constraints, dimensions}`."
    },
    "curves": {
      "description": "The ids of the curves made.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "middle": {
      "description": "The point held halfway along the construction centre arc.",
      "type": [
        "string",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sketch": {
      "description": "The sketch's solve: `{solved, dof}`."
    }
  },
  "required": [
    "curves",
    "constraints",
    "sketch",
    "centre_arc",
    "middle"
  ],
  "title": "ArcSlotResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
center, start: centre arc start, end: direction of the centre arc end (counter-clockwise) or sweep: degrees (0 < sweep < 360), width: number or expression (an expression naming a parameter is a dimension driven by it); returns centre_arc and middle; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "arc_slot_center",
  "id": "sketch.slot.arc_center",
  "label": "Center Point Arc Slot",
  "panel": "CREATE",
  "params": "center, start: centre arc start, end: direction of the centre arc end (counter-clockwise) or sweep: degrees (0 < sweep < 360), width: number or expression (an expression naming a parameter is a dimension driven by it); returns centre_arc and middle; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "ribbon": [
    {
      "group": "Create",
      "in_menu": true,
      "label": "Center Point Arc Slot",
      "tab": "Sketch"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SKETCH"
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
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | metadata changed | input: modified |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
