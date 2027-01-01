{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.rectangle.two_point",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.rectangle.two_point.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.rectangle.two_point.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.rectangle.two_point.json)

## Input JSON Schema

Draw an axis-aligned rectangle from two opposite corners.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` p0 ` | [` CornerOrSnap `](#input-json-schema-type-cornerorsnap) | Yes | One corner. A coordinate typed as an expression holds the corner where the parameters put it; a snap holds it on the curve, midpoint, crossing or model vertex it names. |  |
| ` p1 ` | [` CornerOrSnap `](#input-json-schema-type-cornerorsnap) | Yes | The opposite corner, given as \`p0\` is. It must differ from \`p0\` in both x and y, or in at least one coordinate when \`equal\` is true. |  |
| ` connect ` | ` boolean \| null ` | No | Make a new point that lands exactly on an existing point (the origin too) coincident with it. Default: true. | default: ` null ` |
| ` construction ` | ` boolean \| null ` | No | Draw construction geometry, which is not part of a profile. Default: false. | default: ` null ` |
| ` equal ` | ` boolean \| null ` | No | Make the initial rectangle square and keep adjacent sides equal. Default: false. The larger pointer extent sets the square size, retaining its quadrant. The equality is retained with either value of \`rotatable\`. | default: ` null ` |
| ` rotatable ` | ` boolean \| null ` | No | Hold the sides parallel and perpendicular, with only the bottom side horizontal, so that deleting that one constraint lets the rectangle turn (#21467). Default: false, each side held horizontal or vertical. | default: ` null ` |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch to draw in: its feature id or name. Default: the one being edited. |  |


### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type CornerOrSnap

[` Point2 `](#input-json-schema-type-point2) \| ` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)) \| ` string ` \| ` object ` \| ` object `

A corner: \[x, y\] or \{x, y\} in mm, or \[x, y\] where a coordinate is an expression over the design's parameters and the sketch's other points ("p1.x"), such as \["w / 2", 5\]: the corner is then fixed and follows the parameters; text naming no parameter, such as "5", is just that number, in the design's length unit (a JSON number is mm), and does not itself fix the corner. Or a snap that holds the corner there: "mid:\<line\>" (the line's midpoint), "on:\<curve\>:x,y" (on the curve, near x,y), "x:\<a\>+\<b\>:x,y" (at the crossing of two curves, near x,y), "vertex:x,y,z" or \{vertex: \[x,y,z\]\} (a model vertex, projected) or \{on\_edge: \[x,y,z\]\} (a point on a model edge, projected). Not a point's id.

- ` anyOf 1 ` — [` Point2 `](#input-json-schema-type-point2)
- ` anyOf 2 ` — ` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 3 ` — ` string `: pattern: ` "^(mid:\|on:\|x:\|vertex:\|sketch:)" `
- ` anyOf 4 ` — ` object `
    - ` vertex ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 5 ` — ` object `
    - ` on_edge ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)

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

### Exact Input JSON Schema

```json
{
  "$defs": {
    "CornerOrSnap": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point2"
        },
        {
          "items": {
            "$ref": "#/$defs/LengthExpr"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        {
          "pattern": "^(mid:|on:|x:|vertex:|sketch:)",
          "type": "string"
        },
        {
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
      "description": "A corner: [x, y] or {x, y} in mm, or [x, y] where a coordinate is an expression over the design's parameters and the sketch's other points (\"p1.x\"), such as [\"w / 2\", 5]: the corner is then fixed and follows the parameters; text naming no parameter, such as \"5\", is just that number, in the design's length unit (a JSON number is mm), and does not itself fix the corner. Or a snap that holds the corner there: \"mid:<line>\" (the line's midpoint), \"on:<curve>:x,y\" (on the curve, near x,y), \"x:<a>+<b>:x,y\" (at the crossing of two curves, near x,y), \"vertex:x,y,z\" or {vertex: [x,y,z]} (a model vertex, projected) or {on_edge: [x,y,z]} (a point on a model edge, projected). Not a point's id."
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Draw an axis-aligned rectangle from two opposite corners.",
  "properties": {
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
    "equal": {
      "default": null,
      "description": "Make the initial rectangle square and keep adjacent sides equal. Default: false.\nThe larger pointer extent sets the square size, retaining its quadrant.\nThe equality is retained with either value of `rotatable`.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "p0": {
      "$ref": "#/$defs/CornerOrSnap",
      "description": "One corner. A coordinate typed as an expression holds the corner where the parameters put\nit; a snap holds it on the curve, midpoint, crossing or model vertex it names."
    },
    "p1": {
      "$ref": "#/$defs/CornerOrSnap",
      "description": "The opposite corner, given as `p0` is. It must differ from `p0` in both x and y, or in\nat least one coordinate when `equal` is true."
    },
    "rotatable": {
      "default": null,
      "description": "Hold the sides parallel and perpendicular, with only the bottom side horizontal, so that\ndeleting that one constraint lets the rectangle turn (#21467). Default: false, each side\nheld horizontal or vertical.",
      "type": [
        "boolean",
        "null"
      ]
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
    }
  },
  "required": [
    "p0",
    "p1"
  ],
  "title": "RectTwoPointParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.rectangle.two\_point\` and \`sketch.rectangle.center\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraints ` | ` array ` of (` string `) | Yes | The ids of the constraints added: horizontal and vertical sides, a coincident for a corner that landed on an existing point, the centre rectangle's midpoint. |  |
| ` corners ` | [` RectCorners `](#output-json-schema-type-rectcorners) | Yes | The corners by place. |  |
| ` curves ` | ` array ` of (` string `) | Yes | The ids of the four sides, counter-clockwise from the bottom side. |  |
| ` sides ` | [` RectSides `](#output-json-schema-type-rectsides) | Yes | The sides by place, so a caller can dimension them without inspecting the sketch. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` created ` | [` Created `](#output-json-schema-type-created) \| ` null ` | No | Everything the call added to the sketch: \`\{points, curves, constraints, dimensions\}\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` constraints `

- ` Array item ` — ` string `

### Structure: ` created `

- ` anyOf 1 ` — [` Created `](#output-json-schema-type-created)
- ` anyOf 2 ` — ` null `

### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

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


#### Output JSON Schema type RectCorners

` object `

An axis-aligned rectangle's corners by place, as point ids.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bottom_left ` | ` string \| null ` | Yes | The corner with the least x and y. |  |
| ` bottom_right ` | ` string \| null ` | Yes | The corner with the greatest x and least y. |  |
| ` top_left ` | ` string \| null ` | Yes | The corner with the least x and greatest y. |  |
| ` top_right ` | ` string \| null ` | Yes | The corner with the greatest x and y. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RectSides

` object `

An axis-aligned rectangle's sides by place, as line ids.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bottom ` | ` string \| null ` | Yes | The bottom side (least y). |  |
| ` left ` | ` string \| null ` | Yes | The left side (least x). |  |
| ` right ` | ` string \| null ` | Yes | The right side (greatest x). |  |
| ` top ` | ` string \| null ` | Yes | The top side (greatest y). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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
    },
    "RectCorners": {
      "description": "An axis-aligned rectangle's corners by place, as point ids.",
      "properties": {
        "bottom_left": {
          "description": "The corner with the least x and y.",
          "type": [
            "string",
            "null"
          ]
        },
        "bottom_right": {
          "description": "The corner with the greatest x and least y.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "top_left": {
          "description": "The corner with the least x and greatest y.",
          "type": [
            "string",
            "null"
          ]
        },
        "top_right": {
          "description": "The corner with the greatest x and y.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "bottom_left",
        "bottom_right",
        "top_right",
        "top_left"
      ],
      "type": "object"
    },
    "RectSides": {
      "description": "An axis-aligned rectangle's sides by place, as line ids.",
      "properties": {
        "bottom": {
          "description": "The bottom side (least y).",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "left": {
          "description": "The left side (least x).",
          "type": [
            "string",
            "null"
          ]
        },
        "right": {
          "description": "The right side (greatest x).",
          "type": [
            "string",
            "null"
          ]
        },
        "top": {
          "description": "The top side (greatest y).",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "bottom",
        "right",
        "top",
        "left"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.rectangle.two_point` and `sketch.rectangle.center` return.",
  "properties": {
    "constraints": {
      "description": "The ids of the constraints added: horizontal and vertical sides, a coincident for a corner\nthat landed on an existing point, the centre rectangle's midpoint.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "corners": {
      "$ref": "#/$defs/RectCorners",
      "description": "The corners by place."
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
      "description": "Everything the call added to the sketch: `{points, curves, constraints, dimensions}`."
    },
    "curves": {
      "description": "The ids of the four sides, counter-clockwise from the bottom side.",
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
    },
    "sides": {
      "$ref": "#/$defs/RectSides",
      "description": "The sides by place, so a caller can dimension them without inspecting the sketch."
    },
    "sketch": {
      "description": "The sketch's solve: `{solved, dof}`."
    }
  },
  "required": [
    "curves",
    "constraints",
    "sketch",
    "sides",
    "corners"
  ],
  "title": "RectResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
p0, p1: opposite corners [x,y] (a coordinate may be an expression over the design's parameters and the sketch's other points ("p1.x"): the corner is fixed and follows them; text naming no parameter, such as "5", is just that number, in the design's length unit (a JSON number is mm), and does not itself fix the corner), or a snap that holds the corner there, as `sketch.point` takes one: "mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", "vertex:x,y,z", {vertex: [x,y,z]} or {on_edge: [x,y,z]} of the model; equal?: bool (default false; use the larger corner extent to place a square and keep adjacent sides equal); construction?; rotatable?: bool (hold the sides parallel and perpendicular with only the bottom horizontal, so deleting that constraint lets the rectangle turn; default false: each side horizontal or vertical). Returns sides {bottom, right, top, left} (line ids) and corners {bottom_left, bottom_right, top_right, top_left} (point ids); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works; connect?: bool (default true: a new point landing exactly on an existing point, the origin too, is joined to it: merged into it when neither point is special (the origin, linked, fixed, placed by or named in expressions, owned by a pattern or offset), otherwise made coincident with it; a point placed by expressions is not joined; `sketch.point` with an `id` keeps its point and makes it coincident). Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "rect",
  "id": "sketch.rectangle.two_point",
  "label": "2-Point Rectangle",
  "panel": "CREATE",
  "params": "p0, p1: opposite corners [x,y] (a coordinate may be an expression over the design's parameters and the sketch's other points (\"p1.x\"): the corner is fixed and follows them; text naming no parameter, such as \"5\", is just that number, in the design's length unit (a JSON number is mm), and does not itself fix the corner), or a snap that holds the corner there, as `sketch.point` takes one: \"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", \"vertex:x,y,z\", {vertex: [x,y,z]} or {on_edge: [x,y,z]} of the model; equal?: bool (default false; use the larger corner extent to place a square and keep adjacent sides equal); construction?; rotatable?: bool (hold the sides parallel and perpendicular with only the bottom horizontal, so deleting that constraint lets the rectangle turn; default false: each side horizontal or vertical). Returns sides {bottom, right, top, left} (line ids) and corners {bottom_left, bottom_right, top_right, top_left} (point ids); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works; connect?: bool (default true: a new point landing exactly on an existing point, the origin too, is joined to it: merged into it when neither point is special (the origin, linked, fixed, placed by or named in expressions, owned by a pattern or offset), otherwise made coincident with it; a point placed by expressions is not joined; `sketch.point` with an `id` keeps its point and makes it coincident). Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "ribbon": [
    {
      "group": "Create",
      "in_menu": false,
      "label": "Rectangle",
      "tab": "Sketch"
    }
  ],
  "shortcut": "R",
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
| 0.76.0 | unchanged | input: modified |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | metadata changed | input: modified |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | input: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | metadata changed | input: modified, output: modified |
| 0.45.0 | metadata changed | input: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
