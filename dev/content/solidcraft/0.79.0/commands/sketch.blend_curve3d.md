{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.blend_curve3d",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.blend_curve3d.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.blend_curve3d.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.blend_curve3d.json)

## Input JSON Schema

Join an end of one 3D curve to an end of another with one curve that is tangent to both where it meets them, or curvature continuous and more with \`continuity\`. The ends are those of curves drawn in the 3D sketch (3D Line, 3D Arc, 3D Spline, 3D Control Point Spline) or of model edges included in it with \`sketch.include\_3d\`. The new curve is a 3D control point spline of 4, 6, 8 or 10 control points (g1 to g4); with \`continuity\` given it follows the curves when they move or turn. Needs 3D Sketch on for the sketch (\`sketch.options\` with \`sketch\_3d: true\`). One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes | The end the new curve starts on: a 3D curve's id and \`.start\` or \`.end\`, such as \`w1.end\`. | maxLength: ` 518 `; pattern: ` "^.+\\.(start\|end)$" ` |
| ` b ` | ` string ` | Yes | The end the new curve ends on, named the same way, such as \`w2.start\`. | maxLength: ` 518 `; pattern: ` "^.+\\.(start\|end)$" ` |
| ` continuity ` | [` BlendContinuity `](#input-json-schema-type-blendcontinuity) \| ` null ` | No | g1 (the default), g2, g3 or g4: how far the new curve matches each curve where it meets it (tangent, then curvature, then its rate and the torsion, then the next derivative). Given, the new curve follows the curves when they move or turn. |  |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch the curves are in: its feature id or its name. Default: the one being edited. |  |


### Structure: ` continuity `

- ` anyOf 1 ` — [` BlendContinuity `](#input-json-schema-type-blendcontinuity)
- ` anyOf 2 ` — ` null `

### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type BlendContinuity

` string `

How the blend meets the two curves: g1 (the default, a tangent spline), g2, g3 or g4 (the curvature, its rate and the 4th derivative match too, as one Bézier of degree 5, 7 or 9). Either case; blank is g1. pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([gG][1-4][\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*)?$" `


#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "BlendContinuity": {
      "description": "How the blend meets the two curves: g1 (the default, a tangent spline), g2, g3 or g4 (the curvature, its rate and the 4th derivative match too, as one Bézier of degree 5, 7 or 9). Either case; blank is g1.",
      "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([gG][1-4][\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*)?$",
      "type": "string"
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
  "description": "Join an end of one 3D curve to an end of another with one curve that is tangent to both where\nit meets them, or curvature continuous and more with `continuity`. The ends are those of\ncurves drawn in the 3D sketch (3D Line, 3D Arc, 3D Spline, 3D Control Point Spline) or of\nmodel edges included in it with `sketch.include_3d`. The new curve is a 3D control point\nspline of 4, 6, 8 or 10 control points (g1 to g4); with `continuity` given it follows the\ncurves when they move or turn. Needs 3D Sketch on for the sketch (`sketch.options` with `sketch_3d: true`). One undo\nstep.",
  "properties": {
    "a": {
      "description": "The end the new curve starts on: a 3D curve's id and `.start` or `.end`, such as `w1.end`.",
      "maxLength": 518,
      "pattern": "^.+\\.(start|end)$",
      "type": "string"
    },
    "b": {
      "description": "The end the new curve ends on, named the same way, such as `w2.start`.",
      "maxLength": 518,
      "pattern": "^.+\\.(start|end)$",
      "type": "string"
    },
    "continuity": {
      "anyOf": [
        {
          "$ref": "#/$defs/BlendContinuity"
        },
        {
          "type": "null"
        }
      ],
      "description": "g1 (the default), g2, g3 or g4: how far the new curve matches each curve where it meets\nit (tangent, then curvature, then its rate and the torsion, then the next derivative).\nGiven, the new curve follows the curves when they move or turn."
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
      "description": "The sketch the curves are in: its feature id or its name. Default: the one being edited."
    }
  },
  "required": [
    "a",
    "b"
  ],
  "title": "BlendCurve3dParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.line3d\`, \`sketch.spline3d\`, \`sketch.spline3d.control\_point\`, \`sketch.arc3d\` and \`sketch.blend\_curve3d\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraints ` | ` array ` of (` string `) | Yes | The constraints made (#10608): the Coincident joints to the drawn 3D ends it meets, and a Fix that holds each point placed by expressions where they put it. |  |
| ` curves ` | ` array ` of (` string `) | Yes | The ids of the curves drawn: one per segment for a line, one for a spline or an arc. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` created ` | [` Created `](#output-json-schema-type-created) \| ` null ` | No | Everything the call added to the sketch: \`\{points, curves, constraints, dimensions\}\`, and \`wires\` when there are any. |  |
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
  "description": "What `sketch.line3d`, `sketch.spline3d`, `sketch.spline3d.control_point`, `sketch.arc3d` and\n`sketch.blend_curve3d` return.",
  "properties": {
    "constraints": {
      "description": "The constraints made (#10608): the Coincident joints to the drawn 3D ends it meets, and a Fix\nthat holds each point placed by expressions where they put it.",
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
      "description": "The ids of the curves drawn: one per segment for a line, one for a spline or an arc.",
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
    "sketch": {
      "description": "The sketch's solve: `{solved, dof}`."
    }
  },
  "required": [
    "curves",
    "constraints",
    "sketch"
  ],
  "title": "Curves3dResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
a, b: an end of each of two 3D curves of the sketch, as the curve's id and `.start` or `.end` (`w1.end`, `w2.start`): curves drawn in it (3D Line, 3D Arc, 3D Spline, 3D Control Point Spline) or model edges included with sketch.include_3d. Joins the two ends with one curve that runs on from `a` and into `b`. continuity: g1 (default), g2, g3 or g4: at g1 tangent to both, each inner control point a third of the distance between the ends along that end's tangent (a cubic); above it one Bézier of degree 5, 7 or 9 whose curvature (g2), curvature rate and torsion (g3) and next derivative (g4) along its length match each curve's at its end, an arc's 1/R towards its centre included. Kept as a 3D control point spline joined to the ends with a Coincident each. With continuity given (g1 too) it is made again from the curves whenever they move or turn, while its ends stay on theirs, and its inner control points are theirs to set; a constraint on an inner point or on the blend as a curve takes it over for good. Without continuity it keeps the shape it was made with (needs 3D Sketch on). Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "blend",
  "id": "sketch.blend_curve3d",
  "label": "3D Blend Curve",
  "panel": "",
  "params": "a, b: an end of each of two 3D curves of the sketch, as the curve's id and `.start` or `.end` (`w1.end`, `w2.start`): curves drawn in it (3D Line, 3D Arc, 3D Spline, 3D Control Point Spline) or model edges included with sketch.include_3d. Joins the two ends with one curve that runs on from `a` and into `b`. continuity: g1 (default), g2, g3 or g4: at g1 tangent to both, each inner control point a third of the distance between the ends along that end's tangent (a cubic); above it one Bézier of degree 5, 7 or 9 whose curvature (g2), curvature rate and torsion (g3) and next derivative (g4) along its length match each curve's at its end, an arc's 1/R towards its centre included. Kept as a 3D control point spline joined to the ends with a Coincident each. With continuity given (g1 too) it is made again from the curves whenever they move or turn, while its ends stay on theirs, and its inner control points are theirs to set; a constraint on an inner point or on the blend as a curve takes it over for good. Without continuity it keeps the shape it was made with (needs 3D Sketch on). Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "ribbon": [
    {
      "group": "Sketch",
      "in_menu": true,
      "label": "3D Blend Curve",
      "tab": "Model"
    }
  ],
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
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | added | not compared |

Metadata changes are not a compatibility guarantee.
