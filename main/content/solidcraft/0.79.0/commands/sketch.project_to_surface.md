{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.project_to_surface",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.project_to_surface.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.project_to_surface.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.project_to_surface.json)

## Input JSON Schema

Project curves of other sketches along the active sketch's normal onto one or more faces of the model, as linked 3D curves. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curves ` | [` SurfaceCurves `](#input-json-schema-type-surfacecurves) | Yes | The curves to project: 1 to 500 of \`\{"sketch": id or name, "curve": id\}\`, curves of other sketches. |  |
| ` body ` | ` string \| null ` | No | The face's body. Default: any body the point is on. Text only; anything else is read as left out. | default: ` null ` |
| ` direction ` | [` SurfaceDirectionParam `](#input-json-schema-type-surfacedirectionparam) | No | Which normal the curves are projected along: \`sketch\` (default), the active sketch's; \`curve\`, that of the sketch each curve is drawn in (refused for a 3D curve, which is drawn in no plane); \`face\_normal\`, the face's own, each point going to its nearest point on the face's surface. |  |
| ` face ` | [` Point3 `](#input-json-schema-type-point3) | No | A point \[x, y, z\] in mm on the target face. Needed unless \`faces\` is given. |  |
| ` faces ` | [` TargetFaces `](#input-json-schema-type-targetfaces) \| ` null ` | No | Further faces to project onto in the same step, or all of them: each curve gets its piece on each face it runs over, so a curve can cross from one face to the next. At most 1000 curves times faces. |  |
| ` past_edge ` | ` boolean \| null ` | No | A curve that runs past the face's edge goes on along the face's surface continued (the cylinder, cone, sphere, plane or spline surface the face lies on) until the curve ends, instead of stopping at the edge. Default: false. |  |


### Structure: ` faces `

- ` anyOf 1 ` — [` TargetFaces `](#input-json-schema-type-targetfaces)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type SurfaceCurves

` array ` of (` object `)

From 1 to 500 curves of other sketches, each \{"sketch": id or name, "curve": curve id\}. minItems: ` 1 `; maxItems: ` 500 `

- ` Array item ` — ` object `
    - ` curve ` — ` string ` (required in this object)
    - ` sketch ` — ` number \| string ` (required in this object)

#### Input JSON Schema type SurfaceDirectionParam

` string `

sketch (any case, the default): along the active sketch's normal; curve: along the normal of the sketch each curve is drawn in; face\_normal: square to the face, each point to its nearest point on the face's surface (a solid's or a surface's face). pattern: ` "^([sS][kK][eE][tT][cC][hH]\|[cC][uU][rR][vV][eE]\|[fF][aA][cC][eE]_[nN][oO][rR][mM][aA][lL])$" `


#### Input JSON Schema type TargetFaces

` array ` of (` object `)

From 1 to 100 faces, each \{"face": \[x, y, z\] in mm on it, "body": its body's name, optional\}. Give one point on each face. minItems: ` 1 `; maxItems: ` 100 `

- ` Array item ` — ` object `
    - ` body ` — ` string `
    - ` face ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)

### Exact Input JSON Schema

```json
{
  "$defs": {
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
    "SurfaceCurves": {
      "description": "From 1 to 500 curves of other sketches, each {\"sketch\": id or name, \"curve\": curve id}.",
      "items": {
        "properties": {
          "curve": {
            "type": "string"
          },
          "sketch": {
            "type": [
              "number",
              "string"
            ]
          }
        },
        "required": [
          "sketch",
          "curve"
        ],
        "type": "object"
      },
      "maxItems": 500,
      "minItems": 1,
      "type": "array"
    },
    "SurfaceDirectionParam": {
      "description": "sketch (any case, the default): along the active sketch's normal; curve: along the normal of the sketch each curve is drawn in; face_normal: square to the face, each point to its nearest point on the face's surface (a solid's or a surface's face).",
      "pattern": "^([sS][kK][eE][tT][cC][hH]|[cC][uU][rR][vV][eE]|[fF][aA][cC][eE]_[nN][oO][rR][mM][aA][lL])$",
      "type": "string"
    },
    "TargetFaces": {
      "description": "From 1 to 100 faces, each {\"face\": [x, y, z] in mm on it, \"body\": its body's name, optional}. Give one point on each face.",
      "items": {
        "properties": {
          "body": {
            "type": "string"
          },
          "face": {
            "$ref": "#/$defs/Point3"
          }
        },
        "required": [
          "face"
        ],
        "type": "object"
      },
      "maxItems": 100,
      "minItems": 1,
      "type": "array"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "face"
      ]
    },
    {
      "required": [
        "faces"
      ]
    }
  ],
  "description": "Project curves of other sketches along the active sketch's normal onto one or more faces of\nthe model, as linked 3D curves. One undo step.",
  "properties": {
    "body": {
      "default": null,
      "description": "The face's body. Default: any body the point is on. Text only; anything else is read as\nleft out.",
      "type": [
        "string",
        "null"
      ]
    },
    "curves": {
      "$ref": "#/$defs/SurfaceCurves",
      "description": "The curves to project: 1 to 500 of `{\"sketch\": id or name, \"curve\": id}`, curves of other\nsketches."
    },
    "direction": {
      "$ref": "#/$defs/SurfaceDirectionParam",
      "description": "Which normal the curves are projected along: `sketch` (default), the active sketch's;\n`curve`, that of the sketch each curve is drawn in (refused for a 3D curve, which is drawn\nin no plane); `face_normal`, the face's own, each point going to its nearest point on the\nface's surface."
    },
    "face": {
      "$ref": "#/$defs/Point3",
      "description": "A point [x, y, z] in mm on the target face. Needed unless `faces` is given."
    },
    "faces": {
      "anyOf": [
        {
          "$ref": "#/$defs/TargetFaces"
        },
        {
          "type": "null"
        }
      ],
      "description": "Further faces to project onto in the same step, or all of them: each curve gets its piece on\neach face it runs over, so a curve can cross from one face to the next. At most 1000 curves\ntimes faces."
    },
    "past_edge": {
      "description": "A curve that runs past the face's edge goes on along the face's surface continued (the\ncylinder, cone, sphere, plane or spline surface the face lies on) until the curve ends,\ninstead of stopping at the edge. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "curves"
  ],
  "title": "ProjectToSurfaceParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.project\_to\_surface\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` links ` | ` array ` of ([` LinkMade `](#output-json-schema-type-linkmade)) | Yes | One link for each curve and each face it lands on: curve by curve, in the order of the faces. |  |
| ` created ` | ` not specified ` | No | What the command added to the sketch, as every sketch command reports it (the engine adds it): \`\{points, curves, constraints, dimensions\}\`, and \`wires\` when there are any. |  |
| ` cut_at_edge ` | ` array ` of (` string `) | No | With \`past\_edge\`: the links whose curve still stops short of its end, where the face's surface could not be continued further (past a cone's apex, round more of a turn, or a spline surface that cannot be continued exactly). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` skipped ` | ` array ` of ([` SkippedCurve `](#output-json-schema-type-skippedcurve)) | No | The curves that miss every face (beside it, seen along the direction), left out, each with the reason. |  |
| ` warning ` | ` string \| null ` | No | When curves were left out: how many, and which, in words. |  |


### Structure: ` cut_at_edge `

- ` Array item ` — ` string `

### Structure: ` links `

- ` Array item ` — [` LinkMade `](#output-json-schema-type-linkmade)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` skipped `

- ` Array item ` — [` SkippedCurve `](#output-json-schema-type-skippedcurve)

### Referenced types

#### Output JSON Schema type LinkMade

` object `

The link one command made: what \`sketch.intersection\_curve\`, \`sketch.spun\_profile\` and \`sketch.isoparametric\_curve\` return, and each of the \`links\` of \`sketch.project\_to\_surface\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curves ` | ` array ` of (` string `) | Yes | The ids of the curves it made. |  |
| ` link ` | ` string ` | Yes | The link's id (\`j1\`). |  |
| ` points ` | ` array ` of (` string `) | Yes | The ids of the points it made. |  |
| ` wires ` | ` array ` of (` string `) | Yes | The ids of the wires it made. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SkippedCurve

` object `

A curve \`sketch.project\_to\_surface\` left out, as it misses the face.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curve ` | ` string ` | Yes | The curve's id. |  |
| ` reason ` | ` string ` | Yes | Why it was left out. |  |
| ` sketch ` | ` integer ` | Yes | The sketch the curve is drawn in. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "LinkMade": {
      "description": "The link one command made: what `sketch.intersection_curve`, `sketch.spun_profile` and\n`sketch.isoparametric_curve` return, and each of the `links` of `sketch.project_to_surface`.",
      "properties": {
        "curves": {
          "description": "The ids of the curves it made.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "link": {
          "description": "The link's id (`j1`).",
          "type": "string"
        },
        "points": {
          "description": "The ids of the points it made.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "wires": {
          "description": "The ids of the wires it made.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "link",
        "curves",
        "points",
        "wires"
      ],
      "type": "object"
    },
    "SkippedCurve": {
      "description": "A curve `sketch.project_to_surface` left out, as it misses the face.",
      "properties": {
        "curve": {
          "description": "The curve's id.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "description": "Why it was left out.",
          "type": "string"
        },
        "sketch": {
          "description": "The sketch the curve is drawn in.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "sketch",
        "curve",
        "reason"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.project_to_surface` returns.",
  "properties": {
    "created": {
      "description": "What the command added to the sketch, as every sketch command reports it (the engine adds\nit): `{points, curves, constraints, dimensions}`, and `wires` when there are any."
    },
    "cut_at_edge": {
      "description": "With `past_edge`: the links whose curve still stops short of its end, where the face's\nsurface could not be continued further (past a cone's apex, round more of a turn, or a\nspline surface that cannot be continued exactly).",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "links": {
      "description": "One link for each curve and each face it lands on: curve by curve, in the order of the faces.",
      "items": {
        "$ref": "#/$defs/LinkMade"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "skipped": {
      "description": "The curves that miss every face (beside it, seen along the direction), left out, each with\nthe reason.",
      "items": {
        "$ref": "#/$defs/SkippedCurve"
      },
      "type": "array"
    },
    "warning": {
      "description": "When curves were left out: how many, and which, in words.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "links"
  ],
  "title": "ProjectToSurfaceResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
curves: [{sketch, curve}…] (curves of other sketches, a sketch's curves or its 3D curves), face: [x,y,z] point on the target face, body?, direction?: sketch|curve|face_normal (default sketch: along the active sketch's normal; curve: along the normal of the sketch each curve is drawn in, refused for a 3D curve; face_normal: each point to its nearest point on the face's surface, square to it, onto a solid's or a surface's face): projected onto the face, as linked 3D curves; a curve that misses the face is left out and listed in `skipped` (refused only when none lands). Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "project_surface",
  "id": "sketch.project_to_surface",
  "label": "Project To Surface",
  "panel": "REFERENCE",
  "params": "curves: [{sketch, curve}…] (curves of other sketches, a sketch's curves or its 3D curves), face: [x,y,z] point on the target face, body?, direction?: sketch|curve|face_normal (default sketch: along the active sketch's normal; curve: along the normal of the sketch each curve is drawn in, refused for a 3D curve; face_normal: each point to its nearest point on the face's surface, square to it, onto a solid's or a surface's face): projected onto the face, as linked 3D curves; a curve that misses the face is left out and listed in `skipped` (refused only when none lands). Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "ribbon": [
    {
      "group": "Reference",
      "in_menu": true,
      "label": "Project To Surface",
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
| 0.79.0 (current) | metadata changed | input: modified, output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | metadata changed | input: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | metadata changed | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
