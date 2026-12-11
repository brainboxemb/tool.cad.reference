{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "sketch.project_to_surface",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/sketch.project_to_surface.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/sketch.project_to_surface.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/sketch.project_to_surface.json)

## Input JSON Schema

Project curves of other sketches along the active sketch's normal onto a face of the model, as linked 3D curves. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curves ` | [` SurfaceCurves `](#input-json-schema-type-surfacecurves) | Yes | The curves to project: 1 to 500 of \`\{"sketch": id or name, "curve": id\}\`, curves of other sketches. |  |
| ` face ` | [` Point3 `](#input-json-schema-type-point3) | Yes | A point \[x, y, z\] in mm on the target face. |  |
| ` body ` | ` string \| null ` | No | The face's body. Default: any body the point is on. Text only; anything else is read as left out. | default: ` null ` |
| ` direction ` | [` SurfaceDirectionParam `](#input-json-schema-type-surfacedirectionparam) | No | Which normal the curves are projected along: \`sketch\` (default), the active sketch's; \`curve\`, that of the sketch each curve is drawn in. |  |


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

sketch (any case, the default): along the active sketch's normal; curve: along the normal of the sketch each curve is drawn in. pattern: ` "^([sS][kK][eE][tT][cC][hH]\|[cC][uU][rR][vV][eE])$" `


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
      "description": "sketch (any case, the default): along the active sketch's normal; curve: along the normal of the sketch each curve is drawn in.",
      "pattern": "^([sS][kK][eE][tT][cC][hH]|[cC][uU][rR][vV][eE])$",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Project curves of other sketches along the active sketch's normal onto a face of the model,\nas linked 3D curves. One undo step.",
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
      "description": "Which normal the curves are projected along: `sketch` (default), the active sketch's;\n`curve`, that of the sketch each curve is drawn in."
    },
    "face": {
      "$ref": "#/$defs/Point3",
      "description": "A point [x, y, z] in mm on the target face."
    }
  },
  "required": [
    "curves",
    "face"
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
| ` links ` | ` array ` of ([` LinkMade `](#output-json-schema-type-linkmade)) | Yes | One link for each curve, in order. |  |
| ` created ` | ` not specified ` | No | What the command added to the sketch, as every sketch command reports it (the engine adds it): \`\{points, curves, constraints, dimensions\}\`, and \`wires\` when there are any. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` links `

- ` Array item ` — [` LinkMade `](#output-json-schema-type-linkmade)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.project_to_surface` returns.",
  "properties": {
    "created": {
      "description": "What the command added to the sketch, as every sketch command reports it (the engine adds\nit): `{points, curves, constraints, dimensions}`, and `wires` when there are any."
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "links": {
      "description": "One link for each curve, in order.",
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
curves: [{sketch, curve}…] (curves of other sketches), face: [x,y,z] point on the target face, body?, direction?: sketch|curve (default sketch: along the active sketch's normal; curve: along the normal of the sketch each curve is drawn in): projected onto the face, as linked 3D curves. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "project_surface",
  "id": "sketch.project_to_surface",
  "label": "Project To Surface",
  "panel": "REFERENCE",
  "params": "curves: [{sketch, curve}…] (curves of other sketches), face: [x,y,z] point on the target face, body?, direction?: sketch|curve (default sketch: along the active sketch's normal; curve: along the normal of the sketch each curve is drawn in): projected onto the face, as linked 3D curves. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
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
| 0.61.0 (current) | metadata changed | input: modified |
| [0.57.0](../../0.57.0/commands/sketch.project_to_surface.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.project_to_surface.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.project_to_surface.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.project_to_surface.md) | metadata changed | unchanged |
| [0.52.0](../../0.52.0/commands/sketch.project_to_surface.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.project_to_surface.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/sketch.project_to_surface.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/sketch.project_to_surface.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/sketch.project_to_surface.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/sketch.project_to_surface.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/sketch.project_to_surface.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
