{
  "referenceBackend": "solidcraft",
  "referenceCategory": "surface",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "surface.offset_curve",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/surface.offset_curve.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/surface.offset_curve.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/surface.offset_curve.json)

## Input JSON Schema

Add a curve to the active sketch at \`distance\` from an edge of a face, or from a curve lying on the face, measured along the face (each point is that far along the straightest path on the face that leaves the source square to it), as a linked 3D curve that follows the face and the source. On a plane it is the ordinary offset; on a cylinder, cone or extrusion it is the offset in the face unrolled flat, exactly. Where the offset would leave the face it stops at the face's edge. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` distance ` | ` number \| null ` | Yes | How far along the face, in mm (more than 0). | exclusiveMinimum: ` 0.0 `; format: ` "double" ` |
| ` face ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | Yes | A point \[x, y, z\] in mm on the face: it picks the face (the body's face nearest it). From a sketch curve it also picks the side: the offset goes toward the side of the curve that the point is on, and a point on the curve itself is refused. The offset stays on that side when the curve moves past the point later. From an edge the point does not pick the side: the offset always goes into the face. |  |
| ` from ` | [` OffsetCurveFrom `](#input-json-schema-type-offsetcurvefrom) | Yes | What to offset. |  |
| ` body ` | ` string \| null ` | No | The face's body, by name. Default: the body nearest the \`face\` point. A name no body has is read as left out, and so is anything that is not text. | default: ` null ` |
| ` flip ` | ` boolean \| null ` | No | From a curve lying on the face: offset to the other side of it than the face point. Default: false. Refused from an edge, whose offset always goes into the face. | default: ` null ` |
| ` link ` | ` string \| null ` | No | The id of an offset curve's link in the active sketch: change that offset curve to these values (one undo step; the link and its 3D curves keep their ids) instead of adding one. With the same \`face\` point and the same sketch curve it also stays on the side it is on. | default: ` null ` |
| ` tolerance ` | ` number \| null ` | No | How far (mm, more than 0) the fitted cubic B-spline may be from the true offset, measured between the points it is made through. Default: 0.01. A straight offset comes out exactly straight; a circular one is a spline within the tolerance. | default: ` null `; exclusiveMinimum: ` 0.0 `; format: ` "double" ` |


### Structure: ` face `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type OffsetCurveFrom

` object ` \| ` object `

What to offset: \{edge: \[x, y, z\], body?\} (the edge of the face nearest that point \[x, y, z\] in mm; refused when no edge of the face is near it) or \{sketch: id or name, curve: id\} (a curve or 3D curve of another sketch, earlier in the timeline than the active sketch, lying on the face).

- ` anyOf 1 ` — ` object `
    - ` body ` — ` string `: The body the edge belongs to, which must be the face's body: any other name is refused. Default: the face's body.
    - ` edge ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 2 ` — ` object `
    - ` curve ` — ` string ` (required in this object)
    - ` sketch ` — ` string \| integer ` (required in this object)

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "OffsetCurveFrom": {
      "anyOf": [
        {
          "properties": {
            "body": {
              "description": "The body the edge belongs to, which must be the face's body: any other name is refused. Default: the face's body.",
              "type": "string"
            },
            "edge": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "edge"
          ],
          "type": "object"
        },
        {
          "properties": {
            "curve": {
              "type": "string"
            },
            "sketch": {
              "type": [
                "string",
                "integer"
              ]
            }
          },
          "required": [
            "sketch",
            "curve"
          ],
          "type": "object"
        }
      ],
      "description": "What to offset: {edge: [x, y, z], body?} (the edge of the face nearest that point [x, y, z] in mm; refused when no edge of the face is near it) or {sketch: id or name, curve: id} (a curve or 3D curve of another sketch, earlier in the timeline than the active sketch, lying on the face)."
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Add a curve to the active sketch at `distance` from an edge of a face, or from a curve lying on\nthe face, measured along the face (each point is that far along the straightest path on the\nface that leaves the source square to it), as a linked 3D curve that follows the face and the\nsource. On a plane it is the ordinary offset; on a cylinder, cone or extrusion it is the offset\nin the face unrolled flat, exactly. Where the offset would leave the face it stops at the\nface's edge. One undo step.",
  "properties": {
    "body": {
      "default": null,
      "description": "The face's body, by name. Default: the body nearest the `face` point. A name no body has is\nread as left out, and so is anything that is not text.",
      "type": [
        "string",
        "null"
      ]
    },
    "distance": {
      "description": "How far along the face, in mm (more than 0).",
      "exclusiveMinimum": 0.0,
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "face": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "type": "null"
        }
      ],
      "description": "A point [x, y, z] in mm on the face: it picks the face (the body's face nearest it). From a\nsketch curve it also picks the side: the offset goes toward the side of the curve that the\npoint is on, and a point on the curve itself is refused. The offset stays on that side when\nthe curve moves past the point later. From an edge the point does not pick the side: the\noffset always goes into the face."
    },
    "flip": {
      "default": null,
      "description": "From a curve lying on the face: offset to the other side of it than the face point.\nDefault: false. Refused from an edge, whose offset always goes into the face.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "from": {
      "$ref": "#/$defs/OffsetCurveFrom",
      "description": "What to offset."
    },
    "link": {
      "default": null,
      "description": "The id of an offset curve's link in the active sketch: change that offset curve to these\nvalues (one undo step; the link and its 3D curves keep their ids) instead of adding one.\nWith the same `face` point and the same sketch curve it also stays on the side it is on.",
      "type": [
        "string",
        "null"
      ]
    },
    "tolerance": {
      "default": null,
      "description": "How far (mm, more than 0) the fitted cubic B-spline may be from the true offset, measured\nbetween the points it is made through. Default: 0.01. A straight offset comes out exactly\nstraight; a circular one is a spline within the tolerance.",
      "exclusiveMinimum": 0.0,
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "face",
    "from",
    "distance"
  ],
  "title": "OffsetCurveParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`surface.offset\_curve\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` clipped ` | ` boolean ` | Yes | True when the face's boundary cut the offset short (it would have left the face), false when the offset runs the source's whole length. |  |
| ` curves ` | ` array ` of (` string `) | Yes | The ids of the curves it made. |  |
| ` deviation ` | ` number ` | Yes | The largest distance (mm) found between the curve (a cubic B-spline through the exact offset points) and the true offset, measured between the points it was made through. | format: ` "double" ` |
| ` link ` | ` string ` | Yes | The link's id (\`j1\`). |  |
| ` points ` | ` array ` of (` string `) | Yes | The ids of the points it made. |  |
| ` wires ` | ` array ` of (` string `) | Yes | The ids of the wires it made. |  |
| ` created ` | ` not specified ` | No | What the command added to the sketch, as every sketch command reports it (the engine adds it): \`\{points, curves, constraints, dimensions\}\`, and \`wires\` when there are any. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` points `

- ` Array item ` — ` string `

### Structure: ` wires `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `surface.offset_curve` returns.",
  "properties": {
    "clipped": {
      "description": "True when the face's boundary cut the offset short (it would have left the face), false\nwhen the offset runs the source's whole length.",
      "type": "boolean"
    },
    "created": {
      "description": "What the command added to the sketch, as every sketch command reports it (the engine adds\nit): `{points, curves, constraints, dimensions}`, and `wires` when there are any."
    },
    "curves": {
      "description": "The ids of the curves it made.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "deviation": {
      "description": "The largest distance (mm) found between the curve (a cubic B-spline through the exact\noffset points) and the true offset, measured between the points it was made through.",
      "format": "double",
      "type": "number"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "link": {
      "description": "The link's id (`j1`).",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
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
    "wires",
    "deviation",
    "clipped"
  ],
  "title": "OffsetCurveResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
face: [x,y,z] (a point on the face; from a sketch curve the offset goes toward the side of the curve that the point is on, and a point on the curve is refused; the offset stays on that side when the curve moves past the point later), body? (the face's body; default: the body nearest the point); from: {edge: [x,y,z], body?} (the edge of the face nearest this edge point: the offset always goes into the face; body, if given, must be the face's body, default the face's body) | {sketch, curve} (a curve or 3D curve of another, earlier sketch lying on the face);distance: mm (> 0), measured along the face: each point that far along the straightest path on the face leaving the source square to it (a plane: the ordinary offset; a cylinder, cone or extrusion: the offset in the face unrolled); tolerance?: mm (default 0.01: how far the fitted cubic spline through the offset's points may be from the true offset, measured between them); flip?: bool (default false: from a curve on the face, offset to the other side of it than the face point; refused from an edge, whose offset always goes into the face); link?: id (an offset curve's link in the active sketch: change it to these values, keeping its id and its 3D curves' ids, instead of adding one; with the same face point and curve it stays on its side). Where the offset would leave the face it stops at the face's edge; an offset that leaves the face's surface, one that folds over itself (the distance past the source's radius of curvature on the face), a source not on the face and a pole on the way are refused. Needs an active sketch: a linked 3D curve that follows the face and the source; the reply gives the deviation and whether the face's edge cut it. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "surface_offset_curve",
  "id": "surface.offset_curve",
  "label": "Offset Curve",
  "panel": "CREATE",
  "params": "face: [x,y,z] (a point on the face; from a sketch curve the offset goes toward the side of the curve that the point is on, and a point on the curve is refused; the offset stays on that side when the curve moves past the point later), body? (the face's body; default: the body nearest the point); from: {edge: [x,y,z], body?} (the edge of the face nearest this edge point: the offset always goes into the face; body, if given, must be the face's body, default the face's body) | {sketch, curve} (a curve or 3D curve of another, earlier sketch lying on the face);distance: mm (> 0), measured along the face: each point that far along the straightest path on the face leaving the source square to it (a plane: the ordinary offset; a cylinder, cone or extrusion: the offset in the face unrolled); tolerance?: mm (default 0.01: how far the fitted cubic spline through the offset's points may be from the true offset, measured between them); flip?: bool (default false: from a curve on the face, offset to the other side of it than the face point; refused from an edge, whose offset always goes into the face); link?: id (an offset curve's link in the active sketch: change it to these values, keeping its id and its 3D curves' ids, instead of adding one; with the same face point and curve it stays on its side). Where the offset would leave the face it stops at the face's edge; an offset that leaves the face's surface, one that folds over itself (the distance past the source's radius of curvature on the face), a source not on the face and a pole on the way are refused. Needs an active sketch: a linked 3D curve that follows the face and the source; the reply gives the deviation and whether the face's edge cut it. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "ribbon": [
    {
      "group": "Create",
      "in_menu": true,
      "label": "Offset Curve",
      "tab": "Surface"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SURFACE"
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
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
