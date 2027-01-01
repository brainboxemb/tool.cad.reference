{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.arc.center_point",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.arc.center_point.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.arc.center_point.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.arc.center_point.json)

## Input JSON Schema

Draw an arc round a centre, from a start point to an end point or through a sweep.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` center ` | [` SnapPoint `](#input-json-schema-type-snappoint) | Yes | The centre of the arc. |  |
| ` start ` | [` SnapPoint `](#input-json-schema-type-snappoint) | Yes | Where the arc starts. Its distance from \`center\` is the radius. |  |
| ` clockwise ` | ` boolean \| null ` | No | With \`end\`: go clockwise from \`start\` to \`end\`. Default: false, counter-clockwise. | default: ` null ` |
| ` connect ` | ` boolean \| null ` | No | Make a new point that lands exactly on an existing point (the origin too) coincident with it. Default: true. | default: ` null ` |
| ` construction ` | ` boolean \| null ` | No | Draw construction geometry, which is not part of a profile. Default: false. | default: ` null ` |
| ` end ` | [` SnapPoint `](#input-json-schema-type-snappoint) | No | A point in the direction of the arc's end from \`center\`: the arc ends on the ray through it, at the radius. Give \`end\` or \`sweep\`; \`sweep\` wins. |  |
| ` id ` | [` DrawId `](#input-json-schema-type-drawid) \| ` null ` | No | An id for the arc. Default: one of the sketch's own. |  |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch to draw in: its feature id or name. Default: the one being edited. |  |
| ` sweep ` | [` Sweep `](#input-json-schema-type-sweep) \| ` null ` | No | The angle to turn through from \`start\`, in degrees, instead of \`end\`. |  |


### Structure: ` id `

- ` anyOf 1 ` — [` DrawId `](#input-json-schema-type-drawid)
- ` anyOf 2 ` — ` null `

### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Structure: ` sweep `

- ` anyOf 1 ` — [` Sweep `](#input-json-schema-type-sweep)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type DrawId

` string `

An id for the new geometry, such as "base". It may not hold \`\|\`, \`,\`, \`~\`, \`#\` or \`\]\`, which a face name made from it would read as its own.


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

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

#### Input JSON Schema type SnapPoint

[` Point2 `](#input-json-schema-type-point2) \| ` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)) \| ` string ` \| ` object ` \| ` object ` \| ` object ` \| ` object `

A sketch point: \[x, y\] in mm (a coordinate may be an expression), an existing point's id ("l1.end"), \{ref\} or \{at\}, a snap as text ("mid:\<line\>", "on:\<curve\>:x,y", "x:\<a\>+\<b\>:x,y", "vertex:x,y,z"), or a model \{vertex\} or \{on\_edge\}.

- ` anyOf 1 ` — [` Point2 `](#input-json-schema-type-point2)
- ` anyOf 2 ` — ` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)): \[x, y\] where a coordinate may be an expression over the design's parameters and the sketch's other points ("p1.x"), such as \["w / 2", 5\]: a point that follows the parameters and is fixed; text naming no parameter, such as "5", is just that number, in the design's length unit (a JSON number is mm), and does not itself fix the point. minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 3 ` — ` string `: An existing point's id such as "l1.end" or "p3", or a snap such as "mid:l1".
- ` anyOf 4 ` — ` object `: An existing point by id.
    - ` ref ` — ` string ` (required in this object)
- ` anyOf 5 ` — ` object `: A point by place.
    - ` at ` — [` Point2 `](#input-json-schema-type-point2) (required in this object)
- ` anyOf 6 ` — ` object `: A model vertex \[x, y, z\] in mm, projected into the sketch.
    - ` vertex ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 7 ` — ` object `: A point on a model edge \[x, y, z\] in mm, projected into the sketch.
    - ` on_edge ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)

#### Input JSON Schema type Sweep

` number `

The angle the arc turns through, in degrees: positive counter-clockwise from \`start\`, negative clockwise. Not 0, and less than 360 in size. exclusiveMinimum: ` -360 `; exclusiveMaximum: ` 360 `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawId": {
      "description": "An id for the new geometry, such as \"base\". It may not hold `|`, `,`, `~`, `#` or `]`, which a face name made from it would read as its own.",
      "type": "string"
    },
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
    "Point3": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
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
            },
            "z": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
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
      ],
      "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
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
    "SnapPoint": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point2"
        },
        {
          "description": "[x, y] where a coordinate may be an expression over the design's parameters and the sketch's other points (\"p1.x\"), such as [\"w / 2\", 5]: a point that follows the parameters and is fixed; text naming no parameter, such as \"5\", is just that number, in the design's length unit (a JSON number is mm), and does not itself fix the point.",
          "items": {
            "$ref": "#/$defs/LengthExpr"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        {
          "description": "An existing point's id such as \"l1.end\" or \"p3\", or a snap such as \"mid:l1\".",
          "type": "string"
        },
        {
          "description": "An existing point by id.",
          "properties": {
            "ref": {
              "type": "string"
            }
          },
          "required": [
            "ref"
          ],
          "type": "object"
        },
        {
          "description": "A point by place.",
          "properties": {
            "at": {
              "$ref": "#/$defs/Point2"
            }
          },
          "required": [
            "at"
          ],
          "type": "object"
        },
        {
          "description": "A model vertex [x, y, z] in mm, projected into the sketch.",
          "properties": {
            "vertex": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "vertex"
          ],
          "type": "object"
        },
        {
          "description": "A point on a model edge [x, y, z] in mm, projected into the sketch.",
          "properties": {
            "on_edge": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "on_edge"
          ],
          "type": "object"
        }
      ],
      "description": "A sketch point: [x, y] in mm (a coordinate may be an expression), an existing point's id (\"l1.end\"), {ref} or {at}, a snap as text (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", \"vertex:x,y,z\"), or a model {vertex} or {on_edge}."
    },
    "Sweep": {
      "description": "The angle the arc turns through, in degrees: positive counter-clockwise from `start`, negative clockwise. Not 0, and less than 360 in size.",
      "exclusiveMaximum": 360,
      "exclusiveMinimum": -360,
      "type": "number"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Draw an arc round a centre, from a start point to an end point or through a sweep.",
  "properties": {
    "center": {
      "$ref": "#/$defs/SnapPoint",
      "description": "The centre of the arc."
    },
    "clockwise": {
      "default": null,
      "description": "With `end`: go clockwise from `start` to `end`. Default: false, counter-clockwise.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "connect": {
      "default": null,
      "description": "Make a new point that lands exactly on an existing point (the origin too) coincident with\nit. Default: true.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "construction": {
      "default": null,
      "description": "Draw construction geometry, which is not part of a profile. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "end": {
      "$ref": "#/$defs/SnapPoint",
      "description": "A point in the direction of the arc's end from `center`: the arc ends on the ray through\nit, at the radius. Give `end` or `sweep`; `sweep` wins."
    },
    "id": {
      "anyOf": [
        {
          "$ref": "#/$defs/DrawId"
        },
        {
          "type": "null"
        }
      ],
      "description": "An id for the arc. Default: one of the sketch's own."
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
      "description": "The sketch to draw in: its feature id or name. Default: the one being edited."
    },
    "start": {
      "$ref": "#/$defs/SnapPoint",
      "description": "Where the arc starts. Its distance from `center` is the radius."
    },
    "sweep": {
      "anyOf": [
        {
          "$ref": "#/$defs/Sweep"
        },
        {
          "type": "null"
        }
      ],
      "description": "The angle to turn through from `start`, in degrees, instead of `end`."
    }
  },
  "required": [
    "center",
    "start"
  ],
  "title": "ArcCenterPointParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What a centre-point arc returns: also where it really ends.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraints ` | ` array ` of (` string `) | Yes | The ids of the constraints added besides the curves' own: a coincident for a point that landed on an existing one, a point on the curve for a point that was given by id, a radius for a size given as an expression, what \`infer\` added. |  |
| ` curves ` | ` array ` of (` string `) | Yes | The ids of the curves drawn, in order. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` created ` | [` Created `](#output-json-schema-type-created) \| ` null ` | No | Everything the call added to the sketch: \`\{points, curves, constraints, dimensions\}\`, and \`wires\` when there are any. |  |
| ` end ` | ` array \| null ` | No | Where the arc was drawn to, \[x, y\] in mm: on the ray from \`center\` through the \`end\` given, at the radius. Left out when \`end\` is a point of the sketch. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warnings ` | ` array ` of (` string `) | No | Says so when the arc doesn't end at the \`end\` given. |  |


### Structure: ` constraints `

- ` Array item ` — ` string `

### Structure: ` created `

- ` anyOf 1 ` — [` Created `](#output-json-schema-type-created)
- ` anyOf 2 ` — ` null `

### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` end `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type Created

` object `

What a command added to its sketch: the ids that the sketch has now and did not before.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraints ` | ` array ` of (` string `) | Yes | Constraint ids, dimensions not among them. |  |
| ` curves ` | ` array ` of (` string `) | Yes | Curve ids. |  |
| ` dimensions ` | ` array ` of (` string `) | Yes | Dimension ids. |  |
| ` points ` | ` array ` of (` string `) | Yes | Point ids. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` wires ` | ` array ` of (` string `) | No | The ids of 3D curves, when the command made any. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Created": {
      "description": "What a command added to its sketch: the ids that the sketch has now and did not before.",
      "properties": {
        "constraints": {
          "description": "Constraint ids, dimensions not among them.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "curves": {
          "description": "Curve ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "dimensions": {
          "description": "Dimension ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "points": {
          "description": "Point ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "wires": {
          "description": "The ids of 3D curves, when the command made any.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "points",
        "curves",
        "constraints",
        "dimensions"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What a centre-point arc returns: also where it really ends.",
  "properties": {
    "constraints": {
      "description": "The ids of the constraints added besides the curves' own: a coincident for a point that\nlanded on an existing one, a point on the curve for a point that was given by id, a radius\nfor a size given as an expression, what `infer` added.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "created": {
      "anyOf": [
        {
          "$ref": "#/$defs/Created"
        },
        {
          "type": "null"
        }
      ],
      "description": "Everything the call added to the sketch: `{points, curves, constraints, dimensions}`, and\n`wires` when there are any."
    },
    "curves": {
      "description": "The ids of the curves drawn, in order.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "end": {
      "description": "Where the arc was drawn to, [x, y] in mm: on the ray from `center` through the `end` given,\nat the radius. Left out when `end` is a point of the sketch.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": [
        "array",
        "null"
      ]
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
    "sketch": {
      "description": "The sketch's solve: `{solved, dof}`."
    },
    "warnings": {
      "description": "Says so when the arc doesn't end at the `end` given.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "curves",
    "constraints",
    "sketch"
  ],
  "title": "CenterArcResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
center, start, end (only its direction from center counts: the arc keeps the radius of start, the reply's end says where it stops, and "<arc id>.end" starts the next curve there; counter-clockwise from start; clockwise?: bool for clockwise) | center, start, sweep: signed degrees (with end: it must lie on the sweep's ray, within 1e-3 rad, else refused; clockwise: true beside a positive sweep is refused, clockwise: false beside a negative sweep is accepted and ignored); construction?: bool; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works; connect?: bool (default true: a new point landing exactly on an existing point, the origin too, is joined to it: merged into it when neither point is special (the origin, linked, fixed, placed by or named in expressions, owned by a pattern or offset), otherwise made coincident with it; a point placed by expressions is not joined; `sketch.point` with an `id` keeps its point and makes it coincident). Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "arc_center",
  "id": "sketch.arc.center_point",
  "label": "Center Point Arc",
  "panel": "CREATE",
  "params": "center, start, end (only its direction from center counts: the arc keeps the radius of start, the reply's end says where it stops, and \"<arc id>.end\" starts the next curve there; counter-clockwise from start; clockwise?: bool for clockwise) | center, start, sweep: signed degrees (with end: it must lie on the sweep's ray, within 1e-3 rad, else refused; clockwise: true beside a positive sweep is refused, clockwise: false beside a negative sweep is accepted and ignored); construction?: bool; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works; connect?: bool (default true: a new point landing exactly on an existing point, the origin too, is joined to it: merged into it when neither point is special (the origin, linked, fixed, placed by or named in expressions, owned by a pattern or offset), otherwise made coincident with it; a point placed by expressions is not joined; `sketch.point` with an `id` keeps its point and makes it coincident). Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "ribbon": [
    {
      "group": "Create",
      "in_menu": true,
      "label": "Center Point Arc",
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
| 0.74.0 | metadata changed | output: modified |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | metadata changed | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | input: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
